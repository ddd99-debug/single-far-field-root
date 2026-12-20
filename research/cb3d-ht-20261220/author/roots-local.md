# Can two smooth materials have the same complete complex far field for one fixed plane?

## Local tests of the reflected phase on rough stars

Author calculations for the prescribed unit plane. These tests apply to the **actual** far fields of the two obstacles. They do not decide the full CB problem. Normalize the given frequency to one by a change of length scale, and write $p(X)=e^{id\cdot X}$, $|d|=1$. Use the FF4 convention with outgoing coefficient $F/(4\pi)$.

The distinction between types of phase convergence is essential. In [roots-rough.md](roots-rough.md) the true star-shaped pair has different limiting radial phases in every finite $L^p$ on the incoming side, yet its actual far-field difference tends to zero in absolute norm. Here there are two ways to infer a lower bound from phases.

* On a curved patch with two clear directions, a weak limit weighted by the actual area and radial normal gives an inequality with a variance cost. The slope need not be uniformly bounded. The other parts of the bodies need not converge to the same shape or be convex.
* For a bounded physical shell about a large sphere, there is also a test with **no slope or area bound**, even on the tested patch. The exceptional directions must be small for a specific energy capacity. Ordinary area alone cannot replace it. Small arcs of phases outside such exceptional sets suffice in a quantitative version, even without convergence.

These are leading-order tests at increasing sizes with $k,d$ fixed. They complement [ray.md](ray.md), where a next-order equation for smooth comparisons can distinguish some resonant separations that the leading phase cannot. No conclusion about analytic continuation along a fast-flat seam, as in [pressure-ray.md](pressure-ray.md), is used here.

## 1. Visible patch, assumptions and the weak data inequality

Consider a small fixed surface patch $\Gamma$ with nonzero Gaussian curvature $\kappa$, parametrized by normal $n\in V\subset S^2$ and position $Y(n)$. Use area $dS=dn/|\kappa(n)|$ and suppose $d\cdot n<0$, bounded away from zero. Put
\[
         \beta=-d\cdot n,\qquad \omega_n=d-2(d\cdot n)n .
\]
We can shrink the patch so that projection onto $d^\perp$ is one-to-one and every line through one point in the direction $\omega_n$ meets the local reference patch at that point only, transversely. This last property follows from the positive lower bound on $n\cdot\omega_n$ and a sufficiently small chart.

There are two families of actual legal star-shaped bodies $A_R,B_R$ in $|X|\le C_0R$, where $R\to\infty$. Assume strict star shape with respect to zero for each body, without a uniform bound on the radial normal component. The tested portions of the actual walls have the parametrizations
\[
       X_{j,R}(n)=R Y(n)+a_{j,R}(n)n,\qquad |a_{j,R}|\le C_1,
                        \qquad j\in\{A,B\}.                     \tag{L1}
\]
These are one-to-one smooth normal graphs in the patch. In the scaled variables $X/R$ assume the material is locally on the inward side and the two directions are clear on compact subpatches. Specifically, for each compact $V'\Subset V$, the rest of each scaled wall has a fixed positive distance from the rays
\[
           Y(n)-t d,\quad Y(n)+t\omega_n,\qquad
                                 t\ge0,\quad n\in V' .
\]
Small fixed interior segments just beyond the endpoints into the body, in directions $d$ and $-\omega_n$, have surrounding open sets inside the scaled materials, locally uniformly on the patch. These last conditions follow also if fixed inner collars stay inside on compact subsets. The remainder of each body is otherwise unrestricted. The normal graph itself may have very large derivatives and many intersections with a nearby line.

