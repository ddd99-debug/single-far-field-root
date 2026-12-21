# From a vanishing excess over the critical angle to a full analytic germ

## Z1. Statement

Keep the actual circular mirror geometry of E and the five coefficients (E7), writing
$$
             h_3=\frac1{4b^2},\qquad
             \beta=-h_4=\frac{\sqrt2}{192b^3}>0 .
$$
We strengthen the opening condition in N and Y. Work with a fixed angular strip $|\Im\theta|<d_0$ as in B. Assume that on the positive arm $H_+$ is holomorphic for
$$
 0<|u|<r_0,\qquad
                  |\arg u|<\pi/2+C_0 |u|^3,\qquad C_0>\beta ,
                                                                    \tag{Z1}
$$
with its complete power asymptotics there on decreasing $C_0$ and strip width by arbitrary fixed positive margins. The radius may also decrease. These bounds imply the corresponding differentiated estimates on slightly smaller sets by Cauchy estimates and subtraction to sufficiently high order. Indeed near the angular limits one can take disks of radius comparable to $|u|^4$. A fixed angular excess as in (B1) is unnecessary.

**Theorem Z.** Under (Z1) a physical match and a real zero of $\omega=\Im(\bar c c')$ imply that the positive graph is real analytic at the entire edge. The true common exterior field extends analytically through it. As in Y, if the positive germ fails to be analytic then a match requires a nowhere vanishing degree-two coefficient with strictly monotone lifted phase and nonzero winding.

This gives a test at the critical limiting half-width $\pi/2$ with an explicit cubic correction. The exponent and constant in (Z1) here suffice for continuation. We do not assert optimality. In particular (Z1) is still stronger than the tangent disk (NC1). The proof does not assume that an opening shrinking to the critical one can simply be treated as a fixed opening.

The inputs are E, T, A §§1–3, B3, M, X, N and Y. The new step is an amplification estimate for analytic domains near the two negative roots. Each step costs a fixed constant in an error norm. Starting with a polynomially small angular margin, a logarithmic number of steps suffices. This costs a power of the inverse radius, paid for by the all-order expansions of the **same** field.

## Z2. The initial curved sectors

Use the physical components of (M1) and the characteristic variables $z,w$ there. By the match the logarithms vanish and both common arms are present, as in Y1. In the current hypotheses B3 up to the initial sector $|\arg z|,|\arg w|<\pi/4+\epsilon$ still applies. In fact that part of B3 uses the positive graph only in a fixed relative complex neighborhood of the positive real ray, to get the uniform translated estimates and the local analytic enlargement of the real wedge. The same holds for all power remainders. The further turning in B3 is replaced by the next argument.

Put
$$
       \varphi(r)=3\pi/4+h_3 r^2+\beta r^3,\qquad
       \mathcal S_a=\{0<|z|<r_1,\ |\arg z|<\varphi(|z|)+a |z|^3\}.
                                                                    \tag{Z2}
$$
For a sufficiently small fixed $a_0>0$ with $\beta+4a_0<C_0$, the data $f_i$ extend to $\mathcal S_{2a_0}$, with a fixed angular strip and their full power asymptotics on $\mathcal S_{a_0}$. We show this on the upper side. The lower follows by the corresponding inverse turn or conjugation.

The positive arm gives
$$
  z=e^{i\pi/4}(u-iH_+(u,\theta)),\qquad
  g(z,\theta)=e^{-i\pi/4}(u+iH_+(u,\theta)).
$$
Consider the sector between $\arg z=\pi/4-\epsilon'$ and the upper limit of $\mathcal S_{2a_0}$ for sufficiently small fixed $\epsilon'>0$. The map to $z$ has a holomorphic inverse on a slightly larger such set. Indeed writing $v=e^{-i\pi/4}z$, the proposed inverse through fourth order is
$$
            u=v+i h_3 v^3+i h_4 v^4+O(v^5).
$$
At the upper angular limit, $\arg v=\pi/2+h_3r^2+(\beta+2a_0)r^3$. The angular change to $u$ is
$h_3\Re v^2+h_4\Re v^3+O(r^4)=-h_3r^2+O(r^4)$ there. Its leading modulus is $r(1+O(r^2))$. Thus the fourth-order approximation lies inside (Z1) with clearance at least $c r^4$ for small $r$. This holds throughout the indicated angular interval since the approximate angular map is increasing with derivative $1+O(r^2)$ and the radial variation in the limiting angle is of higher order. Equivalently the derivative in the argument of the approximate angle minus $C_0|u|^3$ is $1+O(r^2)$. Apply Rouché on a disk of radius a sufficiently small fixed multiple of $r^4$ around the approximation. The residual at the center is $O(r^5)$ and the derivative of the correction to the identity is $O(r^2)$ there by the stated power estimates. This gives the simple root, holomorphic on the whole indicated sector, with its full asymptotics by substitution. Thus $g=-iz+O(z^3)$ and $g_z$ is bounded. The image in $w$ lies strictly inside the initial fixed sectors after reducing $\epsilon'$.

For completeness, to continue on this turn use the integral equation for the new values at first variable $z$ and second variable $w$ in a fixed convex sector inside the known one and containing all these $g(z)$. For either component the equation is
$$
 Y(z,w)=f(w)-f(g(z))-
                   \int_{g(z)}^w\int_0^z L(s,h)Y(s,h)\,ds\,dh .
                                                                    \tag{Z3}
$$
Here $L$ is the full operator of (M1) and the angular argument is suppressed. Paths from zero in the first variable stay in the curved sector and have length $\le C|z|$. For instance follow a fixed fraction of the angular interval at each radius. Such paths have speed bounded by a fixed constant when parametrized by the radius. They may be truncated on reaching a subpoint. Integrals of bounded holomorphic functions from the vertex are path independent on this simply connected sector, by joining small endpoints with arcs of vanishing length.

Equation (Z3) follows by integrating the differential equation with $Y(z,g(z))=0$ and $Y(0,w)=f(w)$. It can be solved by iteration exactly as in the uniqueness estimate following (M9)–(M11). In detail, if the maximum radius is $R$, use the weights $|z|^j$ and $(R+|w-g(z)|+C_1|z|)^j$. On the truncated radial path the displacement of $g$ is at most $C_1(|z|-|s|)$ by the speed bound. Angular Cauchy disks of radius $c/N$ change the second weight base by at most $C R/N$. After $j\le N$ iterations the bound from a uniform initial bound $B$ is
$$
 B (C N^2)^j |z|^j(R+|w-g(z)|+C_1|z|)^j/(j!)^2 .
$$
The factorials come from the two integrations. Take $j=N$ and $R$ sufficiently small on fixed smaller angular strips for normal convergence and uniqueness. All these estimates can use a slightly larger sector with the same fixed angular clearance in $w$ so that $g$ for the angular Cauchy disks remains inside. Agreement in the initial overlap follows by uniqueness in (Z3) on a fixed narrow $z$ band about $\pi/4$, using paths in that band. Taking $w=0$ by a limit gives the continued characteristic data. The same proof after subtraction of any finite characteristic polynomial solution from (A6) gives the full asymptotics. More explicitly, the difference has known input $f(w)$ minus that polynomial datum, together with the negative graph trace of the subtracted solution, both $O(R^{M+1/2})$ on disks of scale $R$ for truncation at $M$. The latter trace estimate uses the formal wall identities of E, valid under analytic inversion of the finite jet. Iteration with $R$ a fixed multiple of the point radius preserves this bound. This proves the assertion on (Z2). Reconstruct by (M1) on both curved sectors together, using paths as above in each variable and the usual two factorials for fixed angular loss. In particular all of (M2) and the two-variable power asymptotics hold uniformly there.

## Z3. Geometry of a growing margin

Take a small complex angular patch where $c_1$ and $\omega'$ are bounded away from zero. We will apply this on finite covers of an annulus as in Y3. On the original curved sectors both root graphs are common near the upper negative arm on this patch. Indeed first work with real angles near the critical one but away from its center. At real radius $r$, the actual negative arm of upper argument has argument
$$
                     \varphi(r)+O(r^4)
$$
by (E7) and the smooth continuation through the edge. Its complex conjugate has the opposite argument. Thus these points lie inside the initial sectors with margin at least $c r^3$ in argument. For varying complex angle, the same power localization follows from the implicit root calculation below. The two-phase identities follow first from the real arm and the identity theorem in the spatial variable, then by continuation in the angular annulus. For the other root use the connected continuation from the exposed arm as in N2.

Let $r>0$ be small and consider the upper-side centers
$$
       z_0=r e^{i(\varphi(r)+t)},\qquad
       D=t+a_0 r^3,\qquad 0\le t\le t_* ,                       \tag{Z4}
$$
where $t_*>0$ is a sufficiently small **fixed** constant to be chosen. We use $D$ as a positive number measuring the available angular margin. Work in (N3) with $a=z_0/(2b+z_0)$ and $\varepsilon=a^2$. For the second variable retain a **fixed physical set** at this radius throughout the steps,
$$
         \mathcal W_r=\{w\in\mathcal S_{a_0}: |w|<2r\}.
$$
Its images in the $\eta$ coordinate are bounded independently of the small radius and center, with paths from zero of uniformly bounded length and common limits at zero for the fields used here.

Fix an arbitrarily high finite order $M$. Let $\Pi_i$ be the joint power polynomials through order $M$ in (M1). The local analytic polynomial comparison is
$$
 P=\Pi_1/z_0^2,\qquad Q=(\Pi_2-m\Pi_1)/(\varepsilon z_0^2),
                  \qquad m=c_2/c_1,                             \tag{Z5}
$$
with substitution (N3). For fixed $M$ the pair is bounded holomorphic on fixed larger scaled polydisks in $\zeta,\eta$ and angular patches. Indeed the second numerator starts in degree four. Its limit pair is
$$
 \begin{split}
 P^0 &= \tfrac12 c_1((1+\zeta)^2+\eta^2),\\
 Q^0 &= P^0 R^0,\qquad
 R^0=-\frac{\omega'}{3c_1^2}(1+\zeta)\eta .
 \end{split}                                                      \tag{Z6}
$$
Thus near either simple limiting root, on fixed small disks in $\eta$ about $\pm i$ and sufficiently small fixed $\zeta$ disks,
$$
                Q=P R_\pm+e_\pm,\qquad
       R_\pm=R^0+O_M(r),\qquad e_\pm=O_M(r^{M-3}).              \tag{Z7}
$$
Here the quotient is analytic and the remainder is independent of $\eta$. To check the error, at the polynomial first-phase root the formal common wall through the available orders gives trace $O_M(r^{M+1})$ for each unscaled polynomial. More explicitly invert the wall polynomial to obtain $w(z)$ to order $M-1$ on the two graphs, by the two tangent directions and reflection. The formal restrictions of both $\Pi_i$ are then zero through degree $M$. The first-phase root in the scaled $\eta$ variable differs from this approximate root by $O_M(r^{M-1})$ since $P_\eta$ is bounded away from zero. This gives the stated bound for $Q$ there. Subtract its root value and divide by $P$ to obtain (Z7), with the bound on the quotient by simple division on fixed slightly larger disks.

At $\zeta=0$, choose centers $\eta_\pm$ at the roots of $P$ for the central angle of the patch. For sufficiently small $r$, all angle-dependent roots for this patch are within $O_M(r^4)$ of these centers. Indeed their $w/z_0$ expansions through order three are angle independent by (E7) and formal inversion. At $t=0$ the upper-to-lower root has $|w|/r=1+O_M(r^4)$ and $\arg w=-\varphi(r)+O_M(r^4)$ by the real arm expansion and the same finite jets. When $t$ varies, the root as a function of $z_0$ is $i z_0+O_M(z_0^3)$ with derivative $i+O_M(z_0^2)$, on the indicated mark. Thus for the upper-to-lower root
$$
 \frac{|w|}{r}=1+O_M(r^4+r^2t),\qquad
         \arg w=-\varphi(r)+t+O_M(r^4+r^2t).
$$
The other root has its argument in a fixed interior part of the initial sector. It follows that the disks
$$
                |\eta-\eta_\pm|<2c_0D                            \tag{Z8}
$$
lie in the image of $\mathcal W_r$, with $c_0>0$ fixed sufficiently small. This verifies the claimed common-root neighborhoods at the starting value $t=0$ as well. For the actual first-phase roots there use the power error and Rouché on smaller disks in (Z8).

All constants multiplying the output error at the next step will be independent of $M$. The comparison quantities in (Z5)–(Z8) that are used as bounded inputs have fixed limits as $r\to0$ on larger products. Their uniform bounds can therefore be chosen independently of $M$ by reducing the starting radius for each $M$. The constants in additive errors $O_M(r^{M-3})$ may depend on $M$.

## Z4. Norms with a summably small angular loss

For $d$ in a fixed compact subinterval of $(0,\infty)$ small enough inside the angular patch, let
$$
         |f|_d=\sum_{n\ge0}(1+n)^4 d^n |[y^n] f|
$$
where $y$ is displacement from its center. At one step take
$$
 \kappa=D^{1/4},\qquad l=c_1^*D,\qquad A=\kappa^2,
               \qquad d_1=d(1-10\kappa) .
$$
Here $c_1^*>0$ will be small compared with $c_0$ in (Z8), and $\kappa$ is taken sufficiently small throughout. In (X2) use $d_1$ for the angular radius and now take
$$
               B_{kn}=\max_{0\le s\le1/2}s^k(1-\kappa s)^n .
$$
Call this norm $\|\cdot\|$. We specify the uniform estimates needed from X.

* The new $B_{kn}$ is submultiplicative and $B_{K+q,m}\le 2^{N-m} B_{k_1,n_1}B_{k_2,n_2}$ for $m\le N$, just as in X4. In (X3) the norms of $J$ and $J\partial_y$ are bounded respectively by $C l$ and $C l/\kappa$. Indeed the maximizing $s$ for the numerator in $B_{k+1,n-1}/B_{kn}$ is at most $(k+1)/(\kappa(k+n))$ or is the endpoint $1/2$ when this value is larger. Use $s/(1-\kappa s)$ at that maximizer.
* Ordinary multiplication has uniformly bounded norm. For $|\eta|$ bounded as here the difference between $*_\eta$ and ordinary multiplication has norm at most $C|\varepsilon| l/\kappa^2$. To see the constants, (X13) estimates $A^q C_q$ with absolute exponential constants independent of $0<A\le1$. All subsequent bounds in X4 until the final use of the scale factors are uniform in $A$. Thus one may take $C_*=C/A$ in (X4) for angular radii in our compact interval. The bound follows by summation.
* The transformed primitive $\mathcal J_\eta$ of (X18) and $\mathcal J_\eta\partial_y$ have norms $C l$ and $C l/\kappa$ as upper bounds. Indeed the norm of the correction to the identity involving $J^2\partial_y^2$ in (X17) is at most $C|\varepsilon|^2 l^2/\kappa^2$, and $M_\zeta$ costs $O(l)$. The two factors after $J$ in (X18) commute with $\partial_y$ since their coefficients and the transformations $T_\eta$ are independent of $y$.
* For any input $G(\eta,y)$ independent of $\zeta$,
$$
 \|T_\eta^{-1}\partial_y^j G\|\le C\kappa^{-j}|G|_d,\quad
      0\le j\le2,\qquad
 \sup_{|\zeta|\le l/4}|T_\eta f|_{d(1-20\kappa)}
                                      \le C\|f\| .              \tag{Z9}
$$
The inverse bound holds also for known functions of $\zeta$ analytic on $|\zeta|\le 2l$ with the corresponding supremum on the right. Here $T_\eta^{-1}$ acts separately at each $\eta$. For the proof use the forward and backward double integral series of X6. Between angular radii with gap at least $c\kappa$ each $a$-th derivative costs at most $a!(C/\kappa)^a$ in the indicated angular norm, by the coefficient formula. In the inverse estimate use the radius $d(1-4\kappa)$ after integration. The series converges uniformly since $|\varepsilon| l/\kappa^2$ is small. For $j\le2$ the extra derivatives give the stated factors, with a polynomial in the integration index absorbed by the geometric sum. Cauchy estimates on $|\zeta|\le 2l$ give a summable factor $2^{-k}(1+k)^4$ after conversion to the $\mathcal B$ norm, since $S_k(A n^2)^2\le e^{4\kappa n}$ and $e^{4\kappa}d_1<d(1-4\kappa)$. In the forward estimate $B_{kn}\ge 2^{-k}(1-\kappa/2)^n$ supplies the starting bound for $|\zeta|\le l/4$ at radius $d_1(1-\kappa/2)$. The remaining angular gap pays for the series. For known inputs analytic on fixed larger disks in both variables the same estimates with fixed angular margins show $T_\eta^{-1}f-f=O(|\varepsilon|l)$ in $\mathcal B$, by dropping the zeroth term.

## Z5. The step estimate for the two phases

Normalize the actual functions at $z_0$ by
$$
          U=W_1/z_0^2,\qquad
          Y=(W_2-m W_1)/(\varepsilon z_0^2)
$$
in (N3). They obey, with $a_*=(1-\varepsilon\zeta\eta)^{-2}$ and $V$ as in (N4),
$$
 \begin{split}
  \mathscr L U&=0,\qquad
  \mathscr L Y=-a_*\big(2\partial_y(m'U)-m''U\big),\\
  \mathscr L&=\partial_\zeta\partial_\eta+
                              \varepsilon(a_*\partial_y^2+V).
 \end{split}                                                      \tag{Z10}
$$
This change of the dependent variables avoids a repeated loss of two powers of $r$. The comparison pair $P,Q$ satisfies (Z10) up to residuals $O_M(r^{M-3})$ on fixed larger products, by the physical formal recursion through order $M$ before the displayed scaling.

Suppose the center traces $G=U(0,\eta)$ and $H=Y(0,\eta)$ on the image of $\mathcal W_r$ are available with
$$
       \sup_\eta\big(|G-P(0,\eta)|_d+|H-Q(0,\eta)|_d\big)\le E .
                                                                    \tag{Z11}
$$
We assume the germ at the center has two actual common roots in (Z8). The data and this germ will always come from the preceding step or from Z2. We prove that, for
$$
             E+C_M r^{M-3}\le c D^2                              \tag{Z12}
$$
with a sufficiently small constant and sufficiently large $C_M$, the actual germ continues to $|\zeta|<l/4$ and throughout this product
$$
  |U-P|_{d(1-20\kappa)}+|Y-Q|_{d(1-20\kappa)}
                                  \le C(E+C_M r^{M-3}).         \tag{Z13}
$$
The constant $C$ is independent of the step, $r,D,M$.

### Axis lifting

Use a hat for $T_\eta^{-1}$ and prescribe
$$
          U(\zeta,0)=G(0)+F(\zeta),\qquad
          Y(\zeta,0)=H(0)+F_2(\zeta)
$$
for $F,F_2$ in the zero-at-$\zeta=0$ subspace $\mathcal B_0$. The unknowns $\widehat{U-G},\widehat{Y-H}$ start at $F,F_2$ when $\eta=0$. Their derivatives in $\eta$ are given by
$$
 \begin{split}
 \partial_\eta\widehat{U-G}
 &=-\varepsilon\mathcal J_\eta
       \big(\widehat{a_*}*_\eta\widehat{G_{yy}}
                                 +\widehat V *_\eta\widehat U\big),\\
 \partial_\eta\widehat{Y-H}
 &=-\varepsilon\mathcal J_\eta
       \big(\widehat{a_*}*_\eta\widehat{H_{yy}}
                                 +\widehat V *_\eta\widehat Y\big)\\
 &\quad-2\mathcal J_\eta\partial_y
                    \big(\widehat{a_*m'}*_\eta\widehat U\big)
           +\mathcal J_\eta\big(\widehat{a_*m''}*_\eta\widehat U\big).
 \end{split}                                                       \tag{Z14}
$$
Indeed apply (Z10) to the differences with the lifts $G,H$, then integrate in $\zeta$ and conjugate as in (N8). There are no derivatives of the center traces in $\eta$. Integrate (Z14) on paths from zero in the image of $\mathcal W_r$. The right-hand sides are bounded affine maps of the unknowns in the supremum of the $\mathcal B$ norm. Path lengths are uniformly bounded and the operators multiplying the unknowns have norm at most $C(l/\kappa+|\varepsilon|l)$. Thus the integrated equation is a contraction on the space of bounded holomorphic pairs with limits at the vertex. Path independence follows by holomorphy and boundedness, and (Z9) makes evaluation on smaller products legitimate. The functions constructed solve (Z10).

Use the trial data
$$
           F^*=P(\zeta,0)-P(0,0),\qquad
           F_2^*=Q(\zeta,0)-Q(0,0).
$$
Subtract the equations with the polynomial inputs and their residuals, using (Z9). The $\mathcal B$ error of the hatted pair $\widehat U,\widehat Y$ from $\widehat P,\widehat Q$ at the trial data is at most
$$
                        C(E+C_M r^{M-3}).                       \tag{Z15}
$$
Indeed terms from the hatted lifts cost $CE$, those from their two derivatives cost at most $C|\varepsilon| l\kappa^{-2} E$, and the integrated polynomial residuals cost $C_M l r^{M-3}$. For changes $h,v$ of the two trial data the linear response, independent of the base point, satisfies uniformly
$$
       \|\delta\widehat U-h\|+\|\delta\widehat Y-v\|
                    \le C(l/\kappa)(\|h\|+\|v\|) .              \tag{Z16}
$$

### Division on the moving small disks

On each $\eta$ disk of radius $c_0D$ in (Z8) use (N9) in the form
$$
        \widehat Y=\widehat U *_\eta R + s,\qquad s\in\mathcal B
               \quad\hbox{independent of }\eta .                \tag{Z17}
$$
Measure the output of division by $\|s\|+D\sup_\eta\|R\|$ on the closed disk algebra. For multiplication by $\widehat P$ the division inverse has uniformly bounded norm in this measurement. Here are details.

With ordinary multiplication by $(\eta-\eta_\pm)c_1(y)(\pm i)$ this follows by evaluation at the center followed by division and the maximum principle. On the current disks the difference from that multiplier, in the norm of the *multiplication operator* in (Z17), is bounded by
$$
     C(l+D^2)+O_M(rD+r^4)+C|\varepsilon| l/\kappa^2 .
$$
For the ordinary polynomial use Taylor expansion about the center, with $P(0,\eta_\pm)=O_M(r^4)$ uniformly and $\partial_\eta P(0,\eta_\pm)=c_1(y)(\pm i)+O_M(r)$. The angular multiplier estimates there are uniform on larger patches. The $\zeta$ terms cost $O(l)$ and the two changes from the hat and the product are bounded by Z4. Since $D\ge a_0r^3$, choose $c_1^*$ in $l=c_1^*D$ small compared with the disk constant and then $D,r$ small. The operator error divided by $D$ is small. Thus the inverse is uniformly bounded by a Neumann series. It remains so for any $\widehat U$ within $cD$ of $\widehat P$, using a sufficiently small constant.

In particular at the trial data, (Z7), (Z15) and (Z17) give
$$
    \|s\|+D\sup_\eta\|R-\widehat{R_\pm}\|
                           \le C(E+C_M r^{M-3}).                \tag{Z18}
$$
Here $\widehat{R_\pm}$ is the transform of the analytic comparison quotient of (Z7), uniformly bounded by Z4, and $\widehat e_\pm$ has the same size bound as the comparison error. It follows also for trial data changed by an amount $b_*$, with the addition of $C b_*$ on the right as long as the above smallness holds.

### Uniform solution of the two equations

Write $s_\pm$ for the two remainders. We solve $\Pi_0 s_\pm=0$ as in N3. At the trial pair and in a ball of radius $c D^2$ around it, the derivative in the variables $F,F_2$ differs by a uniformly small amount from
$$
                  (h,v)\ \longmapsto\
                \big(v-b_+(y) h,\ v-b_-(y) h\big),
       \qquad b_\pm(y)=\mp \frac{i\omega'}{3c_1^2}.             \tag{Z19}
$$
To see this differentiate (Z17). The divided input is
$\delta\widehat Y-\delta\widehat U *_\eta R$. By (Z16), (Z18), (Z6)–(Z7) and (Z12), this differs from the constant-in-$\eta$ input $v-b_\pm h$ by at most
$$
      C\big(l/\kappa+D+|\varepsilon| l/\kappa^2\big)
                         (\|h\|+\|v\|)+O_M(r)(\|h\|+\|v\|).
$$
Indeed $R^0$ on the small disks differs from $b_\pm$ by $O(D+l)+O_M(r)$ in norm, while the quotient error in (Z18) is bounded by $C D$ after division by $D$. The inverse for (Z17) returns an $\eta$-independent input unchanged as its remainder, including in the deformed product. Its bounded remainder norm proves the derivative claim.

Since $\omega'$ is bounded away from zero here, (Z19) is uniformly invertible on $\mathcal B_0^2$. By (Z18) the residual at the trial pair is $O(E+C_M r^{M-3})$. Apply the contraction mapping theorem, subtracting from the input the residual acted on by the inverse in (Z19). The derivative bound makes this map a contraction with constant, say, $1/2$. It maps the ball of radius $cD^2$ into itself by reducing the constant in (Z12) and taking $C_M$ large enough. Thus the change of the trial pair is bounded by $C(E+C_M r^{M-3})$.

The actual two common roots at $\zeta=0$ give $s_\pm(0,y)=0$ by evaluation there, as in N3. Thus these solutions have both common graphs. The identification argument of N5 applies to (Z10) as well. At equal lower orders the two new differences have constant coefficients in $\eta$, and the two derivative ratios for $Y$ over $U$ are distinct at the initial roots by closeness to $b_\pm$. To check the latter, (Z11) gives errors in the $\eta$ derivatives of at most $C E/D$ on smaller disks by Cauchy estimates, while (Z6)–(Z8) give the indicated limits for the comparison pair. Alternatively one can return to the two original components with their nonzero ratio difference at each fixed nonzero $z_0$. Consequently the functions agree with the actual germs. Equation (Z13) now follows from (Z15)–(Z16) and the forward estimate in (Z9).

## Z6. Iteration and passage to an opening of fixed size

Fix the angular patch initially with radius $d_{\rm in}$ in the norm $|\cdot|_d$, allowing fixed margins on a larger patch for all the analytic inputs. Use the uniform estimates in Z4–Z5 for $d\in[d_{\rm in}/2,d_{\rm in}]$. Choose a small constant $\lambda>0$ and advance
$$
       t_{j+1}=t_j+\lambda D_j,\qquad
       D_j=t_j+a_0 r^3,\qquad t_0=0 .                            \tag{Z20}
$$
Shorten the final step if necessary to stop at $t_*$. For each step the next center is within $|\zeta|<l/8$ in the current chart by (N3), taking $\lambda$ sufficiently small compared with $c_1^*$. Its common simple roots remain inside the current disks of (Z17). Indeed the roots of $P$ vary by $O(l)$ there, the angular variation at the center is $O_M(r^4)$, and the true perturbation from (Z13) is small compared with $D_j$ by (Z12). Use the lower bound on $P_\eta$ and Rouché on the smaller disks. The zero remainders in (Z17) give the common identities for those roots after applying $T_\eta$. After switching charts the roots are the ones near the comparison roots of the new center by the same estimates. All comparisons use the same $\Pi_i$ in the physical variables.

Before any shortened last step the margins in (Z20) increase geometrically by the factor $1+\lambda$. Thus the number of steps is at most $C_2+C_3\log(1/r)$ and
$$
            \sum_j D_j^{1/4}\le C_\lambda(t_*+a_0 r^3)^{1/4}.
$$
Choose $t_*$ small enough and then $r$ small. The cumulative reductions $d\mapsto d(1-20D_j^{1/4})$ leave $d\ge d_{\rm in}/2$. This choice is consistent since all constants used to fix $\lambda$ were uniform on the indicated compact angular interval and for all sufficiently small $D$.

Keep the same physical $\mathcal W_r$ through all these changes of center. Evaluation at the next center gives the traces in (Z11). The rescaling factors in (Z5) and in the definition of $U,Y$ change by bounded ratios since the modulus $r$ is fixed. Thus (Z13) gives
$$
                   E_{j+1}\le C_4(E_j+C_M r^{M-3}).            \tag{Z21}
$$
The initial error $E_0$ is at most $C_M r^{M-3}$ by Z2 and angular Cauchy estimates on a slightly larger angular patch. The constants $C_2,C_3,C_4$ can be fixed independently of $M$ as explained in Z3. For all these steps (Z21) therefore gives $E_j\le C'_M r^{M-3-C_5}$ for some fixed $C_5$. This is first an induction as long as (Z12) holds. Choosing $M>10+C_5$ and reducing $r$ ensures that the error is small compared with $D_j^2\ge a_0^2 r^6$, so the induction never stops early.

This proves continuation of the actual data $f_i$ along every path (Z4) to $t=t_*$. Indeed one evaluates the continued functions at $w=0$ and undoes the physical normalization. The germs agree along the path by identification in Z5. They glue also as the radius $r$ varies. For each given radius the finite chain of open disks along the whole compact path is valid also for sufficiently close radii, with overlaps and initial germs in the original curved sector. By uniqueness of continuation along a given path, the chains for those nearby radii give the same germs on the common parameter neighborhood. This supplies a holomorphic continuation on an open angular sector of half-width strictly larger than $3\pi/4$ after carrying out the corresponding construction on the lower side. The lower side uses the reflected argument or conjugation of the original components and angular patches. The same data retain their full power expansions on smaller sectors. In fact one may run the argument for arbitrarily high $M$ with the same sector and angular margins and smaller starting radius. The germs are independent of $M$ by the same uniqueness. Inequality (Z21) then gives arbitrary prescribed orders by comparison with the corresponding higher truncations. Scaled derivatives follow on smaller sectors. Reconstruct the two-variable functions as in N5.

Finally, an identically zero $\omega$ is excluded as in Y2. At any other real zero use (Y2) and a sufficiently small fixed angular annulus about it. On this annulus $c_1,\omega'$ are nonzero. The preceding continuation to a strictly larger half-width can be performed on finitely many angular patches covering a circle in the annulus. Use their minimum positive spatial increment and fill the enclosed angular disk by the Cauchy argument of Y3. On the resulting product the hypotheses needed for N and Y3–Y5 are satisfied. The true negative roots are common by the original match, and the angular strip at the initial spatial sector of B3 is available around the whole circle for N6. These results give full analyticity at the edge and prove Theorem Z.

The argument used a margin of order $r^3$ past the prospective common roots in the **characteristic** variables. The positive-wall hypothesis (Z1) provides this margin with the sign of the quartic coefficient included. Merely reaching the tangent disk of (NC1) does not supply it, and the proof has not converted a smooth physical match into (Z1).
