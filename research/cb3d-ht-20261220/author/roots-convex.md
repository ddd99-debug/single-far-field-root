# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A local test at a general convex supporting patch

This author calculation proves the mean-height test on a curved visible patch of a general bounded physical pair. The two actual walls need not be convex and need not have controlled derivatives. **Convexity below is a property of a fixed smooth supporting reference patch.** We establish the outgoing estimate from the physical Sommerfeld solution, including the nearly tangential waves. This is needed because a local computation for a tilted plane would not itself justify a claim for corrugations over a curved sheet.

## 1. Physical result

We keep the original assumptions of §1 of [roots-grazing.md](roots-grazing.md) on the complete legal materials, full Dirichlet boundary conditions, single incident plane of coefficient one, and Sommerfeld outgoing scattered fields. Scale lengths to frequency one and write the prescribed plane as $p(X)=e^{id\cdot X}$. A common change of origin can be made with the corresponding one constant plane phase removed from both fields.

Let $R\to\infty$ and suppose both materials lie in $B_{C R}$ with the energy bound (Z2) of [roots-flat.md](roots-flat.md). This bound holds for radial stars with arbitrary slopes, possibly about different centers, by (152)–(153) of [radial-gap.md](radial-gap.md). The local result also applies without a global star hypothesis if (Z2) holds. It is enough to take $C$ sufficiently large to enclose the fixed charts used below after scaling.

Use a smooth embedded patch $\Gamma(y)$ with a smooth unit normal $n(y)$, $y$ in a bounded open coordinate rectangle in $\mathbb R^2$, with larger fixed margins. Write
\[
          X_R(y,t)=R\Gamma(y)+t n(y),\qquad
          g_s=(D\Gamma+s D n)^{\mathsf T}(D\Gamma+s D n).
\]
Assume that for small fixed $|s|$ the normal coordinates are embedded, the metrics are uniformly positive, and $\partial_s g_s$ is positive semidefinite for $0\le s\le s_0$. We can shrink the rectangle and $s_0>0$. The conditions hold, for example, on the outward patch of a fixed smooth convex body. On the rectangle require
\[
 \begin{split}
  &\sup_{Y\in \bar A\cup\bar B} n(y)\cdot(Y-R\Gamma(y))\le o(R)
                                                    \quad\text{uniformly in }y,\\
  &\beta(y)=-d\cdot n(y)\ge\beta_->0 .                              \tag{K1}
 \end{split}
\]
For $-H-2<t<s_0R$ with $H$ fixed the actual solids in the chart are exactly $t<a(y)$ and $t<b(y)$, respectively, with $-H\le a,b\le0$, smooth and transverse where equal. Use the convention that these graph inequalities are restricted to the stated $t$ interval. The outward normal rays above the graph patch reach infinity, by the collar condition followed by (K1). All local angular cutoffs below are supported inside smaller fixed rectangles, leaving the margins needed for the local tests. Denote the sorted heights by $o=\max(a,b)$ and $c=\min(a,b)$.

Fix $0<D\le H$ and $\beta_+\le1$ such that $\beta_+ D<\pi$. Suppose there are finitely many real cutoffs $0\le\chi_i\le1$ at each $R$, with disjoint compact supports where $\beta\le\beta_+$, and constants $h_i\in[-H,0]$ satisfying
\[
 \begin{split}
  &\sum_i\int\chi_i^2\,dy\ge c_*>0,\qquad
   \max_i\big(R^{-1}\|D\chi_i\|_\infty+
                         R^{-2}\|D^2\chi_i\|_\infty\big)\to0,\\
  &\sum_i\int\chi_i^2\left(|o-h_i|+(h_i-D-c)_+\right)dy\to0 .
 \end{split}                                                        \tag{K2}
\]
Here the derivatives of order two refer to the cutoffs only. There are no angular derivative bounds on either true wall.

**Claim.** There is no such sequence of equal complete complex far fields. In particular the angular variation conclusion of §5 of [roots-spikes.md](roots-spikes.md) holds in the chart, with $D=H$, on every smaller open rectangle where $0<\beta<\pi/H$. Indeed that proof used only smooth rescaled cell cutoffs satisfying even the stated Hessian bound. When the outer offset has a limiting continuous profile, or converges in measure to any fixed bounded measurable profile on such a rectangle, (K2) is possible by approximating in mean by heights on fixed fine squares and then increasing the refinement slowly. The conclusion still permits rough profiles with persistent oscillation at physical scale.

We first prove a local outgoing estimate for a **single actual** field. It does not use (K2) or any equality of columns. Its proof addresses the transition region where the square root for the outgoing normal derivative vanishes.