Use the genuine density and support factor
\[
         \rho_{j,R}=\frac{dS_{j,R}}{R^2 dS},\qquad
         \beta_{j,R}=\frac{X_{j,R}\cdot\nu_{j,R}}{R}>0,\qquad
         W_{j,R}=\frac{\rho_{j,R}}{\beta_{j,R}},\qquad
         z_{j,R}=e^{2i(d\cdot n)a_{j,R}} .
\]
The symbol $\beta_{j,R}$ is a support factor and need not be close to $\beta$. For a spherical reference centered at zero, $Y(n)=n$,
\[
 W_{j,R}=(1+a_{j,R}/R)
      \left(1+\frac{|\nabla_{S^2} a_{j,R}|^2}{(R+a_{j,R})^2}\right).   \tag{L2}
\]
In particular locally bounded integrals of $W$ allow unbounded pointwise slopes. For the present test suppose along the sequence we have the locally finite weak limits of measures
\[
            W_{j,R}\,dS\rightharpoonup \nu_j,\qquad
            W_{j,R} z_{j,R}\,dS\rightharpoonup Z_j\,d\nu_j.       \tag{L3}
\]
Here $|Z_j|\le1$ and $dS\le C d\nu_j$ on compact subpatches. The latter follows since the area density of a bounded normal displacement divided by $R$ is bounded below by the area distortion of the parallel tangent directions, and $\beta_{j,R}\le C_0$. Thus $Z_j$ has a well-defined $dS$ class.

There is a fixed $C_\star$ depending only on the common housing bound $C_0$ such that for every $b\in C_c^\infty(\Gamma)$ not identically zero,
\[
 \begin{split}
 \liminf_{R\to\infty}\frac{\|F_{A_R}-F_{B_R}\|_{L^2(\omega(V))}}{R}
  \ \ge\ \frac{2\pi}{\|\sqrt{\beta}\, b\|_{L^2(dS)}}\left[
     2\left|\int_\Gamma \beta b (Z_A-Z_B)\,dS\right|
      - C_\star\sum_{j=A,B}
          \left(\int |b|^2(1-|Z_j|^2)\,d\nu_j\right)^{1/2}
                  \right]_+ .                                    \tag{L4}
 \end{split}
\]
Here $\omega(V)=\{\omega_n:n\in V\}$. In particular if $|Z_j|=1$ almost everywhere for their respective measures, the lower bound optimized over the tests is
\[
                 4\pi\|\sqrt\beta (Z_A-Z_B)\|_{L^2(dS)}.           \tag{L5}
\]
One may also use only a smaller open patch where the variance measures vanish. A mismatch of the two limiting phases with this property gives a positive multiple of $R$ in the actual far difference on the reflected patch. For a half-turn pair with the corresponding rotated geometry it gives half as much for the odd projection. If the right hand side of (L4) is zero the estimate makes no claim of equality.

### 1.1. The weak bound on the true pressure

For one of the bodies let $q=\partial_\nu U$ be the true complex pressure. There is a uniform estimate
\[
       \int_{\partial A_R}(X\cdot\nu)|q|^2\,dS_R
          +\int_{\{|X|<C_2 R\}\cap G_{A_R}}
                              (|U|^2+|\nabla U|^2)\,dX
                                                 \le C_\star^2 R^3     \tag{L6}
\]
for any fixed $C_2>C_0$ chosen in advance, with $C_\star$ depending on the chosen housing. Take a smooth radial cutoff $\chi$ equal to one inside $B_{C_2}$ and supported in $B_{C_3}$, $C_3>\max(C_2,1)$. Set
\[
             w=U-(1-\chi(X/R))p,\qquad f=(\Delta+1)w .
\]
This $w$ is outgoing, has zero trace and $f$ has norm at most $K R^{1/2}$ for $R\ge1$, where $K^2=\|\Delta\chi\|_2^2+4\|d\cdot\nabla\chi\|_2^2$. With $B(r)=\max(C_3 R,r)$ put
\[
      Mw=X\cdot\nabla w+(1-i B(r))w,\qquad
      J=2\Re(\overline{Mw}\nabla w)+X(|w|^2-|\nabla w|^2).
\]
Direct differentiation gives
$\operatorname{div}J-2\Re(\overline{Mw} f)=|\nabla w|^2+|w|^2$
inside $C_3 R$, and $|\partial_r w-iw|^2+|\nabla_{\tan S_r}w|^2$ outside it. The flux at infinity vanishes, the two local formulas have a common interface flux, and on the body $J\cdot\nu=(X\cdot\nu)|q|^2$. Hence, writing $E$ for the squared energy norm of $w$ inside $C_3R$ in the exterior,
\[
    E+\int_{\partial A_R}(X\cdot\nu)|q|^2
                   \le 6C_3 K R^{3/2} E^{1/2}.
\]
Taking $C_\star=6 C_3 K$ suffices for (L6). This uses the star sign only, with no division by a minimum radial normal. It also bounds the wall-pressure distribution acting on arbitrary smooth scaled tests supported in a fixed box. Indeed the zero extension of $U$ has distributional Helmholtz source $q\,dS_R$, so testing with a smooth extension and using (L6) loses at most a fixed power of $R$ for bounded scaled test derivatives.

