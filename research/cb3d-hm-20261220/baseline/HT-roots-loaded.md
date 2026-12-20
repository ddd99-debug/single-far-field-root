# Does one prescribed unit plane determine every legal three-dimensional Dirichlet material?

## Two commensurate depths with actual two-phase excitation and an unavoidable tail in the comparison problem

Author construction for the half-turn test of the three-dimensional CB question. **The far discrepancy is strictly positive for each final design.** It tends to zero in absolute norm, and the true field excites both independent real modes of the same exactly tuned order-one chamber eigenspace. The construction does not settle the CB question.

A legal material here is bounded, nonempty, open and path-connected, with compact connected embedded one-sided smooth entire boundary and connected own exterior. Fix $k>0$ and direction $d$ in advance. The only incident wave is $p(X)=e^{ikd\cdot X}$ of coefficient exactly one. The total is Dirichlet on the whole wall, solves the Helmholtz equation in the whole own exterior and has an outgoing correction with FF4 expansion $e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})$. Work at $k=1,d=e_z$ by the change of units at the end. Write
\[
                   T_0(x,y,z)=(-x,-y,z).
\]
No auxiliary incident wave, controllable illumination or artificial source is used on a final material. The infinite flat mouth below is a limiting computation for a sequence of bounded actual bodies. The positive gap from that calculation is retained before any spectral tuning.

## 1. Simultaneous assertions

There are fixed positive constants $a,b,D,c,C,\gamma$ and a sequence of pairs of real analytic strictly star-shaped legal materials $A_j$ and $B_j=T_0 A_j$ with the following properties. The physical cross section used for the comparison guides is the **same fixed** rectangle
\[
     C_{a,b}=(-a/2,a/2)\times(-b/2,b/2),\qquad
     5(\pi/a)^2+(\pi/b)^2=1,\qquad D=a .                         \tag{G1}
\]
Take $a$ sufficiently large once and for all. The compared depths are $L_j=2ja+1$ and $L_j+D$. The outer radius $R_j$ tends to infinity, chosen after $j$. We can insist on $R_j/L_j\to\infty$. The physical widths of the two openings are not being sent to zero.

* Both walls are invariant under $y\mapsto-y$. They meet transversely at right angle just on the circle $x=0,\ |X|=R_j$. Their materials, entire boundaries and own exteriors are connected, and the common exterior $E_j$ is connected. The difference chamber $Q_j=B_j\setminus\overline A_j$ is connected on $x>0$. In particular
\[
              |A_j\triangle B_j|\ \longrightarrow\ 2abD>0.       \tag{G2}
\]
The full radial functions can be chosen as restrictions of real polynomials. No truncation of the physical field is made.
* The Dirichlet Laplacian on $Q_j$ has eigenvalue $1$ with full real multiplicity **exactly two**. Its two modes are even in $y$. The distance to every other eigenvalue is at least $\gamma$ independent of $j$. Denote the real eigenspace by $\mathcal E_j$ and the orthogonal mass projection onto its complexification by $P_j$.
* For the actual incident plane and the actual own exterior of $A_j$, put $w_j=P_j(U_{A_j}|_{Q_j})$. One has
\[
 \begin{split}
     &\|U_{A_j}-w_j\|_{H^1(Q_j)}\longrightarrow0,\qquad
                           \|U_{A_j}\|_{H^1(Q_j)}\le C,\\
     &\min_{\xi^2+\zeta^2=1}
          \|\xi\Re w_j+\zeta\Im w_j\|_{L^2(Q_j)}\ge c .             \tag{G3}
 \end{split}
\]
The same lower bound, after decreasing $c$, holds for the two actual quadratures of $U_{A_j}|_{Q_j}$. The near equality is not supplied by an unexcited eigenspace.
* With $\Sigma_j=\partial B_j\cap G_{A_j}$ and $O_j=A_j\cup B_j$ (using its actual exterior and Lipschitz outer envelope),
\[
 \begin{split}
   &0<\|F_{A_j}-F_{B_j}\|_{L^2(S^2)}\longrightarrow0,\qquad
           0<\|U_{A_j}\|_{L^2(\Sigma_j)}\longrightarrow0,\\
   &\|U_{A_j}-U_{O_j}\|_{H^1(E_j\cap\mathbb B_{R_j+1})}
                                                 \longrightarrow0. \tag{G4}
 \end{split}
\]
Here $\mathbb B_r$ is the Euclidean ball of radius $r$ about zero. No far norm, surface measure or field amplitude is normalized in these limits. By covariance $F_{B_j}(\omega)=F_{A_j}(T_0\omega)$, since rotation preserves the unit incident plane and the direct problem has a unique solution.
* The entire conormal difference in the outer gluing test tends to zero in a specified weak norm. In detail, extend $w_j$ from $Q_j$ and $U_{O_j}$ from $E_j$ into $G_{A_j}$ by zero across the other region and add them, denoting this sum by $V_j$. Then
\[
    \sup_{\substack{\varphi\in H^1_0(G_{A_j}\cap\mathbb B_{R_j+1})\\
                                      \|\varphi\|_{H^1}\le1}}
       \left|\int_{G_{A_j}\cap\mathbb B_{R_j+1}}
              (\nabla V_j\cdot\nabla\bar\varphi-V_j\bar\varphi)\right|
                                                        \longrightarrow0 . \tag{G5}
\]
This norm uses physical volume and all interface points. It does not assert an $L^2$ estimate for the pressures on the increasingly steep walls.

The parameters can be selected so that the errors in (G3)–(G5) have an exponential upper bound in $L_j$ with constants depending on the fixed widths. The proof of strict nonzero error uses the entire evanescent response and a separate positive margin at each finite depth. Aperture curvature, rounding, analytic approximation and the exact spectral tuning are chosen in that order of accuracy. No lower margin uniform in the depth is asserted.

## 2. The fixed aperture calculation

### 2.1. Mouth spaces and the outgoing plane operator

For clarity put $C=C_{a,b}$ until the two widths are fixed. Let $(\psi_{nm})_{n,m\ge1}$ be the real orthonormal rectangle Dirichlet modes, products of the usual sine modes on intervals translated to be centered at zero. We choose the first two factors in the wide coordinate to be positive multiples of $\cos(\pi x/a)$ and $\sin(2\pi x/a)$, and the first in the narrow coordinate a positive multiple of $\cos(\pi y/b)$. Put
\[
   \lambda_{nm}=(n\pi/a)^2+(m\pi/b)^2,\qquad
   X_C=\left\{f=\sum f_{nm}\psi_{nm}:
          \sum (1+\lambda_{nm})^{1/2}|f_{nm}|^2<\infty\right\}.
\]
Use this weighted sum as the squared norm. All dual pairings below are linear in the first entry. This is the trace space at an open end of a cylinder with zero lateral Dirichlet data, using the energy norm. For example extension by $\exp(-s\sqrt{1+\lambda_{nm}})$ on each mode has energy equal to the corresponding summand. Conversely, on a unit depth use the minimum energy at fixed trace and free opposite end, given by the same factor times $\tanh(\sqrt{1+\lambda_{nm}})$. A zero opposite end gives $\coth$ in place of $\tanh$. These facts follow by solving the scalar minimizing ODE or completing squares. In particular zero extension of $f$ to the whole mouth plane is continuously in $H^{1/2}(\mathbb R^2)$, by extending the cylinder function by zero laterally and applying the ordinary half-space trace inequality. Smooth compactly supported functions are dense in $X_C$: finite mode sums are dense by definition and each lies in $H^1_0(C)$, which embeds continuously in $X_C$.

