# Actual pressure continuation by rotation of the logarithmic radius

## PW1. Two versions of the continuation

We use the circular one-room setting of PD1. The argument is local to the edge and applies separately to either actual exterior real field and to any real Dirichlet eigenfunction on the room at one. It uses zero Dirichlet data on **both** adjacent sides and only finite energy. It does not continue a chamber solution across a physical wall.

Use the signed graph $H$ of OP1 and write $H_\pm(z,\theta)$ for extensions of $H(\pm z,\theta)$ from $z>0$. For some fixed finite $\alpha>\pi/2$ assume both are holomorphic with
$$
 \begin{split}
 &0<|z|<r_0,\quad |\arg z|<\alpha,\quad
                |\Im\theta|<d |z|^{1/2},\\
 &|H_\pm(z,\theta)|\le C|z|^2 .                                   \tag{PW.1}
 \end{split}
$$
Angles in $z$ are always on the logarithmic covering. In particular $\alpha$ may exceed $\pi$. The original real wall is smooth with the stated signed join. Periodicity in the real angular variable is understood. The **strong version** replaces the angular width in (PW.1) by a positive constant $d$; the **weak version** uses exactly (PW.1).

Let $p$ be the physical conormal of one such field on the exposed face, measured in the common prescribed orientation. Write the positive parameter of that face as $u=L(s,\theta)$ where $L=s+O(s^2)$ with the same holomorphy and bounds on the difference as in (PW.1), or simply take $s=u$. The parameter is real and increasing on the real collar. It is fixed for both observations in any comparison.

**Theorem PW.** For every $0<\alpha'<\alpha$ each angular Fourier coefficient of $p(L(s,\theta),\theta)$ continues holomorphically to
$$
                 0<|s|<r',\qquad |\arg s|<\alpha',                \tag{PW.2}
$$
with at most polynomial growth in $1/|s|$. In fact one has the bound
$$
       |\widehat p_l(s)|\le C |s|^{-B}
                                \exp(C |s|^{1/2}|l|)               \tag{PW.3}
$$
there in the weak version, with $\widehat p_l$ referring to the **parameterized** pressure. In the strong version the full pressure continues holomorphically with polynomial growth in (PW.2) times a fixed smaller angular strip. All constants can be taken common when the graph and chart bounds, including complex sizes, are common and the local real energy norms are bounded. In the latter assertion in the strong version take a common real smooth low-order chart neighborhood as well. In particular the continuation needs no uniform bound on high derivatives of physical solutions.

The roles of the two versions differ. In (PW.3) the exponential has a **positive** sign. This suffices for whole-circle readings and for smallness estimates uniform on the real circle. It does not supply point evaluation at a real angle in the continued region. For results below that use a single angular point we impose the strong version. Besides the density improvement, the theorem permits real Taylor costs of orders strictly larger than those obtained from a single tangent disk. A two-sided realization in U is supplied separately.

## PW2. Analytic annuli and the real starting interval

Fix either quadrant and use the reflected coordinates $u,a$ of PD1 with the sign $\sigma=+1$ in the exterior, $-1$ in the chamber. In the transverse coordinate plane put
$$
                 (u,\sigma a)=R(\cos\phi,\sin\phi).
$$
The exposed wall is at angle $\phi_0(R,\theta)=O(R)$ and the other wall at angle $\pi/2+\phi_1(R,\theta)$ with $\phi_1=O(R)$. Both angular corrections are holomorphic on any slightly smaller sector and angular region of (PW.1). Indeed the first solves $\sin\phi_0=\sigma H_+(R\cos\phi_0,\theta)/R$, and the second solves $-\sin\phi_1=H_\sigma(R\cos\phi_1,\theta)/R$. Cauchy's estimates after shrinking the widths give a uniform contraction near zero. Use the branches near the identity. The exposed point $u=L(s,\theta)$ has radius
$$
 R(s,\theta)=\sqrt{L(s,\theta)^2+H_+(L(s,\theta),\theta)^2}
                    =s(1+O(s)).
$$
Continue it by multiplying $s$ by the square root near one. Use this radius throughout the transverse interval and set
$$
 \phi=\psi+(1-2\psi/\pi)\phi_0(R,\theta)
                  +(2\psi/\pi)\phi_1(R,\theta),\quad 0<\psi<\pi/2 .
                                                                    \tag{PW.4}
$$
This choice matters: evaluating the graphs at $s\sin\psi$ in a Cartesian flattening would not give the analytic angular coefficients in the transverse interval at its endpoints. The real transformation is a smooth annular chart. The faces are exactly $\psi=0,\pi/2$.

