# The full high azimuthal singular tests at an orthogonal parabolic rim

HM author calculation for the endpoint system (E5)–(E6), (E12) of oblique-edge.md. This note concerns real wavenumber in a fixed compact positive band. The singular fields are test fields, with the actual outgoing correction. They do not change the physical incident wave. We derive a nonzero $K_{2/3}$ pressure profile, its first real correction, the shifted-order formula for Fourier convolution, and a uniform approximation on the **whole** active face. We also give the real moment separation used when a physical exponent $10/3$ is present. No infinite nonlinear control result is assumed or proved here.

## 1. Conventions and estimates

Let $X=(x,u)$, $\rho=|u|$, $D=\{\rho<R\}$ and write $\varphi$ for azimuth, with $u_z=\rho\cos\varphi$. The domain is $L_f=\{x<f(u)\}$ over $D$ and $\{x<0\}$ off $D$, with the height extended by zero at and beyond the circle. Use Dirichlet on the graph $\Gamma$, Neumann on the exterior plane, and the three-dimensional outgoing end on even reflection. The graph normal points out of the lower domain. The reference smooth radial graph $f_0$ is exactly
$$
               f_0=(\rho^2-R^2)/(2R)
                       \quad\text{in a fixed collar of }\rho=R .
 \tag{H1}
$$
The behavior farther inside can include a positive closing chamber. We first allow smooth $f=f_0+e$ in a sufficiently small fixed $C^P$ neighborhood, with
$$
              \partial_\rho^a e(R,\varphi)=0
                         \quad(0\le a<P,\ \text{all }\varphi).   \tag{H2}
$$
There is no rotational requirement on $e$. More generally one can take a small $C^1$ neighborhood for the mixed inverse, with a common fixed $C^P$ bound and the jets (H2). A different version with an exactly fixed but shrinking collar is given in §7.

Let
$$
   \alpha=3\pi/4,\quad \lambda=2/3,\quad
   \phi(\theta)=\sqrt{2/\alpha}\cos(\lambda\theta),\qquad \mu=m/R .
$$
Use positive integers $m$, and $b_m(\varphi)=e^{im\varphi}$, or its opposite character, or the real cosine or sine with this order. There is no $L^2$ normalization of $b_m$ in these formulas. In (E5) take density $b_m$ at arclength $R\varphi$ and write $Z_m=Z_{b_m}$, $Q_m=\partial_\nu Z_m|_\Gamma$. Thus the prescribed local singularity is $b_m r^{-\lambda}\phi(\theta)$ modulo energy, with $S=f(u)$ in the flattened coordinates $S=r\cos\theta,\ x=-r\sin\theta$ of (E5). Write $J_f=(1+|\nabla f|^2)^{1/2}$. On the open graph
$$
                         Q_m=J_f\,\partial_x Z_m .
$$
We identify normal traces for different graphs by $u$. The measure $du$ and the actual surface measure are uniformly comparable here. For complex parameters all trace estimates use the fixed real measures.

For the profiles it is particularly convenient to parameterize the wall by
$$
              t=\sqrt2(R-\rho),\qquad v=\mu t .
 \tag{H3}
$$
This is the radius in the conformal meridian coordinates introduced below. The distinction from the (E5) distance matters in the first correction. The latter is $\sqrt2|f|=t-t^2/(2\sqrt2 R)+O(t^P)$ on the inner wall near zero.

The real functions $g_l(v)$ in the answer are defined in §§2–3. In particular
$$
 \begin{split}
     z_0(v,\theta)&=\frac{2^{1-\lambda}}{\Gamma(\lambda)}
                                  K_\lambda(v)\phi(\theta),\\
     (-\Delta_{\rm wedge}+1)z_1&=(v\cos\theta/R)z_0,\\
     g_l(v)&=\partial_\theta z_l(v,\alpha)/v,\qquad
     G_1(v)=g_1(v)+\frac{v}{\sqrt2 R}g_0(v),\\
     D_1(v)&=(\lambda+1)g_0(v)+v g_0'(v).
 \end{split}                                                     \tag{H4}
$$
The wedge is the flat infinite sector $0<\theta<\alpha$ with Neumann at zero, Dirichlet at $\alpha$. The correction $z_1$ is the unique finite-energy solution. Thus
$$
           g_0(v)=-\frac{2^{1-\lambda}\lambda\sqrt{2/\alpha}}
                          {\Gamma(\lambda)}\,\frac{K_\lambda(v)}v<0 .
 \tag{H5}
$$

**High-order estimates.** For any integer $N\ge2$, take $P\ge N+2$ in (H2). There is a fixed real cutoff $\chi(t)=1$ near zero, supported in the reference collar, such that
$$
 \begin{split}
 Q_m(t,\varphi)&=\chi(t)b_m(\varphi)\,\mu^{\lambda+1}\,A(t)
                          \sum_{l=0}^N\mu^{-l}g_l(\mu t)+E_m,\\
 A(t)&=\left[(1-t/(\sqrt2R))
               (1-t/(\sqrt2 R)+t^2/(4R^2))\right]^{-1/2},\\
         \|E_m\|_{L^2(\Gamma)}+\|F_{Z_m}\|_{C^q(S^2)}
                                      &\le C_{N,q}\mu^{\lambda-N}
                            \qquad(q\ge0\text{ fixed}).
 \end{split}                                                     \tag{H6}
$$
The model factor $\chi A$ is extended by zero outside the collar. The $L^2$ assertion is for the difference. The unsubtracted singular pressure is not in $L^2$ at the rim. For real densities the entire displayed model is real, so the same bound holds for $\Im Q_m$ on the whole wall. The far field is normalized by $e^{ik|X|}/(4\pi |X|)$. Constants are uniform under (H2) with the indicated bounds. For perturbations flat to all orders with the corresponding common bounds, the far field and the imaginary pressure for real geometry and density are smaller than every inverse power. The full complex pressure uses the truncation order shown in (H6). For just one finite $P$ the asserted order is limited by $P$.