On the tested graph define
\[
       m_R(n)=\rho_R(n) q(X_R(n)) e^{-id\cdot X_R(n)} .
\]
Then
\[
        \int_V |m_R|^2/W_R\,dS\le C_\star^2 .                     \tag{L7}
\]
In particular the local pressure measures have bounded variation on the compact subpatches where (L3) holds. They are not presumed to converge as functions in unweighted mass.

## 2. Two interior tests that select only the marked patch

We give details of the calculation because a reflected ray can meet other parts of a nonconvex wall. Set $G(X)=e^{i|X|}/(4\pi|X|)$. The true zero-extended equation gives
\[
 F(\omega)=-\int_{\partial A_R}e^{-i\omega\cdot Y}q(Y)dS_Y,\qquad
 p(X)=\int_{\partial A_R}G(X-Y)q(Y)dS_Y
                                     \quad (X\in A_R).            \tag{L8}
\]
Here $\omega$ in a test is a direction of evaluation of the **single known column**, not another illumination. For a smooth family $b_\omega$ compactly supported in a common interior region in scaled coordinates, let
\[
 \begin{split}
 A_{\omega,R}(y)&=R^{-1}e^{iR\omega\cdot y}
         \int G(X-Ry)b_\omega(X/R)e^{-i\omega\cdot X}\,dX,\\
 B_\omega(y)&=\int_0^\infty b_\omega(y+t\omega)\,dt .
 \end{split}
\]
Use support a fixed distance from either scaled wall. Testing the second line of (L8) by the volume amplitude gives
\[
  R^{-2}\int_{\partial A_R} q(Y)e^{-i\omega\cdot Y}
                                      A_{\omega,R}(Y/R)\,dS_Y
          =\int b_\omega(x)e^{iR(d-\omega)\cdot x}\,dx .          \tag{L9}
\]
The right side is rapidly small away from $\omega=d$.

### 2.1. A uniform line test and its flat portion

Uniformly for scaled $y$ in the housing away from the supports, and on compact angle patches,
\[
                  A_{\omega,R}(y)=\tfrac i2 B_\omega(y)+O(R^{-1}) \tag{L10}
\]
in every fixed number of derivatives of $\omega,y$. To see this, insert $X=Ry+Rt\theta$ to obtain
\[
       \frac R{4\pi}\int_0^\infty t\,dt
           \int_{S^2} b_\omega(y+t\theta)
                                  e^{iRt(1-\omega\cdot\theta)}d\theta .
\]
Here $t$ lies in a compact positive interval. The circular average of the amplitude at latitude $\omega\cdot\theta=v$ is smooth in $v$ to both ends by Taylor's theorem and angular averaging. This also holds with parameters using smooth local rotations of the pole. Repeated integration by parts in $v$ gives the first endpoint at $v=1$ in (L10). At $v=-1$ every term has phase $2Rt$ and integrates rapidly to zero in $t$. The errors after arbitrarily many integrations have uniform derivatives by using the rotated pole coordinates.