Work at a real scale $r\ll1$ and use $s=r e^\zeta$. Reserve intermediate sector margins strictly between $\alpha'$ and $\alpha$, and take $|\Re\zeta|\le c_1$ with $c_1$ small fixed. Use a scale
$$
              d_r=c_2\sqrt r\quad\hbox{or}\quad d_r=c_2
$$
in the weak or strong version, respectively, with $c_2>0$ sufficiently small. All geometric coefficients to be used below are holomorphic for $|\Im\theta|<8 d_r$ and on the reserved rectangle in $\zeta$. Take the fixed margins a little larger when forming derivatives. The estimates on $R/s-1$ and on the angular correction in (PW.4) are $O(r)$ also in any fixed scaled derivatives $\partial_\zeta,\partial_\psi,d_r\partial_\theta$. This follows by Cauchy's inequality or directly from (PW.4).

For clarity we describe the transformed equation. Multiplication of the physical field by the square root of the cylindrical radius $b+(u+a)/\sqrt2$ removes the radial first derivative. In the coordinates $(\log R,\phi,\theta)$ its equation after multiplication by $R^2$ has second-order part
$$
        \partial_{\log R}^2+\partial_\phi^2+
                    R^2(b+(u+a)/\sqrt2)^{-2}\partial_\theta^2 ,
$$
and a bounded potential times $R^2$ (with the appropriate scaled frequency in scaled coordinates). The weighted field in the new chart will be called $W$. On the rectangular annulus its weak equation in $(\zeta,\psi,\theta)$ is a small perturbation of the gradient energy with derivatives
$$
                         \partial_\zeta,\ \partial_\psi,\ r\partial_\theta
$$
and angular coefficient $e^{2\zeta}/b^2$, with a mass of size $O(r^2)$. For example the two old transverse derivatives in the new chart are $\partial_\zeta,\partial_\psi$ up to a matrix of size $O(r)$, and the old angular derivative is $\partial_\theta$ up to a linear combination of them with coefficients $O(r/d_r)$. All these errors have the same bounds in the indicated scaled coefficient derivatives. Hence in the strong equation the coefficients of $\partial_\zeta^2,\partial_\psi^2$ differ from one by $O(r)$, that of $\partial_\zeta\partial_\psi$ is $O(r)$, the angular square coefficient is $O(r^2)$ and each mixed angular second coefficient is $O(r^3/d_r)$. First-order transverse coefficients are $O(r+r^3/d_r^2)=O(r)$; first-order angular ones, if retained in the expansion, are $O(r^2)$. The same assertions hold in a fixed complex $\psi$ neighborhood of the interval. These bounds follow by substituting the indicated first derivatives twice; in particular the old angular derivative acting on a transverse correction costs $O(r/d_r^2)$ *before* its $R^2$ factor.

There is a local analytic starting interval for $\zeta$ near zero of radius bounded below independently of $r$. To see this, on a slightly smaller real rectangle with periodic $\theta$ solve the Dirichlet problem on its four sides, using the true field as a lift of its two far-end data. The $\psi$ sides have zero data, so Poincaré there absorbs the small mass and gives a uniform inverse in the displayed energy. Change $\zeta$ by a small complex parameter times a fixed cutoff in the real $\zeta$ variable, one near zero and zero near its two endpoints. The forms depend holomorphically and are small perturbations in the same scaled energy norm, uniformly in small $r$. For real parameter the solution is the exact change of variables. Thus $\zeta$ continues near zero in local energy, with bound $C r^{-B}$ from the real energy. More explicitly, on the inner subinterval all these translates and their first derivatives are bounded in energy or $L^2$ as appropriate. There the parameter derivative is the $\zeta$ derivative by the identity for real changes. The one-dimensional trace inequality in $\zeta$, together with the Cauchy bounds in the parameter on a smaller disk, therefore gives a holomorphic evaluation at $\zeta=0$ of the translated field and its first derivatives in $L^2_{\psi,\theta}$. The same gives all further $\zeta$ derivatives with factorial bounds on a smaller disk. This argument also applies to each real Fourier coefficient and uses no assumed analytic dependence of the original solution at the seam.

In the strong case start additionally with a fixed smaller analytic strip for the **field** in $\theta$. Here is a local proof. On a short full real collar use the angular change $\theta\mapsto\theta+\lambda\chi(s)$, with $\chi=1$ in its inner half and zero near the outer boundary. Use the chart (PW.4) evaluated at the corresponding angle. For real $\lambda$ this reparametrizes the same domain and the Dirichlet sides. For small complex $\lambda$ the energy forms are small holomorphic perturbations by the fixed angular strip of the geometry. In the core the estimates above apply uniformly at all scales, with $d_r$ fixed; in the cutoff region the fixed derivative cost of $\chi$ only reduces the allowed $\lambda$ disk. Poincaré in the transverse interval with the radial metric absorbs the mass on a sufficiently short collar. Solving with unchanged far lift and zero Dirichlet walls thus continues the field in energy as in the preceding paragraph. For real translations on the inner collar the Fourier coefficients gain the factors $e^{il\lambda}$, which persist on the complex disk by uniqueness. Repeating the local $\zeta$ argument with the shifted coefficients and lifts gives a uniform starting disk in $\zeta$ with these fixed angular weights. The same one-dimensional trace proof applies. Reduce $d_r$ in the strong case to be sufficiently small relative to this available field strip.

