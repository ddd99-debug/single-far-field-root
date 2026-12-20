# Cost of the actual projected shape correction on the algebraic insertion

HM author corollary of mirror-dense-phase-price.md (Q1) for the fixed bodies (D25). This proof controls all smooth real normal velocities on the original full walls, using their actual outgoing solutions. The passage from a real projection to two complex quadratures is made quantitatively, independently of the pressure continuation.

## 1. Bounds with no bandwidth restriction

Let $A$ denote a fixed perturbed body from the mirror application of §3 of mirror-dense-law.md with (D25). Write $M_{\rm ref}$ for the reflection $M$ of the question in this proof, and let $P_0$ be any nonempty visible open patch of its plane. Take a smaller nonempty bounded open patch compactly inside it if necessary. Fix any constant phase $|\eta|=1$ in (8). For $H$ any smooth real normal velocity on the whole wall let $V_H$ be the true outgoing derivative, and put $W=U_A+V_H$. For any fixed integer $s_0\ge0$ set
$$
        M=2+\|H q_A\|_{H^{-s_0}(\partial A)},\qquad
                       L_M=\log(2+\log M).
$$
Then, with constants depending on the fixed problem and $s_0$,
$$
 \begin{aligned}
  \|[W\circ M_{\rm ref},q_A]\|_{L^2(\Gamma)}
                 &\ge c\exp(-C \log M\,L_M),\\
  \|\mathcal L(A)+\mathcal L'(A)H\|_{L^2(P_0)}
                 &\ge c\exp(-C \log M\,L_M^2).                      \tag{Q11}
 \end{aligned}
$$
Here $\Gamma$ is a fixed small open wall neighborhood about the insertion as in (Q1). The first bound also lower-bounds the full (10) residual there up to a fixed constant, since the omitted $H q_A$ term has zero determinant with the pressure.

For a second independent obstacle $B$ satisfying the exposure and fixed-clearance conditions of (D23), with the fixed smaller comparison ball taken strictly inside its fluid before choosing $T$, one also has
$$
        \|F_A-F_B+F_A'[H_A]-F_B'[H_B]\|_{L^2(S^2)}
                   \ge c\exp(-C \log M\,L_M^2)                       \tag{Q12}
$$
using $M=2+\sum_{D=A,B}\|H_D q_D\|_{H^{-s_0}(\partial D)}$. The prescribed incident plane is not varied. Norms of the velocities themselves on the same negative scale may replace the load norms after adjusting constants, by smooth multiplication.

## 2. Interior and boundary estimates for the actual fields

In either experiment write $W_A=U_A+V_{H_A}$ and take $Y=W_A\circ M_{\rm ref}$ in the mirror case or $Y=U_B+V_{H_B}$ in the two-body case. In the common unbounded component $E$ put
$$
                               D=W_A-Y .
$$
The field $Y$ is analytic through a fixed ball about the marked point. In the mirror case this follows from positive clearance from the reflected closed body, in the second from clearance from $\overline B$. All the actual fields admit interior bounds $C_K M$ on compact subsets $K$ of their respective own fluids, including each fixed number of derivatives and holomorphic extensions to smaller fixed complex neighborhoods. For example the Dirichlet Green representation of the outgoing solution pairs its boundary load with the normal derivative of the Green function at an interior point. On such compact sets those kernels and their fixed interior derivatives are bounded in every fixed wall Sobolev norm by the smooth boundary estimate for the scattered Green correction. This follows by solving the exterior Dirichlet problem with negative free kernel trace, using the inverse truncated estimate in §1 of mirror-dense-transfer.md and local smooth-boundary elliptic estimates. Interior Green formulas on smaller real balls then give the complex bounds.

We also use the following volume estimate up to the physical wall. If $f$ is smooth with fixed bounded support up to the wall in the own fluid, the outgoing derivative $V$ with smooth load $g$ has
$$
        \left|\int V f\right|\le C\|g\|_{H^{-s_0}}\|f\|_{H^{s_0+2}}.   \tag{Q13}
$$
Indeed solve the outgoing inhomogeneous exterior problem with source $f$ for $\Delta+k^2$ and zero wall value. Its normal derivative has $H^{s_0}$ bound by $C\|f\|_{H^{s_0+2}}$ using the same inverse, smooth-boundary elliptic regularity and trace. Green's bilinear identity against $V$ gives the assertion since the boundary term of two outgoing fields at infinity vanishes. This applies to the real components by real tests and splitting the complex pairing. The fixed total field is smooth to the wall. Locally near the marked patch $Y$ has an ordinary $C M$ bound through the wall, so (Q13) gives the same type of $C M$ dual bound there for each component of $D$.

The comparison field has a genuine lower bound of inverse power type in every fixed smaller real ball of its clearance neighborhood. On a fixed large shell outside the bodies the spherical average of $Y$ is
$$
                 \frac{\sin(kr)}{kr}+c_1\frac{e^{ikr}}{r}