If the entire forward line misses the support by a positive margin the expansion is rapidly small with all fixed derivatives. More importantly, take a narrow interior cylinder parallel to $\omega$ with longitudinal factor of integral one and transverse factor equal to one on a smaller cylinder, having smooth compact support. For $y$ upstream of that cylinder with the line in this smaller transverse disk, the full expansion is
\[
                      A_{\omega,R}(y)=i/2+O(R^{-M})
                                  \quad\text{for every }M,        \tag{L11}
\]
including all fixed derivatives on compact subsets of those conditions. Indeed near $v=1$ the transverse factor is locally constant. The $k$-th derivative of the averaged longitudinal factor there is $t^k$ times its $k$-th longitudinal derivative. The power $t^k$ cancels the corresponding inverse power from the integration by parts. The integral in $t$ of each such derivative of positive order is zero, since the longitudinal support is strictly ahead. This proves (L11) even at other remote walls that would be encountered on the same incoming line.

### 2.2. Incoming demodulation

Test (L9) at $\omega=d$. Project a compactly supported test $\psi(n)$ on the marked patch onto $d^\perp$ by the local bijection. Multiply that function by a smooth longitudinal bump of integral one inside the material just after the marked surface. This is done on small charts, then summed, so that its support stays a fixed distance from the scaled walls. On the marked patch $B_d(Y(n))=\psi(n)$. Any scaled point of the remainder of the wall has a forward line missing this support by a uniform margin whenever the projected coordinate lies in the support of the test. This follows from the incoming clearance and taking the longitudinal bump sufficiently close to the marked patch. At other projected coordinates one can use the same conclusion outside a small neighborhood of the support. In particular (L10) gives rapid decay on the remainder. These tests may be localized by a smooth cutoff in the scaled coordinates near the marked graph, chosen one on a neighborhood of the active part and supported away from every other wall piece. The complement contributes a rapidly decreasing quantity by (L6), using the zero-extended equation and a cutoff supported near the scaled wall, away from the source. This argument does not multiply a remote pointwise error by an unknown total surface area.

On the marked graph the $O(1/R)$ remainder can be integrated by (L7) and local finiteness in (L3). The shift from $Y(n)$ to $X_R(n)/R$ is also $O(1/R)$. Finally $\int b_d=\int \beta\psi\,dS$ by projection. We obtain
\[
           m_R\,dS\rightharpoonup 2i(d\cdot n)\,dS
                                           \quad\text{locally}.   \tag{L12}
\]
Initially this is a distributional assertion. Here it extends to continuous compactly supported tests by the variation bound. Below we also use a version with only smooth tests when (L3) is unavailable.

### 2.3. Selecting the outgoing direction

For a direction $\omega=\omega_n$ define
\[
        n_+(\omega)=(\omega-d)/|\omega-d|,\qquad
        \phi(\omega)=(\omega-d)\cdot Y(n_+(\omega)).
\]
Take a smooth test $a$ compactly supported on a small reflected patch. Use (L9) away from $d$ with the cylinder of (L11) centered a small fixed distance **inside** the material on the line $Y(n_+)-t\omega$. Combining (L8) and (L9) gives
\[
 \begin{split}
  \frac1R\int a(\omega)e^{iR\phi(\omega)}F(\omega)\,d\omega
    &=-\frac1{R^2}\int_{\partial A_R}q(Y)\mathcal J_R(Y/R)\,dS_Y
                                                  +O(R^{-M}),\\
  \mathcal J_R(y)&=
     R\int a(\omega)\,[1-2A_{\omega,R}(y)/i]\,
                                  e^{iR(\phi(\omega)-\omega\cdot y)}d\omega .
 \end{split}                                                       \tag{L13}
\]
The remainder holds for every fixed $M$. The ambient derivative of $\phi$ with respect to $\omega$ is $Y(n_+)$ since changes of $Y$ are tangent to the patch. Hence angular stationarity requires $y$ on the entire line $Y(n_+)+\mathbb R\omega$.

On a neighborhood of any unmarked wall stationary point, the outgoing clearance puts it strictly behind the cylinder, with its line inside the smaller transverse disk. The amplitude there is rapidly small by (L11). Off neighborhoods of these points the phase gradient is bounded away from zero uniformly and angular integration by parts gives rapid decay also. More explicitly, choose the cylinder length and location smaller than a fixed fraction of the clearance. In a fixed scaled box the set of pairs $(y,\omega)$ near stationarity on a remote wall is then contained in the open region where (L11) holds, after taking the transverse frequency neighborhood small enough. Compactness gives a uniform lower bound on the complement. The same reasoning removes any part of the local graph outside a neighborhood of the active stationary region by shrinking the test chart. These estimates hold in every fixed number of $y$ derivatives by increasing the number of integrations. As for (L12) the pressure distribution on all remote walls can therefore be paired with them using (L6). In particular a further interior intersection with the same line has not been assumed absent.