On any fixed compact interval $I\Subset(0,\infty)$, for all sufficiently large $m$ and integers $|j|\le m/2$ one has
$$
 \begin{split}
  \mu^{-\lambda-1}Q_{m+j}(v/\mu,\varphi)
     &=b_{m+j}(\varphi)
          \left[g_0(v)+\mu^{-1}G_1(v)+\frac jm D_1(v)\right]
                 +\mathcal E_{m,j}(v,\varphi),\\
          \|\mathcal E_{m,j}\|_\infty
               &\le C_I(1+j^2)/m^2\qquad(v\in I)
 \end{split}                                                     \tag{H7}
$$
for $N\ge3$. One may take a fixed number $q$ of derivatives in $v,\varphi$ in this error after removing the carrier $e^{\pm i(m+j)\varphi}$ for a character, if $N\ge q+3$, $P\ge N+2$. For sine and cosine use the two character formulas. Equivalently use a real profile times $b_{m+j}$ plus a separate small outgoing remainder. For $\partial_x Z$ replace $g_0,D_1$ by $g_0/\sqrt2,D_1/\sqrt2$ and $G_1$ by
$$
                  \frac1{\sqrt2}\left(g_1+\frac{3v}{2\sqrt2R}g_0\right).
$$
If using $v$ equal to $\mu$ times the (E5) wall distance, add $v^2g_0'(v)/(2\sqrt2 R)$ to $G_1$ in the normal formula, with the corresponding $1/\sqrt2$ in the vertical formula. These changes do not affect the first $j/m$ term. We specify below how to use the estimates in an actual integral with a perturbed graph.

**Parameter and angular estimates.** All the (H6)–(H7) error estimates at fixed reference coordinates hold for small **complex** $e$ as holomorphic pullbacks on the fixed mixed domain, with Lipschitz estimates on smaller balls. No change of the physical graph to complex space is meant. Use fixed $du$ for (H6). For the pressure and its vertical version, (H20) gives the subtracted errors even in $H^d_\varphi L^2(dt)$ after removal of the character, without a frequency loss under $C^{P+d}$ bounds in (H2). The same angular observation applies in (H7). For small $C^{100}$ data with jets through order 65 fixed, one may use $d\le20$, $N=64$. The full demodulated trace on $t>a/M$ is bounded there by $C_a(1+M^{7/6}+|m|^{1/6})$, also for zero and negative orders, by (H21). The imaginary-part interpretation of (H6) uses real geometry and real density.

## 2. A conformal meridian chart and the real equations

Work first in the reference collar. Write $z=s+iy$, $z=t e^{-i\theta}$, and set
$$
       \rho+i x_0=R+z+\frac{z^2}{4R},\qquad
       H^2=\left|1+\frac{z}{2R}\right|^2 .
 \tag{H8}
$$
Thus a physical point of the actual collar is obtained by taking $x=x_0+e(\rho,\varphi)$ with $e$ extended by zero beyond the rim. At $s=y<0$ the reference coordinates satisfy $\rho=R+s$, $x_0=s+s^2/(2R)=f_0$. At $y=0,s>0$ the free plane is unchanged. The sector in these coordinates is exactly $0<\theta<\alpha$, and $t$ on the graph is (H3). Work in a fixed sufficiently small tube in these coordinates. In the singular normalization of (E5) use any smooth extension of the graph to the exterior plane side in its definition of $S$. First derivatives at the rim agree with the identity in (H8) and differences of the coordinate maps are $O(t^2)$ with first derivatives $O(t)$. Consequently replacing the prescribed leading singularity by $b_m t^{-\lambda}\phi(\theta)$ in (H8), also multiplying by $\sqrt{R/\rho}$, changes it by $O_m(t^{1-\lambda})$ with first derivatives $O_m(t^{-\lambda})$. This difference is in local $H^1$. No line density has been rescaled.

For the reference meridian, conjugation by $Z=\sqrt{R/\rho}\,b_m w$ removes the cylindrical first derivative. The equation is
$$
 \left[-\partial_s^2-\partial_y^2+\mu^2 C(z)-D(z)\right] w=0,
 \quad C=R^2 H^2/\rho^2,\qquad D=H^2(k^2+1/(4\rho^2)).
 \tag{H9}
$$
Indeed the meridian Laplacian acquires the factor $H^{-2}$ by conformality and the physical angular term is $-m^2/\rho^2$. On $y=0$ the weight has zero normal derivative. On the graph both the weight and the coordinate change preserve the zero trace. With scaled variables $(a,b)=\mu(s,y)$, $a+ib=v e^{-i\theta}$, the potential divided by $\mu^2$ has expansion
$$
    C((a+ib)/\mu)-\mu^{-2}D((a+ib)/\mu)
         =1+\sum_{l=1}^N\mu^{-l}P_l(a,b)+\text{remainder},
     \qquad P_1=-a/R .
 \tag{H10}
$$
Here $P_l=C_l-D_{l-2}$ in terms of the homogeneous real Taylor polynomials at zero, with negative indices zero. The expansion holds on $v<c\mu$ with remainder bounded by
$$
                   C_N\mu^{-N-1}(v^{N+1}+v^{N-1}).
$$
It holds with fixed derivatives on bounded scaled annuli as well. Thus the first correction is independent of $k$.