$$
for some complex $c_1$, by the actual incident average and the outgoing radial equation. These two radial functions are linearly independent on any fixed open interval of positive radii. Thus its supremum there is bounded below by a positive constant independent of $M$. Propagation from the smaller real ball to this shell inside the connected own fluid of $Y$ gives the desired inverse power bound. More explicitly, cover paths from the ball to the shell and the shell by finitely many overlapping interior balls with common local analytic bounds $C M$. The elementary propagation in §4 of mirror-dense-tests.md gives a bound $C M^{1-\theta}\epsilon^\theta$ on the shell if the smaller-ball supremum is $\epsilon$. The same proof works in real dimension three by using the real diameters successively. Hence $\epsilon\ge cM^{-C}$. Applying (Q1) to $Y$ with an increased multiple of $M$ proves the first estimate of (Q11), as well as the same inequality with $Y$ in the two-body case.


## 3. From an interior error to the one real trace that survives on the wall

Fix a large open shell compactly in $E$ and let $\epsilon$ be the $L^2$ norm of $D$ there. Analytic interior propagation gives
$$
                         \sup_K |D|\le C M^{1-\theta}\epsilon^\theta
                                                                    \tag{Q14}
$$
on any fixed compact subset of $E$. Start on a smaller shell by the interior solution estimate and use a finite chain of analytic balls. We now obtain such a conditional estimate **at the wall** for the determinant
$$
                              L=[Y,q_A]
$$
even though the separate wall values of $D$ can be arbitrarily oscillatory. This step uses the real nature of $H_A$.

Use small real analytic tangential coordinates $v=(v_1,v_2)$ centered at the marked point and outward normal distance $t\ge0$ into $E$ on a compact patch of $\partial A$ entirely in the clearance ball. All fixed coefficients, $q_A$, and the two real components of $Y$ admit analytic extensions in $v$ to a common complex neighborhood. The pressure analyticity here follows from §1 of mirror-dense-transfer.md at this fixed $T$. The determinant $L$ is thus analytic with bound $C M$ there after shrinking. Regard $q_A$ and $D$ as real pairs. With $b=(q_{A,2},-q_{A,1})$ we have
$$
                   D\cdot b=[D,q_A]=-[Y,q_A]=-L
                                    \qquad\text{at }t=0
$$
because the actual trace of $W_A$ is $-H_A q_A$.

For an integer $j\ge1$ solve the local homogeneous Helmholtz equation for a pair $\Psi_j$ with Cauchy data
$$
              \Psi_j|_{t=0}=0,\qquad
              \partial_t\Psi_j|_{t=0}=b L\,e^{-j(v_1^2+v_2^2)} .
$$
Choose a nonnegative smooth tangential cutoff $\kappa$ equal to one on $|v|\le d$ and supported inside $|v|<2d$ in the chart. There is a fixed normal width $\tau>0$ on the support and constants such that
$$
 \begin{aligned}
      \|\Psi_j\|_{C^{s_0+4}}&\le C M e^{Cj}
                          &&(0\le t\le\tau,\ |v|\le2d),\\
      \|\Psi_j\|_{C^{s_0+4}}&\le C M e^{-c j}
                          &&(0\le t\le\tau,\ d\le|v|\le2d).
 \end{aligned}                                                       \tag{Q15}
$$
Indeed on sufficiently small fixed complex neighborhoods of the lateral real annulus the real part of $v_1^2+v_2^2$ is bounded below by a positive constant. There the analytic Cauchy data are bounded by $C M e^{-c j}$, and on the full chart by $C M e^{Cj}$. For the fixed analytic elliptic equation solved for its second normal derivative the factorial recursion in §1 of mirror-dense-transfer.md gives a common smaller radius and analytic bounds linear in the data bound on each such neighborhood. Cover by finitely many charts and use analytic uniqueness on overlaps. Shrink $\tau$ to get (Q15) by differentiation. No uniform Cauchy estimate for unknown nonanalytic wall data is invoked.

Take a smooth cutoff $\chi(t)$ equal to one near zero and supported in $t<\tau$, with derivatives supported a positive distance from zero. The test $\kappa\chi\Psi_j$ has value zero at the true wall. Integrating by parts with the two components of $D$ and summing gives, up to the irrelevant orientation sign,
$$
   \int_{\partial A}\kappa e^{-j|v|^2}L^2\,dS
          =\left|\int D\cdot(\Delta+k^2)(\kappa\chi\Psi_j)\right| .