## 2. The normal equation and a local energy budget

Extend the metrics smoothly in $y$ to a fixed flat coordinate torus containing the patch, with uniform ellipticity and smooth coefficients, using a cutoff supported in the larger chart and a positive definite fixed metric outside. We use the sign of the derivative of the metric only on the original patch. Put $J_s=\sqrt{\det g_s}$, $s=t/R$. The physical volume element in the chart is $R^2 J_s\,dy\,dt$. Define
\[
         u=J_s^{1/2}U(X_R(y,t)),\qquad p_0=J_s^{1/2}p(X_R(y,t)).
\]
Use zero extension for the total into its own material. On the coordinate torus define the nonnegative selfadjoint operator
\[
       A_t=-R^{-2}J_s^{-1/2}\partial_i
                 \big(J_s g_s^{ij}\partial_j(J_s^{-1/2}\,\cdot\,)\big).
\]
Repeated indices are summed and $(g_s^{ij})=g_s^{-1}$. Equivalently
\[
               A_t=-R^{-2}\partial_i(g_s^{ij}\partial_j)+R^{-2}V_s
                                                                    \tag{K3}
\]
with $V_s$ smooth and uniformly bounded with its derivatives, by expanding and canceling the extra first derivatives. Selfadjointness is understood by the closed quadratic form, with discrete spectrum on this compact torus by compactness of the form-domain embedding. Write $\|u\|_1^2=\|u\|_2^2+R^{-2}\|Du\|_2^2$, with the angular mass on $dy$, and use the dual norm $\|\cdot\|_{-1}$. Equivalence with the norms of $(1+A_t)^{\pm1/2}$ is uniform. In particular
\[
 \begin{split}
      \|A_t'\|_{1\to-1}&\le C/R,\\
      \langle A_t'v,v\rangle&\le C R^{-3}\|v\|_2^2
          \quad\text{for $t\ge0$ and $v$ supported in the patch}.
 \end{split}                                                        \tag{K4}
\]
Indeed the derivative of the inverse metric is negative semidefinite there. Primes on operator families denote differentiation in physical $t$.