On the marked graph the cylinder factor is rapidly small near the critical point itself, because its support is strictly behind the outgoing endpoint. The stationary Hessian of $\phi-\omega\cdot Y(n)$ at $\omega_n$ is nonsingular with absolute determinant $1/(4|\kappa(n)|)$. Indeed it is the inverse of the differential of the Gauss map on the tangent plane at $n$, divided by $|\omega-d|$, composed on both sides with the orthogonal projection from $\omega^\perp$ to $n^\perp$ and its transpose. The absolute projection determinant is $\beta$, and $|\omega-d|=2\beta$. Write $\sigma_*$ for its signature, constant on the small patch. The critical value is $-d\cdot Y(n)$ and its derivative in $y$ is $-\omega_n$. Thus, uniformly in $n$ and $|s|\le C_1+1$ on compact subpatches,
\[
 \mathcal J_R(Y(n)+s n/R)=e^{-id\cdot (RY(n)+s n)}
    \left[4\pi e^{i\pi\sigma_*/4}\sqrt{|\kappa(n)|}\,
                  a(\omega_n)e^{2i(d\cdot n)s}+O(R^{-1})\right].   \tag{L14}
\]
After the displayed phase has been factored, the error is controlled in any fixed number of $n,s$ derivatives. Here the parameters $n,s$ are independent. No derivative of $a_{j,R}(n)$ is taken. For this uniform stationary phase estimate, separate the shifted phase into $R(\phi-\omega\cdot Y(n))$ and the smooth fixed-size factor $\exp(-i s\omega\cdot n)$. Use compact charts, nonstationary integration by parts and the local Morse coordinates about the fixed critical point. In the quadratic coordinates the factor in dimension two is $(2\pi/R)e^{i\pi\sigma_*/4}$ times the inverse square root determinant. For example this follows by Fourier transforming a smooth compactly supported amplitude against the quadratic exponential with an initial Gaussian damping. The transformed phase correction at frequency $\xi$ is bounded in modulus away from one by at most $C|\xi|^2/R$ in the sense $|e^{i Q(\xi)/R}-1|\le C|\xi|^2/R$. Integrating against the rapidly decaying transform gives the error, also after fixed parameter derivatives of the amplitude. The coordinate changes may be chosen smoothly in the parameter by diagonalization of the nonsingular Hessian form locally and the Morse lemma with parameters. This proves (L14).

Combining (L13)–(L14) and (L7), with $b(n)=\sqrt{|\kappa(n)|}a(\omega_n)$, gives
\[
          \frac1R\int a e^{iR\phi}F
             =-4\pi e^{i\pi\sigma_*/4}
                                      \int b\,m_R z_R\,dS+o(1).  \tag{L15}
\]
Also $\|a\|_2^2=4\int\beta |b|^2\,dS$ by the Jacobian $4\beta$ of the reflection map in the normal variable. One can cover a compactly supported test by several small patches and use a partition of unity in the $\omega$ variable.

### 2.4. Passing to weak phases without discarding their variance

For any smooth complex $h$ on the support of $b$,
\[
 \left|\int b m_R (z_R-h)\,dS\right|
             \le C_\star
                   \left(\int |b|^2 |z_R-h|^2 W_R\,dS\right)^{1/2}.
\]
By (L3) the integral on the right tends to
\[
                      \int |b|^2(1-|Z|^2+|Z-h|^2)\,d\nu .
\]
Apply (L12) to $bh$, then approximate $Z$ in $L^2(d\nu)$ on the support by smooth functions. This is legitimate for the finite regular measures there, and $dS\le C d\nu$. Hence
\[
   \limsup\left|\int b m_R z_R\,dS
                -\int b\,2i(d\cdot n)Z\,dS\right|
               \le C_\star
                     \left(\int |b|^2(1-|Z|^2)\,d\nu\right)^{1/2}.
\]
Subtract the two instances of (L15) and apply Cauchy–Schwarz on the angular patch. This gives (L4) and, by the dual norm, (L5). In particular there has been no passage of a product of two weakly convergent factors to the product of their limits.