## PW3. The analytic energy in the continued radius

Continue from $\zeta=0$ along $\zeta=i\tau$, with $\tau$ real, in either direction. Put
$$
      U=(W_\tau,W_\psi,rW_\theta,W)^t,\qquad D=d_r\partial_\theta.
$$
Here $W_\tau=i W_\zeta$ on the starting disk. Let $A$ have entries $A_{12}=A_{21}=1$, all others zero. The equation and derivative identities give a first-order system
$$
       U_\tau=A U_\psi+B_1 U_\tau+B_2 D U+B_3 U+J U,               \tag{PW.5}
$$
where $J_{41}=1$ is the only nonzero entry of $J$. The matrices $B_i$ are holomorphic on a fixed neighborhood of the real $\tau$ interval $[-\alpha',\alpha']$ and in the indicated angular strip, and have bound $C r/d_r$. For the first row keep $W_{\psi\psi}$ with coefficient one. Remove the additional small multiple by expressing $W_{\psi\psi}$ in terms of $W_{\tau\tau}$, $W_{\tau\psi}$, mixed angular derivatives and lower terms from the equation, dividing by the original coefficient close to one. Use $W_{\tau\psi}=\partial_\tau U_2$, $W_{\theta\psi}=d_r^{-1} D U_2$, $W_{\theta\theta}=(r d_r)^{-1}D U_3$ and $W_{\tau\theta}=d_r^{-1}D U_1$. The coefficients in PW2 give the asserted bounds. The second and third rows are $\partial_\tau U_2=\partial_\psi U_1$ and $\partial_\tau U_3=(r/d_r)D U_1$. At either endpoint in $\psi$ one has $U_1=0$ from the zero Dirichlet data. These identities, including the endpoint condition after all tangential differentiations, hold on the starting disk by the real equation and continuation. We may first work on a smaller disk. For example $\partial_\psi U_2$ is available from the equation itself using the other derivatives just displayed, and $\partial_\psi U_1=\partial_\tau U_2$. The other two $\psi$ derivatives follow from the definitions. Ordinary smooth real data at every fixed positive radius suffice to start these identities in distributions; the weighted estimates below give the traces as well.

Use the norm
$$
       \|V\|_\pm^2=\sum_{l\in\mathbb Z} e^{\pm2d_r|l|}
                        \int_0^{\pi/2}|\widehat V_l(\psi)|^2d\psi ,
$$
where the weak version takes the minus sign and the strong one the plus sign. With either sign the norm of multiplication by a coefficient $B$ is at most
$$
      \sup_{\psi}\sum_l e^{d_r|l|}|\widehat B_l(\psi)| .
$$
This follows from the triangle inequality for the frequency weights and convolution on each $\psi$ slice. For a coefficient bounded on $|\Im\theta|<3d_r$ this last expression is at most $C d_r^{-1/2}$ times that bound, by Parseval on the two lines of height $2d_r$ and Cauchy–Schwarz in the remaining exponential. Thus for $B=B_1,B_2,B_3$ the multiplication bounds for
$$
             \partial_\tau^j D^k B/(j!k!)
$$
are at most $\epsilon C_0^{j+k+1}$ with
$$
                         \epsilon=r d_r^{-3/2}=o(1).                \tag{PW.6}
$$
Use Cauchy's estimates in the reserved strips. This is why a shrinking width of order $\sqrt r$ suffices in the weak version.

Set
$$
                a_n(\tau)=\sum_{j+k=n}
                   \frac{\|\partial_\tau^j D^k U\|_\pm}{j!k!}.
$$
There exist constants $\lambda_0>0$, $M_r=C r^{-B}$ with $a_n(0)\le M_r\lambda_0^{-n}$ for all $n$. In the weak case the initial unweighted bounds of PW2 supply the scaled angular factorials directly from $(d_r|l|)^k e^{-d_r|l|}\le k!$. In the strong case use part of the reserved fixed positive width for these factors. The estimates for $\tau$ derivatives are from the starting disk in PW2. These assertions also hold with a weaker radius throughout a short interval in $\tau$.

On any interval of continuation with a positive local radius for these estimates, differentiating (PW.5) gives the upper derivative inequalities
$$
        a_n'\le C a_n+
           C\epsilon\sum_{m=0}^n C_1^{n-m}
                              ((m+1)a_{m+1}+a_m) .                 \tag{PW.7}