Write $\widehat f(\xi)$ for the unitary two-dimensional Fourier transform of the zero extension. The outgoing derivative in the direction **out of** the guide, on the exterior side of the plane, is the compressed multiplier
\[
  \langle \mathcal T f,g\rangle
       =\int_{\mathbb R^2}\tau(\xi)\widehat f(\xi)
                                     \overline{\widehat g(\xi)}\,d\xi ,
  \quad
  \tau(\xi)=
    \begin{cases}
        i\sqrt{1-|\xi|^2},&|\xi|\le1,\\
        -\sqrt{|\xi|^2-1},&|\xi|>1 .
    \end{cases}                                                    \tag{G6}
\]
This expression follows by giving each frequency the exterior factor $\exp(s\tau(\xi))$ for exterior height $s>0$. We will derive it directly as the large-sphere limit in §5. Its real part is nonpositive and
\[
      0<\Im\langle\mathcal T f,f\rangle\le\|f\|_2^2
                      \quad\text{for every nonzero }f\in X_C .     \tag{G7}
\]
Indeed vanishing would make the Fourier transform of a compactly supported function zero on a disk and hence identically zero.

### 2.2. Two genuinely propagating modes

Use (G1) with $a$ large so exactly $(n,m)=(1,1),(2,1)$ have $\lambda_{nm}<1$, and no $\lambda_{nm}=1$. For example, with $\delta=(\pi/a)^2$ the narrow contribution is $1-5\delta$. The third wide mode at $m=1$ then has $\lambda_{31}=1+4\delta>1$, and $\lambda_{12}=4-19\delta>1$ when $\delta<3/19$. Denote the two modes by indices $1,2$ and put
\[
    \beta_1=2\pi/a,\quad\beta_2=\pi/a,\qquad
    s_{nm}=\sqrt{\lambda_{nm}-1}\quad\text{on all other modes},
     \qquad s_*=\min s_{nm}>0 .
\]
Both selected modes are even in $y$.