One consequence is useful for genuine microstructure. If in (L2) the squares of the physical slopes are uniformly integrable in a patch, and $z_R$ converges in measure there to a unit-modulus function $Z$, then every subsequential pair of weighted limits has the form in (L3) with that same $Z$. This follows by truncating the weights at a fixed height and then using uniform integrability. It gives (L5) without a pointwise slope bound. Weak convergence of $z_R$ in unweighted mass to a function of modulus one also implies strong convergence there, by equality of the mass norms. For a nonunit weak limit, (L4) allows a positive lower bound when the phase discrepancy dominates the measured variance. It does not assert determination of the pressure-weighted phase by the first unweighted moment.

## 3. Removing all area and slope bounds in a fixed shell

For this part assume the full physical wall is a smooth radial graph
\[
                  r=R+a_R(n),\qquad |a_R|\le C_1 .
\]
The derivative bounds may diverge arbitrarily. The two tested patches are spherical in the scaled limit, so $\Gamma$ is a patch on $S^2$, with the same illumination convention as before. Every compact patch with $d\cdot n<0$ has the two clear directions required in §2. No convergence of offsets is needed on the rest of the sphere. We derive a pressure estimate using volume energy with **no** factor involving wall area.

### 3.1. A fixed-width energy estimate

For any fixed $L>C_1+2$, the true total extended by zero satisfies
\[
              \int_{R-L<r<R+L}\big(|U|^2+|\nabla U|^2\big)dX
                                                        \le C R^2 . \tag{L16}
\]
The constant depends on the fixed widths but not on the angular derivatives. We give the proof because (L6) by itself loses a power of $R$ here.

Set $v=rU$, $a(n)=R+a_R(n)$. In $r>a(n)$ one has
$v_{rr}+r^{-2}\Delta_n v+v=0$. Define
\[
      P=(\,|v_r|^2+|v|^2-r^{-2}|\nabla_n v|^2,\
                               2r^{-2}\Re(\overline{v_r}\nabla_n v)\,),
      \qquad E(t)=\int_{a(n)<t}P_r(t,n)\,dn ,
\]
where $P_r$ denotes the radial component. In $dr\,dn$ coordinates $\operatorname{div}P=2r^{-3}|\nabla_n v|^2\ge0$. On $r=a(n)$ the inward-to-material boundary element has components $(-1,\nabla_n a)\,dn$. The flux density there is
\[
                         -(1+r^{-2}|\nabla_n a|^2)|v_r|^2\le0 ,
\]
since $v(a(n),n)=0$. Integrating between spheres gives $E(t)$ nondecreasing for almost every pair of radii. One may use radial cutoffs to avoid intersections at critical values. By (L6) and averaging over $2R<t<3R$, $E(t)\le C R^2$ throughout the fixed shell for large $R$. The averaging uses $|v_r|^2\le2|U|^2+2r^2|\partial_r U|^2$.