For a fixed smooth cutoff $\psi$ in the patch, either $v=\psi u$ in the local fluid, or $v=\psi(u-p_0)$ in the free layer, satisfies
\[
               v''+(1-A_t)v=f,\qquad
        \int \big(\|v'\|_2^2+\|v\|_1^2\big)\,dt\le C R,\qquad
                              \int\|f\|_2^2\,dt\le C/R.             \tag{K5}
\]
The integrals extend over $-H-2<t<s_0R$ for the cut total in the fluid, and $0<t<s_0R$ for the cut scattered field. These follow from (Z2), the angular commutator and the normal form. More explicitly the conjugation by $J_s^{1/2}$ removes the first derivative $\partial_t\log J_s$ in the normal Laplacian and leaves a real multiplication term of order $R^{-2}$, namely $-\tfrac12(\log J_s)''-\tfrac14((\log J_s)')^2$ on the left. Move that term to the right. The commutator costs at most $C/R$ times the uncut order-one norm. The zero extension of the cut total has bounded first derivatives in the indicated integral, with the equation asserted inside the fluid.

Put $S_v=\|v\|_2^2$, $K_v=\|v'\|_2^2$ and
\[
                 E_v=K_v+\langle(1-A_t)v,v\rangle .
\]
For the cut total the derivative $E_v'$ has the nonnegative contribution
\[
                      (1+R^{-2}g_s^{ij}a_i a_j)|v_t|^2\,dy
\]
on the graph $t=a(y)$, where $a_i=\partial_i a$ and $b$ is used on the other body. The remaining derivative is
\[
                   -\langle A_t'v,v\rangle+2\Re\langle f,v'\rangle .
                                                                    \tag{K6}
\]
This follows by differentiating the form (K3), integrating by parts in $y$ and using $D v=-v_t D a$ on the wall, just as for the flat stress. Its total non-wall variation is bounded by (K4)–(K5). It begins at zero in the solid collar, and has a bounded value somewhere in $s_0R/2<t<3s_0R/4$ by averaging. Thus $|E_v|\le C$ up to $s_0R/2$.

### 2.1. An order-one bound without assuming an impedance on the curved slice

For the same cut total, including zero extension, one has
\[
              \tfrac12 S_v''=2K_v-E_v+\Re\langle f,v\rangle .      \tag{K7}
\]
The zero trace removes boundary contributions. Let $x=t+H+1$ start at the inner zero level. The integral of the last term in absolute value is bounded by (K5). Integrate (K7) from that level and use $S_v(t)\le x\int_{-H-1}^t K_v$. This gives for $x\ge1$
\[
              S_v'(t)\ge 4S_v(t)/x-Cx .
\]
By (K5) there is a time in $[s_0R/4,s_0R/3]$ with $S_v\le C$. Integrating the inequality for $S_v/x^4$ **backward from that time** gives $S_v(t)\le C x^2$ up to it. Hence on every fixed physical layer the mass is bounded. The usual cutoff energy test of the equation and the zero trace give
\[
        \int_{-H-1}^B\big(\|v'\|_2^2+\|v\|_1^2\big)\,dt\le C_B
                                    \quad\text{for each fixed }B>0. \tag{K8}
\]
This also controls the scattered part in a fixed free layer. No radiation estimate at a wall-intersecting reference has been used to obtain (K8).

## 3. An outgoing estimate through the tangential transition

For the rest of §§3–5 use $v=\psi(u-p_0)$, the cut scattered field, on the free slab. Take a fixed entry $t_*=2$. We prove
\[
    \left\|v'(t_*)-\mathcal T_0 v(t_*)\right\|_{-1}\longrightarrow0,
   \qquad \mathcal T_t=\tau(A_t),\quad
   \tau(\lambda)=
       \begin{cases}
            i\sqrt{1-\lambda},&0\le\lambda\le1,\\
            -\sqrt{\lambda-1},&\lambda\ge1 .
       \end{cases}                                                  \tag{K9}
\]
The index zero in $\mathcal T_0$ means the metric at the reference normal coordinate $t=0$, not an angular mode. We first work at the variable $t$.

Equation (K6) holds without the wall term and implies $|E_v|\le C$ through $s_0R/2$ by averaging and (K5). The current
\[
                        I(t)=\Im\langle v',v\rangle
\]
also stays bounded, since $I'=\Im\langle f,v\rangle$ and the starting values are bounded at $t_*$ by (K8) and interior estimates in the free slab. Our complex pairings are linear in the first entry. The fixed-slice estimates used here and below are
\[
         \|v(t_*)\|_1+\|v'(t_*)\|_2\le C .
\]
Indeed ordinary interior estimates in unit physical balls in a neighborhood of $t_*$, with a slightly larger angular cutoff, bound the integrated physical derivatives up to order two by (K8). In normal coordinates these bound the corresponding scaled derivatives, since the charts in the physical metric have uniformly bounded coefficients and inverses. The interval trace inequality gives the displayed bound.

### 3.1. A normal kinetic estimate

Take $0<\delta<s_0/12$. Integrate (K7) from $t_*$ with a nonnegative cutoff equal to one through $3\delta R$ and zero by $4\delta R$, constant near $t_*$ and with first and second derivatives bounded by $C/(\delta R)$ and $C/(\delta R)^2$. At fixed $\delta$ and large $R$ the boundary term at the entry is bounded, the integrated stress is $O(\delta R)$, and after two integrations by parts the second derivative term costs $C/(\delta^2 R)$ by (K5). Thus
\[
       \limsup_{R\to\infty}R^{-1}\int_{t_*}^{3\delta R}K_v\,dt
                                                        \le C\delta. \tag{K10}
\]
Unless marked otherwise constants in the upper limits below are independent of small $\delta$.

Use
\[
              Q_t=(1+A_t)^{-1},\qquad B_t=2Q_t-1 .
\]
These operators commute with $A_t$ at fixed time. The form inverse identity gives $Q_t'=-Q_t A_t' Q_t$ and $\|Q_t'\|_{-1\to1}\le C/R$ by (K4), since the inverse maps order minus one boundedly to order one. On the spectrum, $B_t=(1-A_t)/(1+A_t)$. Consequently
\[
        \|(1+A_t)^{1/2}B_t v\|_2^2
                                     =\langle(1-A_t)v,B_t v\rangle .
\]
Use (K5) on the right and integrate with a cutoff equal to one through $2\delta R$ and zero past $3\delta R$. Integrating $-v''$ once by parts gives the bulk term bounded by $\int K_v$, a term from $B_t'$ bounded by $C R^{-1}\int\|v'\|_2\|v\|_2$, a cutoff derivative term with $C/(\delta R)$ in place of $C/R$, and an entry term bounded by the fixed-slice estimate. The source costs $O(1)$. Therefore
\[
     \limsup_{R\to\infty}R^{-1}\int_{t_*}^{2\delta R}
                         \|B_t v\|_1^2\,dt\le C\delta .              \tag{K11}
\]
In particular a possible concentration of tangential energy near the entry has to be at $\lambda$ close to one. It is not being assumed absent.

### 3.2. The sign at a positive macroscopic distance

For every fixed $\delta$ as above we claim
\[
      R^{-1}\int_{\delta R}^{2\delta R}
                          \|v'-\mathcal T_t v\|_2^2\,dt\to0 .       \tag{K12}
\]
We justify this before passing any information back to the entry. The scattered field is represented over the compact true wall by the free outgoing kernel with source $-\mu_U$, $\mu_U=(\Delta+1)\widetilde U$. As in §2.1 of the flat proof, the total variation is $O(R^3)$ by the positive-part argument with a cutoff around the whole body and (Z2). In the layer $\delta R/2<t<5\delta R/2$, (K1) gives
\[
    \partial_t|X_R(y,t)-Y|
        =\frac{n(y)\cdot (R\Gamma(y)+t n(y)-Y)}
                       {|R\Gamma(y)+t n(y)-Y|}\ge b_\delta>0
\]
for large $R$, uniformly in the actual sources $Y$. For any smooth cutoff $\gamma(t/R)$ in this layer the Fourier transform in $t$ of $\gamma v$ thus has norm $O_{\delta,\gamma,N}(R^{-N})$ on $\sigma\le b_\delta/2$ for every $N$, in mass with any fixed number of scaled angular derivatives and factors $\sigma$. Indeed integrate by parts in $s=t/R$ in the kernel with phase $R(|\Gamma(y)+s n(y)-Y/R|-\sigma s)$. The first derivative before multiplication by $R$ is at least $c_\delta(1+|\sigma|)$ and all needed amplitude derivatives are bounded uniformly at fixed $\delta,\gamma$. Scaled angular derivatives of the kernel preserve these bounds. This is a statement about the physical outgoing solution at the prescribed incident wave.

For fixed $\delta$ partition the interval in $s$ by smooth cutoffs $\gamma_j$ of width at most $\epsilon$, with bounded overlap, supported in the above layer, and with $\sum\gamma_j^2=1$ on $[\delta,2\delta]$. Here first $R\to\infty$ at fixed $\delta,\epsilon$, then $\epsilon\downarrow0$. For $t_j/R$ in their respective supports freeze $A_t$ at $A_{t_j}$. We have
\[
  \sum_j\|(\partial_t^2+1-A_{t_j})(\gamma_j v)\|_{L^2(dy\,dt)}^2
                                  \le C_\delta\epsilon^2 R+
                                                    C_{\delta,\epsilon}/R .
\]
To see the coefficient error, use (K3) and the integrated norm of two scaled angular derivatives of $v$, which is $O_\delta(\sqrt R)$ by interior estimates as after (K9) over the larger free slab and (Z2). The coefficient change is $O(\epsilon)$ in each scaled differential term. The other errors are the source in (K5) and the differentiated time cutoffs. After Fourier transformation in $t$ and spectral decomposition of $A_{t_j}$ the factor $i\sigma+\tau(\lambda)$ has modulus at least $b_\delta/2$ when $\sigma\ge b_\delta/2$. The lower frequencies have the preceding rapid bound. Thus the same squared estimate, with an additional factor depending on $\delta$, holds for $(\partial_t-\mathcal T_{t_j})(\gamma_j v)$ by factorization.

We may replace the frozen multiplier by $\mathcal T_t$ on each support with operator error $o_{\epsilon\downarrow0}(1)$ from the scaled order-two angular space to mass, uniformly in $R$. Indeed approximate $\tau(\lambda)$ by a polynomial in $(1+\lambda)^{-1}$ with error arbitrarily small after division by $1+\lambda$, by cutting the tail and uniform approximation on the compactified interval. The norm of $(1+A_t)v$ in mass is bounded by the scaled order-two norm by (K3). For the polynomial use the $O(\epsilon)$ difference of $Q_t,Q_{t_j}$ by (K4). This proves the asserted replacement. Remove the derivatives of the cutoffs, whose squared sum costs $O_{\delta,\epsilon}(1/R)$, divide by $R$ and take the stated limits. This proves (K12).

## 4. Controlling the transition and its complement

### 4.1. The nearly tangential part

For a positive integer $m$ let
\[
 C_t=(1-B_t^2)^m,\qquad W_t=C_t^2,\qquad
       E_m(t)=\langle v',W_t v'\rangle+
                               \langle(1-A_t)v,W_t v\rangle .
\]
The real nonnegative weight $W_t$ here denotes an operator and is unrelated to any chamber field. At fixed $t$ these multipliers commute. The derivative of $W_t$ has norm $O_m(1/R)$ from order minus one to order one, by the polynomial formula and the inverse derivative bound in §3.1. The multiplier $W_t-1$ is $B_t$ times another fixed polynomial in $Q_t$. It follows that
\[
 \begin{split}
 E_m'={}&2\Re\langle f,W_t v'\rangle+\langle v',W_t'v'\rangle\\
        &-\Re\langle A_t'v,W_t v\rangle+
                           \Re\langle (1-A_t)v,W_t'v\rangle .       \tag{K13}
 \end{split}
\]
In the third term separate $W_t=1+(W_t-1)$. The part $-\langle A_t'v,v\rangle$ is bounded below by $-C R^{-3}\|v\|_2^2$ by (K4), because $v$ itself is supported in the patch. There is no support condition on $W_t v$. The remainder is bounded in modulus by $C_m R^{-1}\|v\|_1\|B_t v\|_1$. The last term has the same bound since $(1-A_t)v=(1+A_t)B_t v$. Integrate (K13), using (K5), (K10) and (K11) for these terms and for the first two terms. This gives
\[
        \limsup_{R\to\infty}\sup_{\delta R\le t\le 2\delta R}
                   (E_m(t_*)-E_m(t))\le C_m\sqrt\delta .            \tag{K14}
\]
For example the source integral is bounded by $C R^{-1/2}$ times the square root of the integrated kinetic term, and the operator derivative on the velocity costs $C_m R^{-1}$ times that kinetic term. The coefficient derivative with $W_t-1$ uses (K11). Dropping the glancing region from a square-root approximation would not justify (K14).

Choose $t_R\in[\delta R,2\delta R]$ where $\|v'-\mathcal T_t v\|_2=o(1)$ and $\|v\|_1+\|v'\|_2\le C_\delta$ by (K12) and (K5), for fixed $\delta$. In the spectral variable at that slice set $q=(1+\lambda)^{-1}$, $b=2q-1$, so $W=(1-b^2)^{2m}$. We have
\[
  \sup_{0\le\lambda\le1}\sqrt{1-\lambda}\,W\le C m^{-1/4},\qquad
       \sup_{\lambda\ge0}|1-\lambda|\,W\le C m^{-1/2}.              \tag{K15}
\]
On $|b|\le1/2$ use $|1-\lambda|\le4|b|$ and $(1-b^2)^m\le e^{-m b^2}$. On the rest, one factor $1-b^2=4\lambda/(1+\lambda)^2$ absorbs $|1-\lambda|$ and the remaining factors decay geometrically. At $t_R$ the outgoing substitution changes both $E_m$ and $I$ by $o(1)$. The resulting multipliers are respectively $2(1-\lambda)_+ W$ and $\sqrt{(1-\lambda)_+}$. Thus the uniform current bound and (K15) give $E_m(t_R)\le C m^{-1/4}+o(1)$ with $C$ independent of $\delta,m$.

By (K14), taking first $R\to\infty$ then $\delta\downarrow0$ at each fixed $m$, and using the fixed-entry mass bound in the second inequality of (K15), we obtain
\[
                 \limsup_R\|C_{t_*} v'(t_*)\|_2^2\le C m^{-1/4}.    \tag{K16}
\]
The order of limits does not require uniform Fourier decay as $\delta$ goes to zero.

### 4.2. The remaining directions

Define $G_t=Q_t^5 B_t^5$. The functions $G_t$ and $\mathcal T_t G_t$ have derivatives of operator norm $O(1/R)$ on angular mass. For the second function write it as a function of $q=(1+\lambda)^{-1}$:
\[
                  q^5(2q-1)^5\tau((1-q)/q).
\]
It extends to a $C^3$ function on $[0,1]$, including $q=0$ and $q=1/2$. For clarity, a $C^3$ scalar function of $Q_t$ has the stated derivative bound. Extend the scalar function smoothly to matching order on a larger interval and periodically, use its Fourier series with summable absolute coefficients after multiplication by the frequency, and differentiate each exponential by the integral product formula for $\exp(i s Q_t)$. The derivative norm is at most $|s|\|Q_t'\|$ since $Q_t$ is selfadjoint. The formula follows by differentiating the convergent exponential series or integrating the difference of the two exponentials. This avoids differentiating the unweighted square root at its zero.

For $P=G_t v'-\mathcal T_t G_t v$ the exact equation is
\[
        P'=-\mathcal T_t P+G_t f+G_t' v'-(\mathcal T_t G_t)'v .
\]
The norm of the propagated error from any time in $[\delta R,2\delta R]$ back to $t_*$ is bounded by the integral of the norms of the last three terms. Indeed $\Re\langle\mathcal T_t P,P\rangle\le0$ for each $t$, so the derivative of $\|P\|_2$ is bounded below by the negative of the error norm. One may first use $(\|P\|_2^2+\epsilon^2)^{1/2}$ and then pass to zero. The high frequency weight makes all terms well-defined, and the sliced operators need not commute at distinct times. By (K5) the error integral is at most $C\sqrt\delta$. At $t_R$ the norm of $P$ tends to zero. This proves
\[
                   \|G_{t_*}(v'-\mathcal T_{t_*}v)(t_*)\|_2\to0.    \tag{K17}
\]

### 4.3. Combining the estimates

On any fixed spectral interval $0\le\lambda\le M$ outside a fixed neighborhood of one, $|q^5(2q-1)^5|$ is bounded below by a positive constant. Use (K17) there. In $|b|\le1/(2\sqrt m)$ the weight $C=(1-b^2)^m$ is bounded below independently of $m$, so (K16) and $|\tau(\lambda)|\le C_0 m^{-1/4}$ there control the remaining bounded frequencies. For the spectral tail $\lambda>M$, both $v'$ and $\mathcal T_{t_*}v$ have bounded mass at entry, so the order-minus-one tail is $O(M^{-1/2})$. Let $M,m$ become arbitrarily large after taking upper limits in $R$. This proves (K9) with index $t_*$ on the multiplier.

To replace it by $\mathcal T_0$, approximate by polynomials in $Q$ from order one to order minus one. The error relative to $1+\lambda$ can be made arbitrarily small as in §3.2. Norm equivalence from (K3) suffices. Polynomial differences have mass norm $O(1/R)$ at a fixed displacement by the derivative of $Q_t$. This finishes (K9).

## 5. Passing through the two true walls

We now assume equality of the measured columns and carry out the pressure test with (K9). We detail how the metric and cutoffs enter, since the graph derivatives are not controlled even when the supporting patch is smooth.

### 5.1. Local fields and sources

Rellich uniqueness and continuation in the unbounded common fluid give a single exterior field on the outward normal segments above the outer local graph. Let $Z$ be that field on those segments, zero below the outer graph in the collar. Define $w=U_A+U_B-2Z$ locally with the zero extensions. It is Helmholtz in the difference chambers, equals the actual deeper solution there and has zero trace on all local faces. The source equalities and positive-part domination (W3)–(W4) of [roots-spikes.md](roots-spikes.md) hold for tests inside the chart. They are physical-space identities; in particular $|\mu_Z|,|\mu_{U_A}|,|\mu_{U_B}|$ are dominated by $|\mu_w|$ there. No relation on a bounded remote common component is used. At the ends of the local inward tests the fields can be continued by zero below the solid collar.

For the clipping and weighted estimates of §§2–3 of the spikes calculation, normal coordinates compare the normalized physical energy measure to
\[
        (|u|^2+|u_t|^2+R^{-2}|D_y u|^2)\,dy\,dt
\]
by fixed constants, by uniform ellipticity and the smooth bounded factor $J_s^{1/2}$. The mass and energy bounds on each fixed layer are (K8). In the clipping construction use the planar kernel of §4 of [roots-flat.md](roots-flat.md) on a slightly larger angular patch. A physical unit ball in the fixed layer projects into a coordinate disk of radius $C/R$. The subharmonic lift bound for its mass is in the actual physical metric. Thus, writing $\epsilon_R$ for the last integral of (K2), we may retain the notation $\chi_i$ for cutoffs satisfying the same derivative bounds and at least half the original area bound, with $|U_A|+|U_B|\le C m_R$ on their supports in fixed layers and $b_R=m_R\sqrt{\epsilon_R}\to0$. The radial mass estimate (W5) becomes
\[
       R^{-2}\sum_i \int_{t>h_i}\chi_i^2 |w|^2\,dX\le C b_R^2 .
\]
Below $h_i-D$ the same weighted estimate holds for both own totals. Only the fixed local layer is meant in these expressions.

Take generic lifted entries $s_i=h_i+\lambda_R$ with $s_R<\lambda_R<2s_R$, choosing $s_R\downarrow0$ so slowly that $b_R/s_R^2+d_R/s_R\to0$, $d_R=\max_i R^{-1}\|D\chi_i\|_\infty$. In these entry subscripts $s_i$ is a **physical normal height**. The metric argument at that height is $s_i/R$. The gradient estimate (W6) holds by testing the actual chambers with $\chi_i^2$ times the vertical cutoffs there, since physical gradients of an angular cutoff cost at most $C d_R$. In particular (W7) holds with $s_i<t<t_*$ and test norm given by the square sum of the order-one angular and first normal derivative norms over a fixed layer. Explicitly, for each $U=U_A,U_B,Z$,
\[
       R^{-2}\sum_i\int_{s_i<t<t_*}\chi_i|\varphi_i|\,d|\mu_U|
                    \le o(1)\left(\sum_i\int
                         (\|\varphi_i\|_1^2+\|\varphi_i'\|_2^2)dt
                            \right)^{1/2}.                         \tag{K18}
\]
The proof uses the same first-derivative form (W4) with radial transition cost $C/s_R$, hence the same vanishing coefficient $C[(b_R/s_R+d_R)/s_R+d_R+b_R]$. Multiplying its tests by a fixed smooth angular cutoff and by $J_{t/R}^{-1/2}$ has uniformly bounded cost. For traces at $s_i$, integrate from $o(y)$ to $h_i$ using the weighted mean deficit in (K2) and the own zeros at $o(y)$. This gives an $O(\sqrt{\epsilon_R})$ weighted first-power integral. Use the clipped value bound to get a squared integral $O(b_R)$ and then shift to $s_i$ by vertical integration at squared cost $O(s_R)$. The same trace conclusion holds for $Z$ by domination by an own total.

### 5.2. The initial derivative for the cut fields

Use a fixed $\psi$ equal to one in a neighborhood of the supports. We explain the impedance transfer in detail. The order-one scaled norm on the torus is uniformly equivalent to that associated with $1+A_0$; its order one-half and dual norms have the analogous equivalence by interpolation and duality. This can also be seen directly from the trace characterization of order one-half, minimizing the sum of squared order-one norms and normal derivative norms over an auxiliary half-line, evaluated in the respective spectral bases.

The direct sum commutator bound (J9) holds with $\mathcal T_0$ on the torus. Indeed approximate $\tau(A_0)$ from order one-half to order minus one by polynomials in $Q_0$, with scalar error weighted by $(1+\lambda)^{-3/4}$. The product estimate for $[A_0,\chi_i]$ from order one to the square sum of mass norms is $o(1)$ by (K3) and (K2). The inverse commutator and polynomial telescoping apply as there. Multiplication into a square sum in order minus one uses the bounded recombination of disjoint cutoffs at order one. Consequently at $t_*$, (K9) followed by this commutator gives an error tending to zero in the square sum of order-minus-one norms for $\chi_i(u-p_0)$. This works also for $Z$ because the outward free fields are identical on the support of $\psi$.

On $s_i<t<t_*$ use the **fixed** operator $A_0$ for the transfer. The time variation contributes a source $(A_t-A_0)\chi_i(u-p_0)$ whose integrated square sum in order minus one is $O(R^{-2})$ by (K4), (K8) and disjointness. The angular product commutator and the bounded normal potential of order $R^{-2}$ have integrated square sum $o(1)$ in mass by (K2). In the zero-extension equation the remaining source is
\[
                         R^{-2}\chi_i J_{t/R}^{-1/2}\,d\mu_U ,
\]
because the conjugation is by $J_{t/R}^{1/2}$ and physical volume is $R^2 J_{t/R}\,dy\,dt$. For $P_i=(\partial_t-\mathcal T_0)\chi_i(u-p_0)$ we therefore have $\partial_t P_i=-\mathcal T_0 P_i$ plus exactly the errors and source just stated. The contraction to $s_i$ on order minus one is for the equivalent spectral norm. In the dual test on the source use the adjoint of $\exp((t-s_i)\mathcal T_0)$ applied to order-one data and extend constantly beyond the endpoints. The summed test norm in (K18) is bounded by a fixed multiple of the square-sum input norm, using $|\tau(\lambda)|\le\sqrt{1+\lambda}$. This can first be done on finite sums of smooth eigenfunctions of the auxiliary fixed-coordinate elliptic operator, then by density. The generic lifts avoid source atoms at the endpoints. Thus the entry impedances of the cut scattered fields tend to zero in the same order-minus-one square-sum norm.

Put
\[
                 \phi=d\cdot\Gamma,\qquad
              \phi_i=R\phi+s_i d\cdot n,\qquad j_0=J_0^{1/2}.
\]
Since $|D\phi|_{g_0^{-1}}^2=1-\beta^2$, the operator $A_0$ applied to $\chi_i j_0 e^{i\phi_i}$ equals $(1-\beta^2)$ times that function up to a vanishing square-sum mass error. This follows by direct differentiation of (K3), including both differentiated cutoff terms of (K2). The same holds with any fixed smooth amplitude in place of $j_0$, uniformly for the bounded $s_i$. The inverse-power and polynomial argument of §2.2 of the grazing proof therefore gives the principal coefficient $i\beta$ for $\mathcal T_0$ in the summed order-minus-one norm. Replacing $j_0$ by $J_{s_i/R}^{1/2}$ costs $O(1/R)$ in the summed order-one norm. The derivative of that factor costs $O(1/R)$ as well.

Define $V_i(h)=\chi_i u(y,s_i-h)$ with the corresponding normalized field for each of the three totals. The small trace above and the incoming sign $d\cdot n=-\beta$ now give
\[
       \sum_i\|V_i(0)\|_2^2=o(1),\qquad
       \sum_i\|V_i'(0)-2i\beta\,\chi_i j_0 e^{i\phi_i}\|_{-1}^2=o(1).
                                                                    \tag{K19}
\]
The prime in (K19) is the **inward** derivative. It is important here that the estimate for $Z$ holds by its own source bound, not by identifying derivatives on buried parts of the lifted entries.

### 5.3. The chamber contradiction

For both own fields apply §§3–5 of the grazing calculation with the following choices. The inward interval is $0\le h\le H+2$, and
\[
     S_R=\sum_i\|V_i\|_2^2,\quad K_R=\sum_i\|V_i'\|_2^2,\quad
          T_R=\sum_i\langle A_{s_i-h}V_i,V_i\rangle .
\]
The last quantity is nonnegative. The stress identities (J12) use (K6) in the decreasing normal direction. On this fixed physical interval the integrated metric derivative term is $o(1)$ by (K4), (K8) and the cutoff bounds. The source terms of (K5) with the new cutoffs are $o(1)$ in the summed mass norm, by (K2). The lower-depth mass estimate after (W5) gives $M(D)=0$ as in §4 of the spikes calculation, while (K19) gives $M(0)=0$. The cutoff proof excluding an energy atom at zero works unchanged by ellipticity.

In (J16) demodulate by $-i e^{-i\phi_i}$. The initial load is real in these coordinates, and the shifted angular test vanishes at every earlier graph endpoint because the normal intervals are ordered. Its angular form pairing uses just the uniform bound of $A_{s_i-h}$ from order one to minus one. Thus (J17) holds. For (J15), in the gradient expansion the coefficient of the phase square is
\[
                   R^{-2}|D\phi_i|_{g_{(s_i-h)/R}^{-1}}^2
                                 =1-\beta^2+O(1/R).
\]
Integrating the cross term by parts exactly as in §4 there costs an absorbable gradient square, a constant times the squared demodulated imaginary component and an $O(1/R)$ mass term. Indeed $D(g^{jk}\partial_k\phi_i)=O(R)$ uniformly in this bounded layer. The potential in (K3) costs only $O(R^{-2})$ in mass. Hence (J15) holds with $\beta_+$. The singular-endpoint comparison (J18)–(J20) forces both own inward masses to vanish in the limit.

The outward chamber estimate and the pressure variation argument (J23)–(J24) now give
\[
                 R^{-2}\int\sum_i\chi_i^2\,d|\mu_Z|\to0
\]
in the fixed chart layer. Use the full angular weight and a radial cutoff covering the complete local height range. Physical derivatives of the weights are controlled by (K2) after clipping. For the last pairing take $b_i=-i\chi_i^2 j_0 e^{-i\phi_i}$ and the radial cutoff of (J25). Integrate the normalized equation for $Z$ only below $s_i$, using the factor $R^{-2}J_{t/R}^{-1/2}$ on its physical measure. The bulk tests consist of the radial cutoff terms, the bounded normal potential and $A_t b_i$ times the cutoff. These are bounded by $C\chi_i^2+o(1)$ on each support by (K3) and (K2). The bulk integrations tend to zero since $|Z|$ is bounded by an own total and the inward weighted masses tend to zero. The surface integrals tend to zero by the preceding variation estimate. But the incoming pairing by (K19) is
\[
                         2\sum_i\int\beta\,\chi_i^2 J_0\,dy+o(1),
\]
bounded away from zero. This contradiction proves the claim.

The physical thickness condition is $k D_{\rm phys}\beta_+<\pi$. The argument permits arbitrary winding and topology away from this patch subject to the stated physical bounds. It does not handle every legal pair and does not turn an approximate discrepancy into an exact comparison of the columns.