$$
The same proof works on the path of negative $\tau$, using increasing path length. For detail, take the real part of the inner product in the indicated norm with each differentiated vector, using its norm as divisor when nonzero. The term $A U_\psi$ integrates to zero: in each angular frequency its symmetric flux contains a factor from the first component, zero at both endpoints. At a zero norm the upper derivative inequality holds by the equation since the leading derivative of an identically zero vector in $\psi$ vanishes. The $J$ term costs a constant. In each product apply (PW.6) and the Leibniz formula with factorial divisors. The additional derivative on $U$ costs at most $m+1$ for the vector of total order $m$, and the number of coefficient splittings of a fixed degree is absorbed by $C_1^{n-m}$. No inverse operator on the full physical domain occurs in this estimate.

We include the analytic propagation argument to justify the use of (PW.7) with an unbounded derivative index. Decrease $\lambda_0$ so $C_1\lambda_0<1/4$. On $0\le \tau\le\alpha'$ take
$$
 B_n(\tau)=M_r e^{K\tau}\lambda(\tau)^{-n},\qquad
                         \lambda(\tau)=\lambda_0-K\epsilon\tau .
$$
Choose fixed $K$ large, and $r$ so small that $\lambda\ge\lambda_0/2$. Then $B_n$ is a supersolution of (PW.7): the sum costs at most $C'\epsilon((n+1)/\lambda+1)B_n$, and the derivative supplies $K+Kn\epsilon/\lambda$. On a local interval of existence assume provisionally the weaker known bound $a_n\le C_2\gamma^{-n}$ for some $\gamma>0$. For $b_n=(a_n-B_n)_+$ the same inequalities hold with $b$ on the right, by positivity. For $z>0$ small with $z<\gamma/2$ and $C_1 z<1/2$, sum them for $\mathcal B=\sum b_n z^n$ to get
$$
            \partial_\tau\mathcal B\le C_3\mathcal B
                               +C_3\epsilon\partial_z\mathcal B .
$$
The sum is justified on compact smaller intervals of analyticity by the weaker factorial bounds, also for one more $\tau$ derivative, reducing $\gamma$ if needed for $B_n$ too. The inequalities may be used almost everywhere in $\tau$. Along a decreasing straight $z$ path with slope $-C_3\epsilon$ staying positive, an initially zero sum stays zero. This gives $a_n\le B_n$ for **every** $n$, regardless of the small test radius $z$. Repeat on short paths to cover any compact part of the current interval.

There is no loss of this conclusion at a putative earlier continuation endpoint. From the bounds by $B_n$ the Taylor series in $\tau$ centered at any real parameter in the interval converges in the indicated Fourier Hilbert norm on a uniform disk, also with the corresponding bounds for $D^k$ on a smaller disk. Indeed the mixed coefficients are bounded by $C M_r j!k!(2/\lambda_0)^{j+k}$. The $\psi$ derivatives of the four components are expressed by the equation and the identities after (PW.5), with bounded multiplications on these spaces, so there is convergence also in the corresponding first $\psi$ norm. Thus the traces and all identities persist on the new disk by analytic continuation. This gives the required weaker local radius there, to which the comparison just proved applies. By starting at points before any putative endpoint we continue past it. If necessary reserve an additional small margin beyond $\alpha'$ within the available sector. The whole real interval on either path is reached, with the stated bounds.

## PW4. Recovering the angular observations

Take the $\psi=0$ trace. The trace inequality and the just proved $\psi$ derivative bounds give polynomial costs in $1/r$ in the weighted norms throughout the continuation. The physical conormal is obtained from first derivatives with a factor at worst $C/r$ and smooth analytic chart multipliers. Indeed the scaled transverse Jacobian has an inverse bounded after the common scaling by $1/r$, the physical cylindrical radius is separated from zero and the conjugating derivative terms multiply the zero trace. The unit normal on the real face uses the positive square root near one of the sum of squares of the graph metric factors; it continues by the same algebraic formula since $H_z=O(r)$ and $H_\theta=O(r^2/d_r)$ in the working strips. All these multiplications cost at most polynomial factors by the preceding Fourier estimates. For the weak version the computations may be carried out entirely on exponentially weighted sequences. No multiplication of two uncontrolled generalized functions is used.

The solution in the logarithmic variable on every vertical path is holomorphic in a fixed smaller neighborhood of that path, by the Taylor estimates. Two overlapping such vertical rectangles from nearby real centers agree coefficientwise by identity from the common real interval. This constructs the holomorphic continuation on the indicated logarithmic cover. The estimates with $r=|s|$ give (PW.3), and in the positive-weight case Fourier summation on a smaller fixed strip gives the strong assertion. This proves PW.