For $S=R+L$ the angular projections on the free full sphere obey
\[
       v_r(S)=\mathcal T v(S)+f_S,\qquad
       \mathcal T_\ell=\frac{(r h_\ell)'(S)}{S h_\ell(S)},\qquad
       \Re\mathcal T_\ell\le0,\qquad \|f_S\|_{L^2(S^2)}\le C R .
\]
Indeed the scattered part is outgoing, $\Re\mathcal T_\ell\le0$ by monotonicity in (R4) of [roots-rough.md](roots-rough.md), and the Wronskian applied to $rp$ gives
$\|f_S\|_2^2=4\pi\sum_{\ell\ge0}(2\ell+1)/H_\ell(S)$ with $H_\ell(S)=S^2|h_\ell(S)|^2$. The constant lower bound one and the factorial estimate in (R4)–(R5) there give the claimed bound directly.

Test the equation of $v$ on $a(n)<r<S$ by $p_1(r)\bar v$ for $p_1=r-R+L+1$ and add the integrated energy $\int_{R-L}^S p_1(t)E(t)\,dt$ to the resulting real-part identity. The lower boundary data vanish. Thus
\[
     2\int_{a<r<S}p_1|v_r|^2\,dr\,dn
       \le C R^2+p_1(S)\Re\langle v_r(S),v(S)\rangle
                                    -\tfrac12\|v(S)\|_2^2
       \le C' R^2 .
\]
For the last inequality use the outgoing trace formula and complete the square. Integration in the bounded radial intervals from zero data bounds the mass of $v$. The same tested identity before addition bounds the tangential energy. Conversion to physical volume proves (L16).

### 3.2. A dual energy norm for the phase test

For a smooth amplitude $B(n,s)$ in the angular patch and $|s|\le L$, compactly supported there, put
\[
   \mathfrak n_R(B)^2=\int
            (|B|^2+|\partial_s B|^2+R^{-2}|\nabla_n B|^2)\,dn\,ds .
\]
The actual functional
\[
        \mathcal P_R(B)=R^{-2}\int_{\partial A_R}
                   q(X)e^{-id\cdot X} B(\widehat X,|X|-R)\,dS_X
\]
has $|\mathcal P_R(B)|\le C\mathfrak n_R(B)$ by (L16) and the zero-extended equation. Indeed the physical $H^1$ norm of the test is bounded by $C R\mathfrak n_R(B)$, and the total has the $C R$ shell bound. One can multiply any tested function by a fixed radial cutoff equal to one for $|s|\le C_1$. The estimate does not require bounded variation of the projected pressure measures.

The incoming proof of §2.2 still gives
\[
                       \mathcal P_R(b)\longrightarrow
                                        \int 2i(d\cdot n)b\,dn     \tag{L17}
\]
for every fixed smooth angular $b$ in the patch, with the radial cutoff understood. In fact (L10) at $y=n+s n/R$ and the shift in the amplitude give $O(R^{-1})$ error in $\mathfrak n_R$ after the plane factor is removed. Remote errors use (L6). Equations (L13)–(L14) likewise give, writing $z(n,s)=\exp(2i(d\cdot n)s)$,
\[
             R^{-1}\int a e^{iR|\omega-d|} F
                          =-4\pi i\mathcal P_R(b z)+o(1),         \tag{L18}
\]
with $b(n)=a(\omega_n)$ on the sphere. Indeed the coefficient after phase removal in (L14) has the required error estimate in the independent $(n,s)$ variables, before any substitution of the possibly very rough graph. This is where using the full shell energy instead of its restriction to the wall matters.

### 3.3. The size of exceptional directions

For an angular compact subset of the chosen patch, allow exceptional sets $E_R$ for which there are smooth cutoffs $\eta_R$ equal to one on a neighborhood of $E_R$, with $0\le\eta_R\le1$ and
\[
                 \int_{S^2} (|\eta_R|^2+
                           R^{-2}|\nabla_n\eta_R|^2)\,dn\to0 .      \tag{L19}
\]
Equivalently one can use the infimum of this energy as a capacity. The cutoff is only needed near the angular support of the test. Suppose that for every $\epsilon>0$ there is a smooth $h_\epsilon(n)$ on a neighborhood of this support such that
\[
             |z(n,a_R(n))-h_\epsilon(n)|\le \epsilon
                   \quad\text{off exceptional sets as in (L19)}. \tag{L20}
\]
One may take the functions bounded by two. They are independent of $R$ at fixed $\epsilon$. For example (L20) follows from uniform convergence to a continuous phase on the patch. It also allows arbitrarily large derivatives on the true graphs and multiple phase branches.

For $0<\epsilon<1/10$ one has
\[
  \limsup_R\left|\mathcal P_R(b z)
                    -\int 2i(d\cdot n)b(n) h_\epsilon(n)\,dn\right|
                     \le C\|b\|_2\sqrt{\epsilon}.                  \tag{L21}
\]
To prove it, put $D(n,s)=z(n,s)-h_\epsilon(n)$ and compare on the actual wall with the following extension, including the fixed radial cutoff,
\[
             b(n)D(n,s)
                \left[\eta_R(n)+(1-\eta_R(n))
                              \chi\big(|D(n,s)|^2/\epsilon^2\big)\right].
\]
Here $\chi$ equals one on $[0,1]$, vanishes on $[4,\infty)$ and is smooth. By (L20) the extended value on the true graph is exactly $b(z-h_\epsilon)$. The term with $\eta_R$ has norm tending to zero by (L19) for fixed $\epsilon$ and $b$. In the second term the support of the bracketed cutoff in $s$ has length $O(\epsilon)$ for each $n$, since the circle is traversed at speed $2|d\cdot n|$ bounded below and $s$ is in a bounded interval. Its product with $D$ has size $O(\epsilon)$ and first $s$ derivative $O(1)$ uniformly. Angular derivatives of $b,h_\epsilon$ cost fixed constants at fixed $\epsilon$ and are multiplied by $R^{-1}$ in the norm. Those of $\eta_R$ give a vanishing norm by (L19). Taking the upper limit yields a bound $C\|b\|_2\sqrt\epsilon$ for the test norm, with $C$ independent of $\epsilon,h_\epsilon,b$. The dual estimate and (L17) prove (L21).

In particular if two families satisfy (L20) with $h_{j,\epsilon}\to Z_j$ in local mass, (L18) gives (L5) on the patch **without any slope or area bound** on the two actual walls. There is no need for a limiting graph elsewhere. For one fixed tolerance, not tending to zero, the same proof gives
\[
 \liminf_R\frac{\|F_{A_R}-F_{B_R}\|_{L^2(\omega(V))}}R
     \ge 4\pi\|\sqrt\beta(h_{A,\epsilon}-h_{B,\epsilon})\|_2
                                                     -C'\sqrt\epsilon
\]
on a relatively compact open subpatch where (L20) holds uniformly in the stated capacity sense for both. Here the far norm can be taken on the full indicated reflected patch. Use (L21), the two versions of (L18), and optimize over smooth tests supported on the smaller patch. The angular lower bound on $\beta$ makes the constant uniform. Thus two sufficiently distinct small arcs of allowed phase values can already exclude a match, even if each graph has rapidly varying unresolved fine structure within its arc.

### 3.4. Check against a dense mesh

In [roots-rough.md](roots-rough.md) choose the final mesh with $\delta<R^{-2}$, which is allowed by the parameter order. On an illuminated patch away from the seam and the lobes the limiting bulk offset is a nonzero constant for either body. Choose a smaller patch where its phase is separated from one. On every mesh line the actual offset tends uniformly to zero, so any exceptional set that would give (L20) for the bulk phase with a sufficiently small tolerance must include all these lines on the smaller patch. The final polynomial approximation, taken in supremum norm within $1/R$, preserves this discrepancy.

For every full mesh cell contained there, $1-\eta_R$ vanishes on its boundary. The cell Poincaré inequality gives
\[
                \int_{\rm cell}|1-\eta_R|^2
                        \le C\delta^2\int_{\rm cell}|\nabla\eta_R|^2 .
\]
Summing over such cells shows (L19) impossible, since it would give both $\eta_R\to0$ and $\eta_R\to1$ in mass on a still smaller positive-area patch. Likewise the area-weighted criterion (L3) cannot have locally bounded mass there. One way to see this even after polynomial approximation is to apply the same cell bound to the positive part of the absolute offset minus a small fixed threshold. This vanishes on each grid line and is bounded below on most of the patch. The integral of the squared angular slope is at least $c/\delta^2$. Thus (L2) has diverging total mass. This checks the distinction with slope-free star shape in a sequence where actual scattering has been verified.

Neither a zero lower bound in (L4) nor coinciding limiting phase arcs in (L21) establishes equality of the true columns. The leading tests leave the resonant choices, the high-variance choices, and the case of large exceptional sets in (L19) unresolved.