$$
Only cutoff commutators remain. Terms with derivatives of $\kappa$ are bounded by $C M^2 e^{-c j}$ by (Q13) and the second estimate of (Q15). Those with derivatives of $\chi$ and no derivatives of $\kappa$ lie in a fixed compact subset of $E$ and are bounded by $C M e^{Cj}$ times (Q14). On a fixed smaller wall neighborhood $\Gamma'$ with $|v|^2<c/2$ and $\kappa=1$ we conclude, after increasing constants,
$$
            \|L\|_{L^2(\Gamma')}^2\le
                    C M^2\left(e^{-c' j}+e^{C' j}(\epsilon/M)^\theta\right).
$$
Choosing $j$ of size a sufficiently small fixed multiple of $\log(M/\epsilon)$ for small $\epsilon/M$, and using the trivial bound otherwise, proves
$$
                       \|L\|_{L^2(\Gamma')}\le C M^{1-\theta'}\epsilon^{\theta'}
$$
for some $\theta'>0$. When $\epsilon=0$ take $j$ to infinity. Together with (Q1) and §2 this gives the shell lower bound
$$
                   \epsilon\ge c\exp(-C\log M\,L_M) .                \tag{Q16}
$$


## 4. What the visible projection or the complete far field must pay

In the mirror problem set $e=\|\mathcal L(A)+\mathcal L'(A)H\|_{L^2(P_0)}$. Then $D=W-W\circ M_{\rm ref}$ is outgoing. The real component $D_r=\Re(\eta D)$ has zero value on the visible plane and normal derivative of $L^2$ norm at most $2e$ on $P_0$ in the prescribed normal. In a smaller patch the normal derivative has analytic bound $C M$ on a complex neighborhood by the interior estimates. Its $L^2$ smallness gives a bound $C M^{1-\theta}e^\theta$ on a smaller complex patch as in §4 of mirror-dense-tests.md. The analytic Cauchy solution on a small ball obeys the same bound. This follows from the factorial estimate in the transfer file, or directly by summing
$$
       D_r(x,u)=\sum_{j\ge0}\frac{(-1)^j x^{2j+1}}{(2j+1)!}
                       (\Delta_u+k^2)^j\partial_x D_r(0,u)
$$
for small normal $x$, by the analytic Cauchy estimates. By a finite chain in $E$ the real part and its radial derivative on the fixed large shell are therefore bounded by $C M^{1-\theta_1} e^{\theta_1}$ for some $\theta_1>0$. The projection is the same fixed phase on the whole patch.

Use an orthonormal **real** spherical harmonic basis. For every order $l$ and index $m$ the outgoing complex coefficient of $D$ is $a_{lm}h_l^{(1)}(kr)$. The two real coefficients of $D_r$ and its radial derivative are obtained from $\Re(\eta a_{lm}),\Im(\eta a_{lm})$ by the matrix
$$
     \begin{pmatrix}
         j_l(kr)&-y_l(kr)\\ k j_l'(kr)&-k y_l'(kr)
     \end{pmatrix},
$$
where $j_l,y_l$ are the real spherical Bessel functions. The Wronskian gives determinant $-1/(kr^2)$, bounded away from zero on this fixed shell. The recurrence in $l$ and the derivative recurrence give a bound $(C(1+l))^{C(1+l)}$ for all entries and $h_l^{(1)}$ there. For example use $f_{l+1}=(2l+1)f_l/(kr)-f_{l-1}$ starting from the elementary orders zero and one, and $f_l'=f_{l-1}-(l+1)f_l/(kr)$ for $l\ge1$. Thus the part of the full shell norm through degree $N\ge2$ is at most
$$
                     (CN)^{CN} M^{1-\theta_1}e^{\theta_1} .
$$
In the independent two-body case take $e$ to be the left side of (Q12). The full outgoing coefficient is determined by the corresponding FF4 coefficient with modulus factor $k/(4\pi)$ by the large-radius asymptotic at fixed order. Thus the same low-degree estimate holds with $\theta_1=1$.

The remaining high orders in either case have norm at most $C M e^{-c N}$. Indeed the complete $D$ has bounds $C M$ in fixed complex angular neighborhoods of the compact real shell by interior estimates. On finitely many analytic charts this gives
$$
                \|(\Delta_{S^2})^jD\|_{L^2(S^2)}\le C M(C j)^{2j}
$$
uniformly in radius for $j\ge1$, by applying the angular operator successively with equal Cauchy radius losses. The spectral tail past order $N$ costs in addition at most $(N(N+1))^{-j}$. Take $j$ a sufficiently small fixed multiple of $N$ up to integer rounding. This proves the exponential bound without an angular assumption on the velocities.

Combining with (Q16) yields
$$
           c\exp(-C\log M\,L_M)
                     \le (CN)^{CN} M^{1-\theta_1} e^{\theta_1}
                                         + C M e^{-c' N}.
$$
Choose $N$ a sufficiently large fixed multiple of $\log M\,L_M$ up to integer rounding so the last term is at most half the left side. Since $\log(CN)\le C' L_M$, taking logarithms proves the second inequality of (Q11) and (Q12). The argument used only the unbounded common exterior for propagation between the visible plane, the far shell and the exposed face. It did not identify the two true fields in any hidden chamber.