For $l\ge1$ solve successively
$$
               (-\Delta_{\rm wedge}+1)z_l
                         =-\sum_{a'=1}^l P_{a'} z_{l-a'}          \tag{H11}
$$
in the mixed energy space on the scaled sector. The model before cutoff is
$$
       \sqrt{R/\rho}\ b_m(\varphi)\,\mu^\lambda
                   \sum_{l=0}^N\mu^{-l}z_l(\mu t,\theta).
 \tag{H12}
$$
All profiles multiplying the angular density are real. Formula (H11) includes the $k$ term beginning at $l=2$.

## 3. Profile estimates and the first forced power

For clarity let $c_\phi=\sqrt{2/\alpha}$. The radial factor of $z_0$ has the positive representation
$$
      L(v)=\frac{v^{-\lambda}}{\Gamma(\lambda)}
             \int_0^\infty t_0^{\lambda-1}
                     e^{-t_0-v^2/(4t_0)}\,dt_0
             =\frac{2^{1-\lambda}}{\Gamma(\lambda)}K_\lambda(v).
$$
It satisfies $v^2L''+vL'-(v^2+\lambda^2)L=0$ by differentiation and integration by parts. Dominated convergence gives its leading coefficient one at zero. The differential equation gives the two convergent power series by substituting the powers $v^{\pm\lambda+2n}$. Their successive coefficient ratios are $1/[4n(n\pm\lambda)]$, so they converge normally on compact positive intervals with derivatives and give an independent basis. In particular,
$$
       L(v)=v^{-\lambda}\big(1+v^2/[4(1-\lambda)]+O(v^4)\big)
                         +c_+v^\lambda(1+O(v^2)).                 \tag{H13}
$$
No value of $c_+$ is needed below. At infinity $L$ and each fixed derivative are exponentially decreasing. For instance use half the exponent and $t_0+v^2/(4t_0)\ge v$, leaving integrability of every polynomial loss at $v\ge1$.

The right sides of (H11) are in $L^2$ with an exponential weight of some positive rate for each finite set of orders. Indeed $z_0$ is locally $L^2$, and coercivity gives each energy solution, with exponential bounds by testing with the solution times $e^{2c\min(v,T)}$ for a small positive $c$. Completing the square costs at most $c^2$ times the weighted mass. Decrease the rate a fixed amount at each of finitely many steps to allow the polynomial factors. Interior and single-face estimates on unit balls at $v\ge1$ also bound the derivatives of each $z_l$ exponentially there, after another shrink. Here and on dyadic annuli below these estimates can be obtained by tangential differences with a cutoff followed by solving for the normal second derivative on the flat face. Iteration gives any fixed derivative by Sobolev embedding. The boundary data are homogeneous and the doubled balls meet at most one face.

For $0<v<1$ the following bounds suffice for $l\ge1$:
$$
                  |D^q z_l|\le C_{q,l} v^{\lambda-q}.
 \tag{H14}
$$
We give details to include the first correction. On the angular strip, with $t_0=\log v$, finite energy and the Dirichlet endpoint give unweighted $H^1$ near $t_0=-\infty$. Cut the solution off at bounded radius. Its strip Laplacian is $v^2$ times a sum of the solution and an $L^2(v\,dv\,d\theta)$ load, plus compact annular errors. Thus after multiplication by $e^{-t_0}$ the strip load is in $L^2$. Invert on the entire strip in that weight by Fourier transformation in $t_0$ and the mixed exponents $\lambda_n=(2n+1)2/3$. The denominators $(1+i\xi)^2-\lambda_n^2$ have moduli at least $c(1+\xi^2+\lambda_n^2)$. The particular solution is $v$ times a strip $H^2$ function. The homogeneous difference can contain only $v^\lambda\phi$ since the negative exponents violate unweighted integrability at $-\infty$ and the positive ones above one violate weighted integrability at $+\infty$. Thus $z_l=O(v^\lambda)$ by strip embedding. On each small annulus scale back to unit size. The scaled right side of (H11) and its fixed scaled derivatives cost $O(v^{2-\lambda})$ by (H13) and induction on $l$, since $P_{a'}$ are regular. This is $O(v^\lambda)$ and proves (H14) by the preceding single-face and interior estimates.

In particular $g_l(v)=O(v^{\lambda-1})$ near zero for all $l\ge1$, integrable in square with respect to $dv$. We need one more fact, with $z_1$ as in (H4):
$$
          v g_1(v)=C_a v^{2/3}+C_b v^2
                     -\frac{c_\phi}{2\sqrt2 R}v^{7/3}
                     +O(v^{5/2}) .                              \tag{H15}
$$
To verify the forced term put $\beta=3-\lambda=7/3$. The leading source of $-\Delta z_1$ is $v^{1-\lambda}\cos\theta\,\phi(\theta)/R$. A particular solution is $v^\beta B(\theta)$, where
$$
 \begin{split}
      -(\partial_\theta^2+\beta^2)B&=\cos\theta\,\phi(\theta)/R,\\
      B(\theta)&=-\frac{c_\phi}{R}
         \left[\frac3{16}\cos(5\theta/3)
           +\frac3{32}\cos(\theta/3)+\frac3{32}\cos(7\theta/3)\right].
 \end{split}
$$
The last term enforces $B(\alpha)=0$, and $B'(0)=0$. Direct differentiation gives $B'(\alpha)=-c_\phi/(2\sqrt2 R)$. After subtraction the Laplace load is $O(v^\lambda)$ with fixed scaled derivatives by (H13)–(H14), including the term from $-z_1$. Repeat the strip inversion with weight exponent $5/2<2+\lambda$, now retaining the two homogeneous modes $2/3$ and $2$. The remainder is $O(v^{5/2})$, including its angular derivative by the scaled face estimate. This proves (H15).

The profiles and their open-face derivatives are real analytic on $v>0$. For $z_1$ this follows on a compact open Dirichlet face by subtracting a local analytic Cauchy solution for the analytic source with zero trace and zero normal derivative on that line. The homogeneous difference extends by odd reflection and is analytic. The particular analytic solution is obtained by the noncharacteristic analytic Cauchy theorem. The source in (H4) is analytic there by the explicit formula. Only $g_0,g_1$ require this analyticity below.


## 4. Fixed pullback and an integrable residual

For estimates involving the geometry use a fixed reference truncation, the same Dirichlet space, and a map
$$
          (x_0,u)\longmapsto (x_0+\eta(x_0)e(u),u)
$$
where $\eta$ is one over the whole range of the reference graph and the model tube, and zero sufficiently far down. Continue $e$ by zero outside the disk. This continuation is $C^{P-1,1}$ with the indicated bound, and is $C^P$ separately on the two sides. The map is the identity at the exterior plane and near the truncating hemisphere. For real perturbations it is a diffeomorphism of the required regularity. **Complex perturbation** here always means analytic continuation of the differential operators and trace factors on the fixed real reference domain. There is no physical complex surface. In particular all metric squares in the formulas for these coefficients use bilinear products, and square roots use the branch through the positive real value.

Denote the pulled-back $\Delta+k^2$ by $\mathcal P_e$. In the tube its exact formula is
$$
 \mathcal P_e-\mathcal P_0
       =-2\nabla e\cdot\nabla_u\partial_{x_0}
             +(\nabla e\cdot\nabla e)\partial_{x_0}^2
             -(\Delta_u e)\partial_{x_0}.
$$
Elsewhere the coefficients are obtained by differentiating the inverse Jacobian, whose only denominator is $1+\eta'e$ before multiplication of terms. In particular the coefficients are holomorphic in a complex neighborhood. All through §§4–6 the neighborhood can be taken as a small ball in the Banach subspace of $C^P(\bar D;\mathbb C)$ given by (H2). One may also require small $C^1$ norm and bounded $C^P$ norm, shrinking the former sufficiently given the latter. This makes the $C^2$ norm small by interpolation. Fixed positive margins inside such bounds suffice for the parameter derivative estimates below.

Let $S_m^N$ be (H12) times the cutoff $\chi(t)$ and $R_m=\mathcal P_e S_m^N$ off the edge. The cutoff preserves both homogeneous conditions on the faces. The residual satisfies
$$
        \|R_m\|_{L^2}
             \le C_N(\mu^{\lambda-N}+\mu^{\lambda+2-P})
             \le C'_N\mu^{\lambda-N} .                           \tag{H16}
$$
Indeed in (H9) the scaled equation cancels through order $N$ by (H11). Its residual has scaled transverse $L^2$ norm $O(\mu^{-N-1})$, by (H10), the polynomial times exponentially decreasing estimates of §3, and local square integrability. Restoring $\mu^{\lambda+2}$ and taking the transverse volume factor $\mu^{-1}$ in the norm proves the reference bound. Derivatives of the cutoff cost only exponentially small terms. On the model tube $|D^a e|\le C t^{P-a}$ for $a=1,2$ by Taylor's formula and (H2). Hence the perturbation costs at most a constant times
$$
               t^{P-1}|D^2 S_m^N|+t^{P-2}|D S_m^N|.
$$
The order $h$ derivatives of the model cost at most $\mu^{\lambda+h}$ times $C v^{-\lambda-h}$ for $v\le1$, or times $C e^{-cv}$ for $v\ge1$, including azimuthal derivatives since $m=R\mu$. Thus after scaling the worst profile near zero is $v^{P-3-\lambda}$, in $L^2(v\,dv\,d\theta)$ for $P\ge4$. The second term of (H16) follows.

There is also a local estimate in balls intersecting the open graph where $v\in I\Subset(0,\infty)$ and $\mu$ is large. In coordinates scaled to unit size by $\mu$, every derivative of $R_m$ through order $P-2$ costs $O_I(\mu^{\lambda+1-N})$. Use the scaled Taylor estimates in (H10) and $\mu^{-a}|D^a e|\le C_I\mu^{-P}$ there for $0\le a\le P$. In both types of estimates the residual is holomorphic in $e$, directly by the operator formula in the tube. The same bounds hold after any fixed number of parameter derivatives on a smaller ball by Cauchy's estimate. No singular $L^2$ estimate on $\mathcal P_0$ applied to the original flattened leading term alone is needed.

## 5. Uniform outgoing correction, including the normal trace

For the reference mixed outgoing inverse write $Y=G_0 R_*$ for $\mathcal P_0Y=R_*$, with loads supported in the fixed truncation. Put $\omega$ equal to distance to the rim capped at one. On a fixed ball containing all coefficient changes and the graph one has
$$
 \|Y\|_{H^1}+\|\omega D^2Y\|_2+
 \|\partial_{\nu_0}Y\|_{L^2(\Gamma_0)}
               +\|F_Y\|_{C^q(S^2)}
                   \le C_q\|R_*\|_2 .                           \tag{H17}
$$
We can take a larger ball in the argument below. The mixed outgoing energy estimate here is the usual one for the genuine mixed problem. On a large hemisphere impose the outgoing DtN of the even extension. Its degree $n$ multiplier is $k h_n^{(1)\prime}(kr_*)/h_n^{(1)}(kr_*)$ at radius $r_*$. Its imaginary part is strictly positive by the Wronskian, and its real part is $-(n+1)/r_*+O(1)$ at bounded positive $kr_*$. Equivalently use the even-end energy inverse in oblique-edge.md §1. The negative DtN in the weak form gives coercivity modulo compact terms since $H^1$ embeds compactly into volume and trace $L^2$. Imaginary flux gives zero outgoing solution by Rellich and continuation in the connected domain. Thus there is a bounded inverse, uniform on the fixed positive band by continuity. Far-field derivatives are controlled by the free representation on an outside annulus with even reflection and the energy estimate. All far-field statements use a load-free outside annulus.

For the second derivative estimate, cover each dyadic annulus of distance $\rho_*$ from the rim by balls of radius $c\rho_*$ whose doubles meet at most one face. With right hand norms on a doubled ball the estimate is
$$
 \rho_* \|D^2Y\|_2
   \le C(\|\nabla Y\|_2+\rho_*\|Y\|_2+\rho_*\|R_*\|_2).
$$
Flatten one smooth face if present. In unit scaled coordinates test tangential differences by the localized difference. Differences of the smooth coefficients cost a first derivative and a difference of the load can be moved onto the test. The normal second derivative follows from the equation. On the homogeneous Neumann plane one can instead use even reflection. The scaled estimate uses only the gradient and the scaled Laplace load, as is also seen by subtracting the mean on interior and Neumann balls and by Poincaré on Dirichlet balls. Summing with bounded overlap proves the weighted estimate.

For the unweighted pressure estimate use a smooth real vector field $B$ equal to $(-1/4,-u/\rho)$ near the rim. Its graph scalar product with the outer normal is $(\partial_\rho f_0-1/4)/J_0>c>0$ there, where $J_0=J_{f_0}$. Transition inside $D$ to $(1,0)$ so the graph product stays positive. Localize away from infinity, keeping $B_x\le0$ on the exterior plane. Integrate the divergence of
$$
  2\Re\big[(B\cdot\nabla\bar Y)\nabla Y\big]
                        -B(|\nabla Y|^2-k^2|Y|^2).
$$
Its volume integral is bounded in absolute value by $C(\|Y\|_{H^1}^2+\|R_*\|_2^2)$ by the equation. The graph contribution is $(B\cdot\nu_0)|\partial_{\nu_0}Y|^2$. The plane gradient term is nonnegative and the plane mass term is bounded by trace continuity.

To justify absence of a rim contribution first take a finite azimuthal sum of loads, dense in $L^2$ on the rotationally invariant truncation. The inverse then has just these modes. In each mode (H8)–(H9) reduce the meridian to the Laplacian with $L^2$ load locally, including the bounded zero-order term for that mode. The weight-one strip calculation of §3 gives a multiple of $t^\lambda\phi$ plus an $H^2$ meridian remainder after conjugation. Indeed two transverse derivatives of $t$ times a strip $H^2$ function cost $t^{-1}$ times strip derivatives, square integrable in the physical volume. Consequently the integral of $|\nabla Y|^2+|Y|^2$ over $t<2\epsilon$ is $O_Y(\epsilon^{2\lambda}+\epsilon^{4/3})$, using $L^6$ for the gradient of the $H^2$ part on a fixed Lipschitz collar. A radial cutoff derivative of order $\epsilon^{-1}$ therefore gives a vanishing term. Fatou on the nonnegative terms gives the trace bound for these loads with a constant independent of their Fourier range. Approximate general loads in $L^2$ and use local smooth-face estimates away from the edge to identify the limiting normal. This proves (H17).

In the tube the second-order coefficients of $\mathcal B_e=\mathcal P_e-\mathcal P_0$ are $O(\|e\|_{C^2}\omega)$ by the vanishing jets, and the first-order ones are $O(\|e\|_{C^2})$. Away from the tube a fixed positive lower bound on $\omega$ suffices. In particular $\mathcal B_e G_0$ is holomorphic on the indicated complex neighborhood as an operator on compactly supported $L^2$ loads in the fixed truncation, and its norm is small. The inverse for such loads on the reference domain is
$$
                      G_e=G_0(I+\mathcal B_e G_0)^{-1}.
$$
All bounds in (H17) hold for it, with the reference normal on the reference domain. For a real graph it solves the true problem after change of variables. On the open faces this follows by substitution. To extend weak identities for energy solutions through the rim, cut bounded tests off logarithmically between distances $\epsilon^2,\epsilon$. The squared $L^2$ cost of the cutoff gradient is $O(1/|\log\epsilon|)$, and truncation in value handles general energy tests. The outgoing mixed uniqueness argument above also applies to any such real graph. The normal of a graph-zero field expressed in reference variables transforms as
$$
                 \partial_{\nu_f}Y
                   =J_f\partial_{x_0}Y=(J_f/J_0)\partial_{\nu_0}Y,
 \qquad J_f=(1+\nabla f\cdot\nabla f)^{1/2},                     \tag{H18}
$$
because the change of variables is a vertical translation in a neighborhood of the graph. This is also the definition of the extended normal for complex parameters. Inverse, normal and far-field maps are holomorphic there.

Now set $Z_m=S_m^N-G_e R_m$. For real $e$ this is precisely (E5), since the leading terms differ by an energy field by (H8), (H13) and the energy property of the higher profiles. The difference of these two full solutions is an outgoing energy solution, with the rim removable in the weak formulation as just shown. The correction pressure and far field satisfy the right hand side of (H6) by (H16)–(H18).

On the open face $\theta=\alpha$ in (H8) the outward derivative on zero trace is $H^{-1}t^{-1}\partial_\theta$. There
$$
        H^2=1-t/(\sqrt2R)+t^2/(4R^2)=J_0^2/2,
        \qquad H^{-1}\sqrt{R/\rho}=A(t).
$$
Thus differentiating the model gives (H6) with an extra factor $J_f/J_0$. Dropping this factor makes a difference $O(t^{P-1})$ times the displayed model. Its $L^2(du)$ norm is at most $C\mu^{\lambda+3/2-P}$ by the substitution $v=\mu t$ and (H13)–(H14). This is within the error already proved. The estimates give holomorphic dependence of the **subtracted** pressure in $L^2(du)$, and of the far field in every fixed $C^q$, with the same order in (H6). They also hold for the subtracted vertical derivative with the real model divided by $J_0$.

## 6. Wall scaling, modulation and parameter uniformity

Consider the correction $Y=G_e R_m$ near $v\in I$ on the Dirichlet face. A ball of radius $c_I/\mu$ centered there has its double disjoint from the edge and the other face. In its unit rescaling the $H^1$ norm is at most $C_I\mu^{1/2}\|Y\|_{H^1}$, using $H^1\hookrightarrow L^6$ for the zero-order part. The scaled load with its available derivatives is $O_I(\mu^{\lambda-1-N})$ by §4, including the $\mu^{-2}$ of the equation. The scaled $H^{q+3}$ estimate in a smaller ball for $q+4\le P$ therefore costs $C_{I,q}\mu^{\lambda+1/2-N}$. Here the face is fixed and smooth. The estimate follows by iterating the localized difference argument of §5 in tangential directions and using the equation for higher normal derivatives, now with smooth scaled coefficients. The real part of the principal form remains uniformly positive for small complex perturbations. Sobolev embedding gives a bound on derivatives through order $q+1$ in the scaled ball. Returning to the pressure, the error divided by $\mu^{\lambda+1}$ is $O_I(\mu^{1/2-N})$, with the same estimate for $q$ derivatives in $v$ and the **scaled** azimuthal derivative $\mu^{-1}\partial_\varphi$. The extra $J_f/J_0-1$ in (H18) gives only $O_I(\mu^{1-P})$ in this normalized estimate. Ordinary azimuthal derivatives and removal of the carrier cost at most $C_q\mu^q$ for total order $q$. These estimates also hold holomorphically in the complex parameter on smaller balls. For example use the uniform local estimates above for Cauchy integrals of the energy-valued holomorphic map. The resulting Cauchy coefficients converge in the higher local norms on smaller parameter disks, by those estimates and weak compactness.

Write $h=j/m$, $|h|\le1/2$. Before subtracting the carrier, the leading part of the scaled pressure at frequency $m+j$ is that carrier times
$$
 (1+h)^{\lambda+1} A(v/\mu)
       \left[g_0((1+h)v)
             +\frac{g_1((1+h)v)}{\mu(1+h)}+O_I(\mu^{-2})\right].
$$
Taylor's formula uses $A(v/\mu)=1+v/(\sqrt2R\mu)+O_I(\mu^{-2})$ and gives exactly (H7). The errors $O_I(h^2+|h|/\mu+\mu^{-2})$ are bounded by its stated remainder, also after fixed $v$ derivatives. The preceding outgoing estimate covers the correction and any derivatives specified after (H7). The vertical and (E5) versions follow by expanding $J_0^{-1}$ and inverting the wall distance formula, respectively. For the changed real distance coordinate use the jets in (H2) for the higher-order errors. Complex-parameter statements here and below refer to fixed real coordinates $u$ or $t$, without parameter-dependent realignment.

The following stronger uniformity is useful in full Fourier convolutions. For characters with signed index $n=\pm m$ put
$$
           \mathcal Q_n(t,\varphi;e)
              =e^{-in\varphi}Q_n(t,\varphi;e)
$$
where $Q_n$ is (H6) with $b_m=e^{in\varphi}$. For $n=0$ use the constant density one. On every open annulus away from the singularity the analogous definitions apply to vertical derivatives. Both the error and the full trace restricted off the edge obey the covariance
$$
       \mathcal Q_n(t,\varphi+\sigma;e)
                   =\mathcal Q_n(t,\varphi;e_\sigma),\qquad
       e_\sigma(\rho,\varphi)=e(\rho,\varphi+\sigma).
                                                                    \tag{H19}
$$
Indeed rotating the problem also rotates the input character, producing precisely $e^{in\sigma}$ before removal of the carrier. The reference inverse and all pullback formulas have this covariance, including for complex parameters.

The $L^2(du)$ bound in (H6) for the error holds also with $dt\,d\varphi$ on the entire range $0<t<\sqrt2R$. Only a neighborhood of the disk center needs attention, where $du=\rho\,dt\,d\varphi/\sqrt2$ degenerates. The model and its residual are identically zero in a fixed neighborhood of the center. On the center portion of the face the correction has a uniform local $H^3$ estimate from its energy norm by the smooth homogeneous Dirichlet equation. This bounds its normal in $L^\infty$ by the three-dimensional Sobolev embedding, with the same order as (H6), and the same holomorphy argument applies.

Now take $d$ ordinary azimuthal derivatives after removing the carrier. On a smaller ball subject to bounds through $C^{P+d}$, the path $\sigma\mapsto e_\sigma$ has $d$ continuous derivatives in the $C^P$ space with (H2), with the corresponding norm bounds. Cartesian regularity at the center suffices since the infinitesimal rotation is a smooth vector field. The chain rule in (H19) and the Cauchy estimates in parameter give, for fixed $d$,
$$
 \|e^{-in\varphi}E_n\|_{H^d_\varphi L^2(dt)}
          \le C_{N,d}\mu^{\lambda-N},\qquad \mu=|n|/R,\quad n\ne0 .
                                                                    \tag{H20}
$$
The norm here uses the full open radial range. This proof has no frequency loss. For (H7) one may likewise use (H19) on the $C^0(I\times S^1)$ error with the carrier removed, giving $d$ ordinary angular derivatives at no frequency loss. This also applies with fixed $v$ derivatives for which the scaled estimates above hold. All these maps and estimates hold on smaller balls in the complex $C^{P+d}$ subspace with jets (H2), holomorphically. For the differentiated norms this follows as well from the chain rule expression, a finite sum of analytic derivatives evaluated on bounded linear functions of $e$. In particular differences of these errors obey the respective bounds times $C\|e_1-e_2\|_{C^{P+d}}$ by the Cauchy estimate on a ball with a fixed margin. After enlarging the constants one can include each bounded nonzero order in (H6) and (H20), since its residual and ordinary smooth-face estimates on fixed annuli have uniform bounds there. For order zero use the cutoff reference model $\sqrt{R/\rho}\,\chi(t)t^{-\lambda}\phi(\theta)$. It has an $L^2$ residual by (H9) with $m=0$ and the same perturbation estimate as §4. The subtracted pressure bound and its parameter estimates are then of order one.

For any $a>0$ and $M\ge1$, one obtains the convenient estimate
$$
 \big\|\mathcal Q_n\big\|_{H^d_\varphi L^2(a/M<t<\sqrt2R)}
       \le C_{a,d}\left(1+M^{7/6}+|n|^{1/6}\right)
                      \quad(n\in\mathbb Z).                       \tag{H21}
$$
Indeed the leading term is bounded in modulus by $Ct^{-1-\lambda}$ using the global bound $|g_0(v)|\le C v^{-1-\lambda}$, and is independent of $\varphi$ after demodulation. Its radial $L^2$ cost on the cut interval is $O_a(M^{\lambda+1/2})$. Each term with $l\ge1$ has radial $L^2$ cost $O(\mu^{\lambda+1/2-l})$ by (H14). For zero order the cutoff model has the same leading power bound. Use (H20) for the rest. This also proves (H21) for the vertical derivative, with the corresponding subtraction. Multiplication by another uniformly bounded smooth analytic graph factor, such as $J_f$ or $1/J_f$, preserves (H21) with enough angular derivatives of the factor. The same bound times $C\|e_1-e_2\|_{C^{P+d}}$ holds for differences. Equivalently, the angular Fourier coefficient of $Q_n$ at index $p$ in this radial norm is bounded by the right side of (H21) times $C_d(1+|p-n|)^{-d}$, with the same Lipschitz assertion. The constants do not impose an angular cutoff on the graph or the pressure.

For example take $N=64$, $P=66$ and $0\le d\le20$ throughout (H19)–(H21), under small complex $C^{100}$ perturbations with the first 66 radial jets of orders $0$ through $65$ fixed. The same choice more than suffices for (H7) with 20 derivatives and the corresponding holomorphic and Lipschitz estimates. No optimality is claimed.

For real-component maps the holomorphic companion of $Q_n$ is
$$
             Q_n^\sharp(e)=\overline{Q_{-n}(\bar e)} .
$$
It satisfies exactly the same estimates and has the **same** model character and profiles as $Q_n$. Indeed the model coefficients are real, and conjugation of the opposite character restores $e^{in\varphi}$. Holomorphy follows by conjugating power series. For real graph parameters this companion is the incoming test with density $e^{in\varphi}$. For general small complex parameters it is only a pullback formula. Thus the half sum and the difference divided by $2i$ extend the real and imaginary test operators on real densities by complex linearity in the density. Ordinary complex conjugation holding the signed Fourier index fixed would instead reverse the carrier.

## 7. An exact collar of variable width

Suppose instead that the real graph agrees with (H1) for $0<\sqrt2(R-\rho)<\delta$, with $0<\delta<\delta_0$ small. It can differ farther in. There is a real local pressure model times $b_m$, of the same singular normalization, for which the entire $L^2$ wall remainder and the $C^q$ far field are bounded by
$$
       C_q C_f\mu^\lambda
                    (\delta^{-1}+\mu^{-1}\delta^{-2})e^{-c\mu\delta}
                 \qquad(\mu\text{ large},\ \mu\delta\ge C).        \tag{H22}
$$
Here $C_f$ accounts for the true mixed outgoing energy and pressure estimates on the graph. It is uniform for the preceding small $C^2$ neighborhood, even if no uniform high jets are controlled. More generally one can use the separate graph constants. In particular if these grow at most polynomially in $\delta^{-1}$, taking $\mu\ge C\delta^{-q_0}$ with any fixed $q_0>1$ gives superpolynomial decay in $\mu$ uniformly in that regime. There is no assertion of uniform control across arbitrary unbounded inverse norms.

For a proof, first use only the reference differential equation in (H9) in $0<v<c_0\mu$ with $c_0$ fixed sufficiently small. The scaled potential $C-\mu^{-2}D$ is real, at least $1/2$. Give the outer arc a Dirichlet condition, and prescribe the usual two mixed rays. Build a real singular solution $W^\mu$ with leading term $v^{-\lambda}\phi$ by cutting off $z_0$ at a fixed fraction of the outer radius and correcting the scaled residual by the coercive energy inverse on this sector. That residual has $L^2$ norm $O(\mu^{-1})$ even after multiplication by $e^{c_1 v}$ with $c_1>0$ small. Indeed the potential change costs $O(v/\mu+\mu^{-2})$ and the cutoff errors are exponential. The correction has the same bound in exponentially weighted $H^1$ by the weighted test of §3. In particular the scaled $H^1$ tail of $W^\mu$ beyond radius $s\ge1$ is $O(e^{-c_1 s})$. Repeating the comparison with a cutoff sum $\sum_{l=0}^N\mu^{-l}z_l$ gives an exponentially weighted $H^1$ difference $O_N(\mu^{-N-1})$ by (H10)–(H11) and the same coercivity. On fixed compact radial annuli away from the vertex the difference has the same order in any fixed derivative by the smooth-face estimates.

In (H12) replace the sum by $W^\mu$ and let the cutoff transition at $t$ between $c_2\delta$ and $2c_2\delta$ for a sufficiently small $c_2>0$. This tube is entirely in the common geometry, since $|\rho-R|\le 2t$ there. The real local model on the wall is its normal derivative with the character factored out. Its expansion on fixed $v$ annuli is the one in (H6) to every finite order. In the three-dimensional volume the only residual is the commutator of the Laplacian with the cutoff. Before cutoff the $L^2$ norm on this transition is $O(\mu^{\lambda-1}e^{-c\mu\delta})$, and the gradient costs one extra $\mu$. The commutator thus has the norm on the right of (H22) before the inverse is applied. Correct by the true outgoing inverse. This proves (H22), with the same comparison by energy uniqueness as in §5. On fixed $v$ annuli lying below the transition by a fixed scaled margin, the outgoing correction pressure in supremum norm is bounded by another factor $C_I\mu^{3/2}$ times the right side of (H22), by the homogeneous scaled estimate of §6. This gives (H7) there in the stated superpolynomial regime. For real densities the imaginary part on the full wall is included in (H22).

For clarity about $C_f$, the small $C^2$ case follows directly from (H17)–(H18) without high-order Taylor remainders. For separate smooth graphs agreeing on an exact collar the proof of (H17) applies with graph-dependent constants. To justify the rim cutoff there without global rotational invariance, take one angular difference quotient of the energy correction on a smaller exact collar. Test by the localized quotient using a radial squared cutoff. The coefficients and faces in that collar are independent of azimuth, and the difference on an $L^2$ load moves onto the test, bounded by its first derivatives. The $L^2$ norm of the original quotient is bounded by the energy norm. Absorption gives an $H^1$ bound for the angular derivative on a still smaller collar. The second azimuthal derivative is now in $L^2$. Move it to the right in the transverse Laplace equation after conjugation by the cylindrical square root. The weight-one strip proof applies in $L^2$ of azimuth, giving the same transverse $H^2$ remainder. The coefficient of $t^\lambda\phi$ is in $L^2$ of azimuth by the strip calculation. For the rim cutoff cost, transverse derivatives of the meridian $H^2$ remainder are in $L^2_\varphi L^6$ in the transverse variables, and the first azimuthal derivative of the whole solution is already in $H^1$. The same $o(\epsilon)$ estimate on the integrated energy follows. The vector field $B$ of §5 can be changed to $(1,0)$ inside the exact collar before meeting the nonradial part of the graph. This justifies the separate real graph estimate used here.

## 8. Separating the regular moments

For comparison with a two-phase control calculation we give a profile independence assertion slightly stronger than needed for (C7) of guide-control.md. On any open subinterval $I\subset(0,\infty)$ the five real functions
$$
          vg_0,\qquad vD_1,\qquad v^2g_0,\qquad vg_1,\qquad
                                   v^{7/3}g_0                      \tag{H23}
$$
are linearly independent. A relation extends to all $v>0$ by real analyticity. In their expansions at zero the power $-2/3$ occurs only in the first and the power $1/3$ then only in the third. Remove both. Since
$$
                   vD_1=\lambda(vg_0)+v(vg_0)',
$$
the power $4/3$ has nonzero coefficient there by (H13) and does not occur in the last two. Next $vg_1$ has the nonzero coefficient at $7/3$ from (H15), absent from $v^{7/3}g_0$ whose powers are $2/3+2j$ and $2+2j$, $j\ge0$. This leaves only the last function, nonzero by (H5). Consequently the corresponding five real integrals can be prescribed on one real smooth profile supported compactly in $I$. For example the Gram matrix of (H23) with a nonnegative smooth bump weight positive on a smaller interval is positive definite. Multiply the linear combination determined by its inverse by the bump. In particular one may make the first four moments vanish and the fifth equal one.

Here is the geometric factor for using this observation. In the normal-pressure pairing of (E12) the graph-area and vertical derivative factors have already canceled, leaving $2\int h q Q_{-n}\,du$ with $q=\partial_\nu U$ the actual mixed pressure. The wall measure is
$$
                   du=(R/\sqrt2)(1-t/(\sqrt2R))\,dt\,d\varphi .
$$
Suppose the regular part of the pressure has the two terms
$$
   q_{\rm reg}=A(t)\big[c(\varphi)t+b(\varphi)t^{7/3}\big]
                       +\text{remainder},
$$
as in (C4) for $R=1$, with $c,b$ absorbing the real constants from the ray derivatives. If the lower singular coefficient is present it must be handled separately. Then
$$
           A(t)^2(1-t/(\sqrt2R))=H^{-2}
                       =1+t/(\sqrt2 R)+O(t^2).
$$
For unit $R$, the first linear correction in $A$ cancels that of the measure when the other normal is expressed with $G_1$. For input order $m>0$ and test order $|n|=m+j$, $|j|\le m/2$, the first term from $c$ in the rescaled integral has radial factor $vg_0$. Its first corrections have factors $vD_1$ at $j/m$ and $vg_1+v^2g_0/(\sqrt2R)$ at $\mu^{-1}$. The term from $b$ has factor $v^{7/3}g_0$ at $\mu^{-4/3}$ relative to the leading $c$ scale. Thus (H23) separates these terms with **real** profiles, without any finite truncation of the actual angular dependence. Equivalently a leading profile and a first-order adjustment can be used as in (C8). This computation concerns only the regular columns of the linearized equation. The first angular exponent and the genuine real invertibility in a physical solution require separate estimates and hypotheses. In particular success for an illumination containing an additional distributed wave leaves the original single-plane requirement unresolved.