For $\ell=L=2ja+1$ or $\ell=L+D$, $j\ge1$, the cylinder solution with mouth value $f$, depth coordinate $s\in[0,\ell]$ measured inward, and zero sides and end is
\[
   \mathcal U_\ell(f)
        =\sum_{k=1}^2 f_k\psi_k
               \frac{\sin(\beta_k(\ell-s))}{\sin(\beta_k\ell)}
          +\sum_{\lambda_{nm}>1} f_{nm}\psi_{nm}
               \frac{\sinh(s_{nm}(\ell-s))}{\sinh(s_{nm}\ell)} .  \tag{G8}
\]
The denominators for the first two are $\pm\sin\beta_k\ne0$. Its mouth derivative in the outward direction is $-\partial_s$ and equals $\mathcal D_\ell f$ with diagonal
\[
      \beta_k\cot\beta_k,\qquad s_{nm}\coth(s_{nm}\ell).
\]
We take $a$ large enough that both low entries are positive. Replace the high entries by $s_{nm}$ to define $\mathcal D_\infty$. For each fixed $a$ all these forms are coercive on $X_C$ with a common lower bound depending on $a$. For instance $s_{nm}/\sqrt{1+\lambda_{nm}}$ has a positive infimum on the high modes. Also
\[
        \|\mathcal D_\ell-\mathcal D_\infty\|_{X_C\to X_C'}
                                  \le C_a e^{-2s_*\ell}.         \tag{G9}
\]

Set $\theta_a=\sqrt{1-a^{-2}}$ and take the limiting incident derivative
\[
                         q_*=-2i\theta_a e^{ix/a}.                \tag{G10}
\]
This tilt comes from the **location** of a pair of openings on a sphere illuminated by $e^{iz}$, not from turning the incidence during any experiment. For the two finite depths and the common limiting operator set
\[
            f_\ell=(\mathcal D_\ell-\mathcal T)^{-1}q_* ,
             \qquad
            f_\infty=(\mathcal D_\infty-\mathcal T)^{-1}q_* .     \tag{G11}
\]
These exist by coercivity, with the sign fixed by equality of outgoing-side and guide-side derivatives $q_*+\mathcal T f=\mathcal D_\ell f$. In particular
\[
                \|f_\ell-f_\infty\|_{X_C}\le C_a e^{-2s_*\ell}.   \tag{G12}
\]
None of these formulae truncate the evanescent modes.

## 3. Choosing a fixed width that excites both real phases

We show that $a$ can be chosen large once and for all so that
\[
                   \Im\!\left(
                     (f_\infty)_1\overline{(f_\infty)_2}
                                             \right)\ne0.         \tag{G13}
\]
Positivity of the input flux or an unsigned mode count would not give this.

### 3.1. Uniform bound while the width is selected

For this auxiliary selection only, let $a\to\infty$ with the relation (G1), so $b\to\pi$. On the fixed square $I^2$, $I=(-1/2,1/2)$, write $f^\#(u,v)=f_\infty(a u,b v)$. Divide the sesquilinear forms by $ab$. The normalized modes in the square are $e_n(u)e_m(v)$ where the $e_j$ are the real normalized interval modes. In particular the original coefficients equal $\sqrt{ab}$ times the square coefficients. The Fourier multiplier in (G6) becomes $\tau(\xi/a,\eta/b)$ with the square functions extended by zero.

Multiplying the form $\mathcal D_\infty-\mathcal T$ by $e^{i\pi/4}$ and taking real parts gives $1/\sqrt2$ times the sum of the positive diagonal form and
\[
                 \int \sqrt{|1-(\xi/a)^2-(\eta/b)^2|}
                                             \ |\widehat{f^\#}|^2 .
\]
This last form has a uniform positive mass lower bound. For fixed $\xi$, the set of $\eta$ where $|1-(\xi/a)^2-(\eta/b)^2|<\epsilon$ has length at most $C\sqrt\epsilon$ because $b$ stays bounded. By partial Fourier transformation in $u$ and the support $v\in I$, the supremum of the squared Fourier transform in $\eta$ is at most a fixed constant times the squared mass in that variable. The mass in this strip is at most $C\sqrt\epsilon\|f^\#\|_2^2$. Choose a small fixed $\epsilon$ leaving at least half the mass outside. This proves the bound from the rotating form. Since $q_*^\#=-2i\theta_a e^{iu}$ has uniformly bounded mass, the solutions $f^\#$ are bounded in mass and in the positive diagonal form.

### 3.2. The limit on each of the first two wide factors

Extract a weak $L^2(I^2)$ limit. For $k=1,2$ denote its projection on $e_k(u)$ by $w_k(v)$. Each $w_k$ lies in the one-dimensional trace space $\sum m |(w_k)_m|^2<\infty$ by the diagonal form bound and the lower bound for its entries with $m\ge2$. Test the equation with the fixed product $e_k(u)e_m(v)$. Its zero extension belongs to $H^1(\mathbb R^2)$. Hence the adjoint Fourier multiplier applied to this test converges strongly in $L^2$ to the one with symbol $\overline{\tau(0,\eta/\pi)}$ by dominated convergence. This limiting operator acts only in $v$. In the diagonal form the entries at $m=1$ converge to one, and those at $m\ge2$ converge to $\sqrt{m^2-1}$. It follows that
\[
       w_k=-2i\,c_k\,v_*,\quad
       c_k=\int_I e^{iu}e_k(u)\,du,\qquad
       (\mathcal D_*-\mathcal T_*)v_*=1 .                         \tag{G14}
\]
Here $\mathcal D_*$ has the just stated diagonal and $\mathcal T_*$ is the compressed one-dimensional multiplier $\tau(0,\eta/\pi)$. Existence and uniqueness follow from the positive real lower bound of $\mathcal D_*$ and the sign of $\mathcal T_*$. Testing on the finite mode span suffices by density. These two projections of the weak limit are unique, so the corresponding coefficients converge without choosing subsequences.

We have $c_1>0$ real and $c_2$ nonzero purely imaginary, since $e_1=\sqrt2\cos(\pi u)$ and $e_2=\sqrt2\sin(2\pi u)$. Finally $(v_*)_1\ne0$. Indeed $v_*$ is even by reflection uniqueness. If its first coefficient vanished, its remaining modes would have indices at least three. Taking the real part against $v_*$ in (G14) would give
\[
              \|v_*\|_2\le\sqrt{1-8/\pi^2}/\sqrt8
\]
because $\langle 1,e_1\rangle=2\sqrt2/\pi$. But testing with $e_1$ gives
\[
     2\sqrt2/\pi=|\langle\mathcal T_*v_*,e_1\rangle|
                            \le\sqrt2\|v_*\|_2 ,
\]
a contradiction. The last bound follows from $\|\mathcal T_*^*e_1\|_2\le\sqrt2$ by Plancherel and $\|e_1'\|_2=\pi$ for the zero extension. Thus the two limiting coefficients in (G14) have a nonzero real determinant. This proves (G13) for every sufficiently large $a$. **Fix one such $a$, and hence $b,D$ and the two propagation speeds, for the entire construction.**

## 4. The comparison chamber, the near return and the strict unpaid tail

### 4.1. The nonzero limiting state

On $C\times(0,D)$ define the real-eigenspace-valued complex function
\[
           W(x,y,t)=-\sum_{k=1}^2
                     \frac{(f_\infty)_k}{\sin\beta_k}
                                      \psi_k(x,y)\sin(\beta_k t). \tag{G15}
\]
The rectangular chamber has exactly these two real Dirichlet modes at level one. For each transverse eigenvalue below one the positive integer depth index must satisfy $n\pi/D=\sqrt{1-\lambda}$, giving $2$ and $1$ respectively. No other transverse eigenvalue qualifies. Its remaining spectrum has a fixed positive gap from one by discreteness. By (G13), $\Re W,\Im W$ span the full eigenspace. Their real mass Gram matrix is positive definite.

Let $u_L=\mathcal U_L(f_L)$, $u_+=\mathcal U_{L+D}(f_{L+D})$. For a constant depending only on the now fixed widths,
\[
 \begin{split}
   \|u_+(x,y,L+t)-W(x,y,t)\|_{H^1(C\times(0,D))}
                                     &\le C e^{-s_* L},\\
   \|u_+-u_L\|_{H^1(C\times(0,L))}
                                     &\le C e^{-s_* L},\\
   \|u_+(\cdot,L)\|_{L^2(C)}          &\le C e^{-s_* L}.          \tag{G16}
 \end{split}
\]
For the two low modes the sine multipliers in (G8) agree exactly at common depths because $\beta_k D$ are integer multiples of $\pi$. In the last segment of the deep guide the factor is precisely $-\sin(\beta_k t)/\sin\beta_k$, since $\beta_k L$ equals $\beta_k$ modulo $2\pi$. This gives the first two coefficients in (G15). The low-mode errors cost at most $C(1+\sqrt L)e^{-2s_*L}$ by (G12). On high modes the multiplier is
\[
         \frac{e^{-s_{nm}s}-e^{-s_{nm}(2\ell-s)}}
                                      {1-e^{-2s_{nm}\ell}} .
\]
The second exponential over $0<s<L$ has squared energy, including transverse and longitudinal derivatives, at most $C\sqrt{1+\lambda_{nm}}e^{-2s_{nm}L}$ for either depth. The difference of denominators costs $O(e^{-2s_{nm}L})$. In the added segment the first exponential is also small with the same squared-energy bound. Summing with the bounded $X_C$ norms and (G12) proves (G16), including the trace estimate at $s=L$. This is the source of nonvanishing chamber energy even while the trace on its mouth tends to zero.

### 4.2. Strictly positive error at every fixed comparison depth

Put
\[
      \delta f=f_{L+D}-f_L,\qquad
           \Gamma_L=\Im\langle\mathcal T\delta f,\delta f\rangle .
\]
Then
\[
                         0<\Gamma_L\le C e^{-4s_*L}.              \tag{G17}
\]
Only strictness needs proof by (G7) and (G12). If $\delta f=0$, subtract (G11). The two low diagonal entries agree while each high entry differs strictly because $\coth$ is strictly decreasing. Thus the common $f$ is a sum of the two low modes.

In the half-space exterior to the plane, with outgoing height coordinate $s_{\rm out}>0$, take the limiting incident-plus-reflected plane
\[
       e^{ix/a}(e^{-i\theta_a s_{\rm out}}-e^{i\theta_a s_{\rm out}})
\]
and add the solution with Fourier data $\widehat f(\xi)e^{s_{\rm out}\tau(\xi)}$ from (G6). Its trace is the zero extension of $f$ and its derivative in the positive $s_{\rm out}$ direction over the opening is $q_*+\mathcal T f=\mathcal D_L f$. The cylinder solution continued from depth $s$ to $s=-s_{\rm out}$ as a finite sum of products of sines and cosines is an entire Helmholtz solution with the identical Cauchy data on the interior of the aperture. These two solutions agree throughout the upper half-space by Cauchy uniqueness. For instance the difference extends weakly by zero across a smaller open disk of the aperture with no interface source, and ordinary interior unique continuation applies. The half-space trace outside the aperture is zero. Hence the entire finite product trace vanishes on an open part of the plane and is identically zero. This forces $f=0$, inconsistent with $q_*\ne0$. The comparison calculation proves (G17) and identifies the high modes as a real obstruction. It is not an assumption about an incident field on a finite obstacle.

## 5. Realization by two fixed physical openings in a large sphere

All radius limits in this section are for fixed $L$. We derive the exterior multipliers and the input of the actual plane separately, without invoking a physical optics approximation at the aperture rims.

### 5.1. The spherical outgoing derivative

Use spherical $j_\ell,y_\ell,h_\ell=j_\ell+i y_\ell$. We need
\[
 H_\ell(r)=r^2|h_\ell(r)|^2
   =\sum_{k=0}^\ell\frac{\binom{2k}k}{4^k}
          \prod_{i=1}^k\frac{\ell(\ell+1)-i(i-1)}{r^2}.           \tag{G18}
\]
Indeed $w=r h_\ell$ solves $w''+Q w=0$ for $Q=1-\ell(\ell+1)/r^2$. Its squared modulus solves $H'''+4QH'+2Q'H=0$. The formula
\[
          w=(-i)^{\ell+1}e^{ir}
               \sum_{k=0}^{\ell}\frac{(\ell+k)!}{k!(\ell-k)!}
                                                            (i/(2r))^k
\]
is checked by substitution. Thus $H$ is an even polynomial in $1/r$ with constant coefficient one. The third-order equation fixes successive coefficients as in (G18). For the outgoing derivative $\mathcal T_R$ on the sphere of radius $R$, the angular degree multiplier is therefore
\[
          t_{\ell,R}=\frac{h_\ell'(R)}{h_\ell(R)}
               =-\frac{1+\mathbb E k}{R}+\frac{i}{H_\ell(R)},      \tag{G19}
\]
where the probabilities on $k$ are proportional to the positive summands of (G18). The phase term follows from the Wronskian. In particular $\Re t_{\ell,R}\le0$, $0<\Im t_{\ell,R}\le1$ and $|t_{\ell,R}|\le 1+(1+\ell)/R$.

Whenever $\ell/R\to s<\infty$,
\[
          t_{\ell,R}\longrightarrow
             \begin{cases} i\sqrt{1-s^2},&s\le1,\\
                            -\sqrt{s^2-1},&s>1 .
             \end{cases}                                          \tag{G20}
\]
For $s<1$ geometric domination yields $H_\ell(R)\to(1-s^2)^{-1/2}$ by the binomial series, and $\mathbb E k/R\to0$. For $s\ge1$ the sum diverges by considering arbitrarily many initial terms. At $s=1$, beyond $k>\epsilon R/2$ the ratios of consecutive terms are bounded by $1-c_\epsilon$, so the probability of $k>\epsilon R$ tends to zero. At $s>1$ put $s_0=\sqrt{s^2-1}$. The ratio at index $k$ is
\[
            (1-1/(2k))\,(\ell(\ell+1)-k(k-1))/R^2 .
\]
For any sufficiently small fixed $\epsilon>0$ it exceeds $1+c_\epsilon$ between a sufficiently large fixed index and $(s_0-\epsilon/2)R$ and is below $1-c_\epsilon$ past $(s_0+\epsilon/2)R$. The terms with $|k/R-s_0|>\epsilon$ have exponentially small total relative to the sum. This proves (G20) also uniformly on compact scaled frequency intervals by sequential compactness.

### 5.2. The true incident derivative

Write $U_R^0$ for the sphere total under $e^{iz}$ and $q_R^0(n)=\partial_r U_R^0(Rn)$. The input is controlled by
\[
     \|q_R^0-2i(d\cdot n)\mathbf1_{d\cdot n<0}\,e^{iR d\cdot n}
                                   \|_{L^2(S^2)}\longrightarrow0 . \tag{G21}
\]
The exact plane Legendre expansion with the sphere condition gives
\[
       q_R^0(n)=-\frac i{R^2}\sum_{\ell\ge0}
              \frac{(2\ell+1)i^\ell}{h_\ell(R)}P_\ell(d\cdot n)
\]
by $j_\ell y_\ell'-j_\ell' y_\ell=1/R^2$. Its squared norm is
\[
   \frac{4\pi}{R^2}\sum_{\ell\ge0}\frac{2\ell+1}{H_\ell(R)}
           \longrightarrow4\pi\int_0^1 2s\sqrt{1-s^2}\,ds
                                                        =8\pi/3 .
\]
On compact $\ell/R$ intervals use (G18)–(G20) and bounded convergence of the step functions. The tail above $4R$ is exponentially small by the last term of (G18), since $H_\ell(R)^{1/2}\ge(2\ell-1)!!/R^\ell\ge(\ell/(eR))^\ell$.

For the weak limit, the zero extension of the total has distributional Helmholtz source $q_R^0\,dS$ on the sphere. Thus inside the sphere
$p(X)=\int_{|Y|=R}G(X-Y)q_R^0(\widehat Y)\,dS_Y$
for $G(X)=e^{i|X|}/(4\pi|X|)$. Test by $R^{-3}b_1(X/R)e^{-id\cdot X}$ for smooth $b_1$ compactly supported in the unit ball. This gives
\[
    \int b_1=\int_{S^2}q_R^0(n)e^{-iR d\cdot n}
       \left[\tfrac i2\int_0^\infty b_1(n+t d)\,dt
                                               +O(R^{-1})\right]dn .
\]
For the bracket insert $X=Rn+Rt\vartheta$ in the kernel. It becomes
$R/(4\pi)\int t\,dt\int_{S^2} b_1(n+t\vartheta)e^{iRt(1-d\cdot\vartheta)}d\vartheta$
with $t$ in a compact positive interval. The latitude average is smooth up to the poles by Taylor expansion and angular averaging. Integrating twice by parts in $d\cdot\vartheta$ gives the displayed first endpoint and remainder. The opposite endpoint has phase $2Rt$ and integrates rapidly to zero in $t$. The forward integral vanishes on $d\cdot n>0$ and can be any smooth test compactly supported in $d\cdot n<0$ by projection onto $d^\perp$ and a unit-mass smooth longitudinal bump inside each relevant chord. The Jacobian of projection is $-d\cdot n$. Thus the weak limit of the demodulated pressure on the illuminated side is $2i(d\cdot n)$. Its squared norm already equals $8\pi/3$. Weak compactness and equality of norms prove (G21) on the entire sphere.

Choose a positive-$x$ center $n_R$ in the $xz$ plane with
\[
          n_R\to (1/a,0,-\theta_a),\qquad
          e_{1,R}=(-(n_R)_z,0,(n_R)_x),\quad e_2=e_y.
\]
For $v=(x,y)$ in the rectangle use directions
\[
      N_R(v)=\sqrt{1-|v|^2/R^2}\,n_R+(x e_{1,R}+y e_2)/R .         \tag{G22}
\]
Use $T_0N_R(v)$ in the opposite chart. The choice of centers can be made so that with $\zeta_R=e^{iR d\cdot n_R}$,
\[
                  \zeta_R^{-1} q_R^0(N_R(v))\to q_*(v)
                                                  \quad\text{in }L^2(C). \tag{G23}
\]
Indeed let the squared error in (G21) be $\epsilon_R\to0$. Average the physical integral of this error over caps of angular radius $C_a/R$ centered on the band $|d\cdot n+\theta_a|<\eta_R$ with $\eta_R\downarrow0$ sufficiently slowly that $\epsilon_R/\eta_R\to0$. Each direction is counted on a set of centers of area $O_a(R^{-2})$, so some cap has physical squared error tending to zero. Rotation about $d$ puts its center in the desired meridian. Take $C_a$ large enough for the rectangle. The phase increment in (G22) is $x(d\cdot e_{1,R})+O_a(1/R)\to x/a$, and $d\cdot N_R(v)\to-\theta_a$. The area Jacobian is $(1-|v|^2/R^2)^{-1/2}\to1$. This proves (G23), including the same factor on the rotated chart. This unit scalar compares phases in limits only. The actual incident coefficient is never changed.

### 5.3. Two compressed exterior derivatives

Denote insertion on the two charts of (G22), extended by zero elsewhere on the sphere of radius $R$, by $J_R^+,J_R^-$. For a comparison with planar operators allow functions on the whole tangent plane, restricting each insertion to $|v|<c_aR$ with $c_a>0$ small enough that the two charts are disjoint. The insertion operators have bounded mass norm by the area Jacobian, and on compact sets the metric converges smoothly to the flat metric. Write $J_R(f^+,f^-)=J_R^+f^++J_R^-f^-$ on $X_C^2$ using zero extensions in the plane. We claim
\[
                   J_R^*\mathcal T_R J_R\longrightarrow
                                     \mathcal T\oplus\mathcal T   \tag{G24}
\]
strongly from $X_C^2$ to its dual, meaning convergence in dual norm on each fixed input. The adjoint denotes pairing with respect to **physical** sphere area, retaining the chart Jacobian.

First these maps are uniformly bounded. By (G19) the exterior form is bounded by the product of the spectral $H^{1/2}$ norms on the sphere with squared weights $\sqrt{1+\ell(\ell+1)/R^2}$, up to a fixed factor. The norms of the inserted data are bounded by $C\|f\|_{X_C}$ by the exponential extension of §2.1, truncated smoothly at a fixed depth and pulled to a unit spherical collar. The metrics are uniformly comparable and the lateral zero extension is admissible. The trace inequality in this collar follows by comparison with the product metric and separation in sphere modes using the unit-depth estimate in §2.1.

Next for smooth compactly supported planar $f$,
\[
        \|\mathcal T_R J_R^\pm f
                   - J_R^\pm \mathcal T_{\rm plane}f\|_{L^2(S_R)}
                                                         \to0 ,    \tag{G25}
\]
where $\mathcal T_{\rm plane}$ is the uncompressed multiplier in (G6). Put $P_R=-\Delta_{S_R}$ and $P=-\Delta_{\mathbb R^2}$. For smooth compactly supported $v$, $\|P_R J_R^\pm v-J_R^\pm P v\|_2\to0$ by metric convergence. It follows for each fixed $f\in L^2$ that
\[
  \|(1+P_R)^{-1}J_R^\pm f-J_R^\pm(1+P)^{-1}f\|_2\to0 .
\]
Indeed approximate $(1+P)^{-1}f$ in $H^2$ by such $v$ and use the resolvent norm bound one. Iteration gives the comparison for polynomials in the resolvent. Uniform polynomial approximation on the compact interval of values $(1+s)^{-1}$ gives it for any continuous function of the nonnegative spectral parameter with finite limit at infinity. Cut the multipliers in (G25) smoothly at a large fixed spectral parameter. On compact spectral intervals (G20) gives uniform comparison with $\tau(\sqrt{\ell(\ell+1)}/R,0)$. The high tails on each fixed smooth input are uniformly small by the growth estimate in (G19) and the bounded mass norms of $P_R J_R^\pm f$. The same tail estimate holds in the plane. This proves (G25).

For a compactly supported test in $C$ the opposite insertion has disjoint chart support, and the same-mouth area Jacobian tends to one uniformly there. Hence (G25) gives (G24) on a dense set, and the uniform forms extend it to every fixed input. In particular the two exterior mouths decouple in this limit without treating the finite-radius exterior map as diagonal.

### 5.4. Carving the two pockets

From the radius-$R$ ball carve two inward pockets with the coordinates
\[
            X=(R-s) N_R(v),\qquad v\in C,\quad 0<s<\ell,          \tag{G26}
\]
and their half-turn versions. Give the first body depth $L+D$ at the positive-$x$ chart and $L$ at the other, and interchange them for the second body. The union envelope has depth $L$ at both. These stepped comparison bodies have Lipschitz walls with rectangular corners, vertical sides and common portions. The pockets join the sphere exterior through the open mouths. These are intermediate domains, not the final smooth walls.

In each pocket the metric in $(s,v)$ is
\[
    ds^2+(1-s/R)^2
      \left(I+\frac{vv^{\mathsf t}}{R^2-|v|^2}\right)_{ij}dv_i\,dv_j .
\]
For fixed depths it converges smoothly to the product metric. Let $\mathcal D_{R,\ell}$ denote the pocket outgoing-direction derivative form on the mouth with the physical Jacobian, with zero data on its sides and bottom. Then
\[
         \|\mathcal D_{R,\ell}-\mathcal D_\ell\|_{X_C\to X_C'}\to0 . \tag{G27}
\]
Indeed at the flat product the zero-trace Dirichlet problem at level one is invertible, since no denominator in (G8) vanishes, or directly by its complete product spectrum. The pulled-back energy-minus-mass forms converge in norm on this fixed space. Extend the mouth trace by the bounded extension of §2.1 with zero bottom and sides, and solve for the zero-trace correction by perturbation of the invertible operator. This gives convergence in operator norm into the product $H^1$ space. Pairing the forms on these solutions and arbitrary test extensions gives (G27). No pointwise regularity at the corners is needed.

Write $f_R^+,f_R^-$ for the actual mouth traces of a stepped body. In the sphere exterior its total equals $U_R^0$ plus the outgoing field with full-sphere data $J_R(f_R^+,f_R^-)$. Equating derivatives on the two sides in the same outward direction gives exactly
\[
   [\,\mathcal D_{R,\ell_+}\oplus\mathcal D_{R,\ell_-}
                   -J_R^*\mathcal T_R J_R\,](f_R^+,f_R^-)
                                                 =J_R^* q_R^0.     \tag{G28}
\]
Conversely a solution of the form equation glues the fields weakly. The traces agree and the derivative forms on all $X_C^2$ cancel the interface distribution. The sides have the required zero trace. The exterior problem is the actual one by uniqueness. The form operator is coercive for large $R$ at fixed depths by (G27), the positive product form and the sign of (G19). Combining (G23)–(G24), (G27) and the uniform inverse at these fixed depths proves
\[
          \zeta_R^{-1}(f_R^+,f_R^-)
                           \longrightarrow(f_{\ell_+},f_{\ell_-})
                                                \quad\text{in }X_C^2. \tag{G29}
\]
In fact insertion of the fixed limiting vector into (G28) after removing the unit phase gives a dual residual tending to zero. The pulled true pocket fields therefore converge strongly in $H^1$ to (G8) at the fixed depths.

### 5.5. The true far difference is small but strictly seen

In this subsection denote the stepped bodies by $A^{\rm st},B^{\rm st}$ and their union by $O^{\rm st}$. For an outgoing wave $v$ with trace $g$ on the radius-$R$ sphere,
\[
             \|F_v\|_2^2/(16\pi^2)=\Im\langle\mathcal T_R g,g\rangle
\]
by the conserved imaginary flux. Apply this to the difference of the two real physical experiments on the stepped bodies with the same incident wave. Their sphere trace difference after phase removal tends on the two mouths to $(\delta f,-\delta f)$ by (G29). Thus by (G24) and boundedness,
\[
          \|F_{A^{\rm st}}-F_{B^{\rm st}}\|_2^2/(16\pi^2)
                         \longrightarrow 2\Gamma_L>0              \tag{G30}
\]
as $R\to\infty$ at each fixed $L$. This is the positive finite-depth margin. The limiting number can be extremely small but is strictly positive by §4.2.

We also need a uniform shell bound for a difference of fields in the sphere exterior with data $J_R f$. For $R\le r\le R+1$, monotonicity of (G18) on each mode gives
$\|v\|_{L^2(S_r)}\le\|J_R f\|_{L^2(S_R)}$. Green's identity on the shell and $\Re\mathcal T_{R+1}\le0$ then give
\[
          \|v\|_{H^1(R<r<R+1)}\le C_a\|f\|_{X_C^2}                \tag{G31}
\]
by the uniform form bound in §5.3. This estimate has no constant growing with $L$.

In the common fluid of the stepped bodies inside $r<R$, only the two shallow segments occur. By (G16) and (G29) their physical fields for $A^{\rm st}$ and $O^{\rm st}$ differ in $H^1$ by at most $C_a e^{-s_*L}+o_R(1)$, where $o_R(1)$ is at the fixed $L$. In the outer shell the same comparison follows from (G12), (G29) and (G31). The difference chamber is precisely the last segment in the positive-$x$ chart. In its product coordinates the actual $U_{A^{\rm st}}/\zeta_R$ differs in $H^1$ from (G15) by at most $C_a e^{-s_*L}+o_R(1)$. The whole mouth of this last segment has the corresponding trace bound. These are physical comparisons before rounding and retuning.

## 6. Exact control of the two-dimensional chamber level

### 6.1. The three end variations

We must retain the double eigenvalue on the final smooth shapes. The comparison gap from (G30) permits small perturbations at each fixed depth but does not pay for arbitrary changes. Work first in the fixed flat last segment with coordinates $(v,t)\in C\times(0,D)$. Choose three smooth profiles
\[
                 V_1=\chi\psi_1^2,\qquad
                 V_2=\chi\psi_1\psi_2,\qquad
                 V_3=\chi\psi_2^2 ,
\]
where $\chi$ is nonnegative, smooth, compactly supported inside $C$, positive on an open rectangle and even in $y$. Set
\[
          d_\lambda(v)=D+\lambda_1 V_1(v)+
                             \lambda_2 V_2(v)+\lambda_3 V_3(v),
        \qquad \lambda\in\mathbb R^3 .                            \tag{G32}
\]
Here the three components of $\lambda$ are shape parameters, unrelated to the transverse eigenvalues $\lambda_{nm}$. Use this change of bottom depth only on the deeper side, with the required reflected change for the second material. Keep $d_\lambda>D/2$.

Take a fixed bounded interval around $1$ with endpoints in spectral gaps, containing exactly the two product eigenvalues at $1$ and no others. Project the two original orthonormal modes $\sqrt{2/D}\,\psi_k(v)\sin(\beta_k t)$, extended by zero to a common box, onto this whole cluster on $0<t<d_\lambda(v)$. Orthonormalize the projections by the inverse positive square root of their mass Gram matrix. Compress the energy form in the resulting real frame and subtract the identity. Let $M(\lambda)$ be its two diagonal and one off-diagonal entries. The frame spans the entire cluster and stays even in $y$ for small parameters by continuity and symmetry.

The compression is continuously differentiable near zero. Indeed use a smooth vertical diffeomorphism supported near the changed end, fixed near all edges. Both forms on the fixed energy space vary differentiably. The compact mass resolvent and isolated spectral projection then vary differentiably by the inverse identity on a fixed contour. For the ambient frame the pulled test vectors are differentiable in mass since the original zero extensions are in $H^1$, by smooth approximation and the chain rule. At the scalar cluster the contributions of the frame derivatives cancel against normalization. The entries of the differential are therefore the differential of stiffness minus mass on the initial modes. For a supported velocity $Z$ and modes $u,v$ this is
\[
 \int \big[(\operatorname{div}Z)(\nabla u\cdot\nabla v-uv)
            -\nabla u\cdot(DZ+DZ^{\mathsf t})\nabla v\big]
             =-\int_{\rm end} (Z\cdot\nu)\partial_\nu u\,\partial_\nu v .
\]
The equality follows by integrating the divergence of
$Z(\nabla u\cdot\nabla v-uv)-(Z\cdot\nabla u)\nabla v-(Z\cdot\nabla v)\nabla u$.
There is no boundary calculation at corners because the deformation is supported away from them. At the end the two derivatives are nonzero constants times $\psi_1,\psi_2$. The three products in (G32) before multiplying by $\chi$ are independent on the active rectangle since $\psi_2/\psi_1=2\sin(\pi x/a)$ in its interior. The resulting weighted Gram matrix is positive definite, up to nonzero row factors in the compression. Hence $DM(0)$ is invertible.

In particular on any sufficiently small parameter ball about zero the boundary stays away from the zero three-vector and the degree there is nonzero. The ball can be shrunk separately at each $L$. No uniform inverse for varying guide lengths is needed.

### 6.2. Transfer of this degree and the physical bounds to the stepped family

In (G26) use $0<s<L+d_\lambda(v)$ in the deep pocket. The last segment is now $L<s<L+d_\lambda(v)$ with smoothly varying metric. Pullback onto the same parameter domain shows uniform convergence of its compression to $M(\lambda)$ as $R\to\infty$ on a sufficiently small closed parameter ball. For precision, the test vectors used in local coordinates are the initial product modes of §6.1 with the physical Jacobian included in all pairings. The Gram orthonormalization changes continuously and the full cluster stays isolated. In the actual ambient geometry use those same local vectors transported by (G26) and extended by zero outside their original last segment. The change of metric tends uniformly to the identity on the fixed box and does not affect the limit.

We need also the physical conclusions **before** solving the three equations. At fixed $L$ all the convergence statements of §5 for $\lambda=0$ continue to hold in the joint limit $R\to\infty$, $\lambda\to0$. Indeed transport the deep pocket from its unmodified end by a smooth change supported, for example, in the last $D/2$ of depth and away from the rectangular sides. The perturbation of the invertible pocket form in (G27) is small in norm in this joint limit, and the lift of mouth data can be left unchanged near the mouth. Thus (G28)–(G29) still hold with the same limiting fields. The transported last segment has the stated convergence in energy, and the trace at $s=L$ is unchanged by the transport. The union remains the two shallow pockets. In particular the limit in (G30) is unchanged. This perturbation argument uses the **whole deep guide** inverse at the fixed $L$, not the singular eigenvalue inverse of its last segment.

For the cluster projection on the last segment, the distance in energy of the actual solution from that projection is bounded by $C_a e^{-s_*L}+o(1)$ in this joint limit. On the flat segment this follows from (G16), since the mass projection fixes $W$ and maps $L^2$ boundedly to $H^1$ with norm $\sqrt2$. Convergence of finite cluster frames and the actual solution in the pulled coordinates gives the assertion. The matrix of the two real quadratures of the projected solution in mass has smallest eigenvalue bounded below for large $L$ in the same joint limit by (G13)–(G16). Removing or restoring the phase $\zeta_R$ just rotates the two real columns by an orthogonal matrix, leaving the eigenvalues of their Gram matrix unchanged.

Choose a radius of the parameter ball so small and then $R$ so large that these comparisons hold uniformly on that ball to prescribed absolute accuracy. This is possible from the joint limits, since failure for arbitrarily small radii and arbitrarily large $R$ would give a contradicting sequence. With the ball now fixed increase $R$ to keep also the compression within a small fraction of its positive boundary margin. The stepped chamber volume tends to $abD$ in the joint limit as well. The same selection can keep the levels outside the cluster separated by a fixed fraction of the initial gap. These conditions are all on the same family. We do not yet choose an exact parameter.

## 7. From stepped comparison bodies to smooth legal stars

### 7.1. A single seam and two rounded openings

Hold $L,R$ and the parameter ball fixed. Let $\epsilon>0$ tend to zero. Choose an odd smooth increasing-in-the-transition function $\sigma$ which is positive on $t>0$, equals $t$ near zero and equals $1$ on $t\ge2$ and $-1$ on $t\le-2$. Define the signed offset
\[
                         h_\epsilon(n)=\epsilon\,\sigma(R n_x/\epsilon).
\]
On the positive and negative opening charts it is identically $+\epsilon$ and $-\epsilon$, respectively, for small $\epsilon$. In the rectangle let $\chi_\epsilon(x,y)$ be a product of two smooth interval cutoffs, one in each variable. Each cutoff is between zero and one, even, identically one at distance at least $\epsilon$ from the ends, positive on the interval and zero off it, with monotone transitions at its two ends and flat at the endpoints. In particular $\chi_\epsilon=1$ near the supports in (G32) for sufficiently small $\epsilon$.

Define the first radial function by
\[
 a_{\epsilon,\lambda}(n)=R-h_\epsilon(n)-
       \begin{cases}
          \chi_\epsilon(v)(L+d_\lambda(v)),&n=N_R(v),\ v\in C,\\
          \chi_\epsilon(v)L,                &n=T_0N_R(v),\ v\in C,\\
          0,                               &\text{otherwise}.
       \end{cases}                                                   \tag{G33}
\]
The second is $b_{\epsilon,\lambda}(n)=a_{\epsilon,\lambda}(T_0 n)$. They are smooth and positive at these fixed large radii and are even in $y$. The second exceeds the first on $n_x>0$ by $2h_\epsilon+\chi_\epsilon d_\lambda$ in the opening and by $2h_\epsilon$ elsewhere. The signs reverse at $n_x<0$. In a neighborhood of the equator $n_x=0$ the midpoint is precisely $R$ and the derivative of the signed half-width in $n_x$ is precisely $R$. The two normals are orthogonal by the radial graph formula. This includes the two poles on the prescribed axis. The positively signed sheet forms one connected interval chamber on all $n_x>0$. All materials and own exteriors, as well as the exterior of their union, are connected by star shape. The entire boundaries are one-sided embedded spheres.

There is no cell array or extra small opening in (G33). The two large ends and the two mouths retain their same fixed dimensions in the limit of smoothing. The offset away from the two openings supplies a strictly transverse labeling in place of a common wall. It can be taken arbitrarily small at each fixed $R$. In particular the chamber away from the two opening charts has radial width at most $2\epsilon$. These features matter for distinguishing the geometry from a fixed smooth compact family.

### 7.2. Convergence of the true fields and the chamber spectrum

At fixed $R,L$ let $\epsilon\downarrow0$ and $\lambda$ vary toward any parameter in the ball. The interiors and exteriors of the smooth bodies converge on compact subsets of the corresponding open stepped regions. Away from the rectangular rims and walls their indicators converge almost everywhere. The same statements hold for their union, whose boundary is a Lipschitz radial graph at each $\epsilon$. The limiting stepped bodies have Lipschitz boundaries. Locally at a rectangular rim or end the model is a rectangular orthant or the complementary polyhedral step, representable after rotation by a Lipschitz graph. For example at a mouth corner the open fluid is the union of the exterior half-space and the vertical rectangular sector. Moving along a vector pointing strictly out through the opening plane and strictly into both rectangle sides gives the monotone graph direction. Smooth coordinate changes preserve this property.

The true zero-extended totals converge strongly in $H^1$ on each bounded ball, and their far amplitudes converge in mass, to the true solutions for the stepped bodies at the limiting parameter. Here is a proof not requiring any uniform regularity of the rounding. Fix a ball containing all bodies at these fixed sizes with an exterior free annulus. If the local energy norms are unbounded, divide the fields by these norms. Their incident coefficients tend to zero. Local estimates on the free annulus and the outgoing representation from an interior sphere of that annulus bound the normalized fields also on a fixed larger ball. The zero extensions have a weak energy and strong mass limit there along a subsequence. The limit vanishes almost everywhere in the limiting solid by compact interior inclusion. Compact exterior tests give the homogeneous equation and the zero extension gives zero trace on the limiting Lipschitz surface. The outgoing representation passes to the limit by interior regularity in the free annulus. Exterior uniqueness now forces the limit to be zero. Testing by a squared cutoff times the normalized field gives convergence to zero in the original energy norm, a contradiction. Each test is admissible in the individual zero-trace domain.

For bounded unscaled totals the same argument identifies the correct unit incident limit. For a real compact cutoff $\eta$ the identity
\[
           \|\nabla(\eta U)\|_2^2=\|\eta U\|_2^2+\|U\nabla\eta\|_2^2
\]
holds on each exterior and for its zero extension. It passes on the right by strong mass convergence and yields strong local energy convergence. The representation at infinity gives convergence of the far amplitudes. The sequential proof for every converging parameter subsequence gives uniform comparison with the corresponding stepped solutions on the compact ball of parameters. In particular the full energy norm of $U_A-U_O$ on the moving common exterior in $\mathbb B_{R+1}$ converges to its stepped counterpart using the almost everywhere convergence of the domains.

The chamber contains every compact subset of the limiting open last segment for sufficiently small $\epsilon$ along such a subsequence. A normalized chamber mode of bounded eigenvalue, extended by zero to a common box, has bounded energy. Its subsequential strong mass limit vanishes off the closure of the limiting segment almost everywhere. The thin interval outside the openings and the transition strip up the rectangular sides have no additional limiting volume, since $R,L$ are held fixed. The limiting segment is Lipschitz. The resulting limit is in its zero-trace space and satisfies the eigenvalue equation by compact interior tests. Orthonormal families retain their full mass and orthogonality. Conversely the variational upper bounds follow by approximating the limiting trial spaces by compactly supported smooth functions, symmetrized when working in a parity sector. This proves convergence of ordered levels and of full isolated spectral subspaces. Energy convergence for individual eigenfunctions in the common box follows from convergence of the eigenvalues and mass. Consequently the compressed matrices and the projections of the two actual quadratures converge, including the energy norm of the difference of each projected field from its actual chamber restriction. For the latter use strong energy convergence of the ambient totals, indicator convergence and strong energy convergence of the finite-dimensional frames. All these comparisons are uniform in the parameters by the same sequential argument.

For each fixed smoothing the compression depends continuously on $\lambda$. For instance, transport radial intervals from midpoint $m_0$ and signed half-width $h_0$ to midpoint $m_\lambda$ and half-width $h_\lambda$ by $r\mapsto m_\lambda+(r-m_0)h_\lambda/h_0$. The ratio extends smoothly and positively through the common simple zero and is unchanged near it for the parameter controls in (G32). Thus the comparison of mass and energy forms is continuous. There is no change of dimension concealed at the seam.

### 7.3. The entire exposed trace, including the steep parts

Strong energy convergence in the ambient box alone would not justify evaluating a trace on an arbitrary changing wall. In (G33) there is an extra monotonicity that gives the needed uniform trace estimate at fixed $R,L$.

On the positive-$x$ opening use the independent physical coordinates $(v,s)$ of (G26) also in a slightly enlarged box allowing negative $s$. The face of $B$ has depth
\[
                         s=L\chi_\epsilon(x,y)-\epsilon .
\]
Its area element is bounded by
\[
 C_{R,L}\big(1+|\partial_x\chi_\epsilon|+
                        |\partial_y\chi_\epsilon|\big)\,dx\,dy .
\]
To bound a squared trace integral for a smooth ambient function $f$, the first term uses the one-dimensional supremum estimate in $s$ and its $H^1$ norm on the box. For the second term hold $y$ fixed and use monotonicity in the two end intervals of $x$. Change variables from $x$ to $s$ on each interval, with weight $|\partial_x\chi_\epsilon|dx=|ds|/L$. The resulting integral is bounded by $2/L$ times the integral in $(s,y)$ of $\sup_x |f(x,y,s)|^2$. The one-dimensional inequality in $x$ bounds it by the box energy. The third term has the same proof in $y$. The argument extends by density to $H^1$ and gives a trace bound independent of $\epsilon$ for fixed $R,L$. Off the openings the radial slopes are bounded at this fixed $R$ by (G33), and the corresponding estimate uses the radial variable.

For smooth $f$, on the portion where $\chi_\epsilon=1$ the trace integral converges to that on the full flat-in-depth mouth $s=L$, with its true area Jacobian. On the remaining transition region its part with area weight one tends to zero. The terms with derivative weights have upper limits bounded by a constant at fixed $R,L$ times the squared trace integral on the rectangle sides $0<s<L$. Indeed in the changes of variables just used the transition $x$ tends to the corresponding end for almost every $(y,s)$ and $0<s<L$. The same holds in $y$. This gives the bound by dominated convergence. The trace bounds on both the moving and the limiting faces extend these conclusions to a fixed ambient $H^1$ function by approximation. The true fields themselves converge strongly in this ambient space. On the limiting vertical sides the deep stepped total has zero trace. Off the opening the limiting trace is its own spherical wall value zero. Consequently the full positive-side trace has
\[
     \limsup_{\epsilon\to0,\ \lambda\to\lambda_*}
       \|U_{A_{\epsilon,\lambda}}\|_{L^2(\Sigma_{\epsilon,\lambda})}
              \le
       \|U_{A^{\rm st}_{\lambda_*}}\|_{L^2(\{s=L,\ v\in C\})}.    \tag{G34}
\]
There is no large geometrical constant multiplying the single surviving face norm. All bounds used to eliminate zero traces may depend on $R,L$ before smoothing is chosen. This ordering permits the exponential bound on the eventual right hand side from (G16). No assertion about the size of the two local conormals in ordinary surface mass has been used.

### 7.4. Preserving the degree on analytic stars

One may finish on smooth walls or make them real analytic. For fixed $L,R,\epsilon$ the midpoint $m$ and signed half-width $h$ from (G33) can be written
\[
             m=R+n_x^2 M,\qquad h=R n_x+n_x^3 H .
\]
The functions $M,H$ are smooth, even in $x$ and $y$ and continuous in the compact parameter family in every fixed derivative norm. This follows directly from the exact choices in an equatorial strip. The quotient $h/n_x$ is strictly positive by extension, uniformly at fixed sizes over the compact parameter family. Approximate $M,H$ uniformly in $C^3$ by spherical polynomial truncations, preserving parities and continuity in the parameters. Such approximation follows by integration by parts with the sphere Laplacian and the polynomial derivative bounds of a normalized harmonic, the latter from the addition formula and the rotation generators. Reconstruct $m,h$ by the displayed formulas. All radii stay positive and the half-width keeps its sign. The crossing location and angle are still exact.

At these fixed sizes all field comparisons persist under sufficiently accurate approximation, by the compactness proof in §7.2 with the fixed limiting smooth shapes and their Lipschitz envelope. For the moving traces the slopes are now bounded at the fixed sizes, and one can use the radial trace estimate and smooth approximation of the limiting ambient field. The spectral data are continuous by the interval transport using smooth division by $n_x$ at the equator. The prescribed tolerance can also keep the radial width off the openings below $3\epsilon$. Finite polynomial degree here refers to the geometry alone, with no restriction on the angular degrees of the scattered wave.

## 8. Selection of one family on which all assertions hold

We make the order of limits explicit. Choose the fixed widths by §3. Keep the product spectral gap and the smallest real Gram eigenvalue in §4.1 as positive reference constants throughout. Use sufficiently large integers $j$ and $L=L_j$.

1. Compute the strictly positive comparison number $d_L=4\pi\sqrt{2\Gamma_L}$ in the sense of its convergent variational definition (G11), (G17). Its strict sign does not rely on floating point evaluation. Choose the absolute tolerance for the far discrepancy smaller than $d_L/10$ at each of the following three perturbation stages. For the near fields, traces and volumes use tolerances smaller than $e^{-s_* L}$, or any still smaller number needed for the fixed Gram lower bound.
2. Choose the parameter ball about zero small enough for §6.2 and nonzero degree. Then choose $R$ sufficiently large, using the true cap centers of §5.2 and increasing $R$ further if needed for all fixed-depth comparisons, $R\ge L^2$ and the spectral boundary margin. This is the first perturbation stage, from the flat comparison to the stepped physical family. The compression must differ from $M$ by less than one quarter of the positive distance of $M$ from zero on the boundary of the chosen ball. The cluster stays in an interval separated from every other eigenvalue by a positive fixed fraction of the original gap. The parameter ball and any lower bound on its boundary margin may depend on $L$.
3. At this fixed $R,L$, choose the common smoothing in §7 sufficiently small to obtain the same absolute tolerances in the comparisons of the true fields, including (G34), and at most a further quarter of the spectral boundary margin. Keep the chamber volume within $e^{-s_*L}$ of that of the corresponding stepped chamber. One can take $\epsilon R^2\to0$ and $\epsilon$ smaller than any prescribed positive tolerance depending on the already fixed parameters.
4. At the fixed smoothing take the analytic approximation to the same absolute accuracies and within a further quarter of the spectral boundary margin. Retain the separation of all levels outside the selected cluster throughout. All choices so far hold uniformly on the parameter ball. The final real symmetric two-by-two compression minus identity still has nonzero degree at the zero three-vector. Choose a parameter at which it vanishes. This is the **same** geometry on which all stated bounds have been retained.

In particular the complete multiplicity is two, both modes even in $y$, and the spectral gap outside the cluster has a uniform positive lower bound. The chamber volume tends to $abD$ by the fixed-size comparisons and the flat product limit. Reflection gives the symmetric-difference formula (G2). By (G16) and §6.2 we have (G3), including the uniform positive smallest eigenvalue of the real Gram matrix. The errors in the first and third lines of (G16) and the shell estimate (G31) give the near-field and exposed-trace upper bounds in (G4) with $C e^{-s_*L}$ in norm.

The actual full far difference at the chosen geometry lies between $d_L/2$ and $2d_L$. In particular it is strictly positive and bounded by $C e^{-2s_*L}$ by (G17). For strict positivity of the true exposed trace, if it were zero then $U_A$ restricted to the common exterior would have zero trace on the whole union envelope, using its own zero face as well. Hence it would equal $U_O$ there. The envelope is half-turn invariant, so its far field is invariant. This would contradict the positive actual difference. This argument uses the **entire** exposed face, not a finite set of samples.

Finally, the separate zero traces of $w_j$ and $U_{O_j}$ give $V_j\in H^1_{\rm loc}(G_{A_j})$ up to the interface, with the piecewise gradient and no jump in the values. The test in (G5) applied to the actual $U_{A_j}$ gives zero. Subtraction and Cauchy–Schwarz give the bound in (G5) by
\[
     \big(\|w_j-U_{A_j}\|_{H^1(Q_j)}^2+
            \|U_{O_j}-U_{A_j}\|_{H^1(E_j\cap\mathbb B_{R_j+1})}^2
                                                         \big)^{1/2}.
\]
By integration by parts in each region this functional is the difference of conormals on $\Sigma_j$ in a common normal direction, understood by the full energy test. If it vanished identically at one finite design, gluing would give the actual $U_{A_j}$ by uniqueness and force equal far fields. Thus at every selected finite design this test also has nonzero norm. Its smallness does not give a right inverse for the complete pressure equation.

## 9. Which equation is still missing?

In the exactly cylindrical flat-mouth comparison two noncollinear propagating quadratures are actually carried by (G15). The first unpaid equality there is
\[
           (\mathcal D_{L+D}-\mathcal D_L)f_L=0 .
\]
Every propagating term of this identity is exactly satisfied. Every evanescent diagonal difference is nonzero. If the identity held, the aperture would have only the two propagating factors, which §4.2 shows is impossible for the full exterior response of the incident plane. The genuine spherical geometry at each finite stage was chosen to **preserve** a positive margin from this obstruction. This is a direct failure for the calibrated family, not a universal obstruction for perturbed caps, other guides or other original materials.

The outstanding equation on genuine obstacles is a zero full-face trace or, equivalently in this geometry, zero glued conormal defect on all interface tests. The positive limits away from zero in (G3) do not imply that equation. The physical aperture sizes are fixed, the spectrum is exactly tuned and both phases remain active, but the guide depths and sphere sizes increase and the smoothing and polynomial accuracies can deteriorate without bound. A compact sequence of original legal shapes producing exact equality has not been constructed.

For an arbitrary prescribed $k>0$ and $d$ choose a rotation $P$ sending $e_z$ to $d$ and take materials $k^{-1}P A_j,k^{-1}P B_j$. The pulled-back fields have incident plane exactly $e^{ikd\cdot X}$. The outgoing coefficient is $k^{-1}F(P^{\mathsf t}\omega)$, the chamber level is $k^2$, the other gap scales by $k^2$ and volume by $k^{-3}$. For fixed $k$ the positive lower bounds and the absolute zero limits in the stated norms persist with the corresponding fixed scaling constants. The strict inequalities persist as well.
