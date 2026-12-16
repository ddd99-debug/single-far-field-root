# N270. A regular short column cannot be exponentially small along a full logarithmic height window

Use $a=\rho+iz,\ c=-\rho+iz$, $H=k^2/4>0$. Let a **nonzero scalar** $D$ be single-valued holomorphic for $|a|>R_0$, $|c-e|<r_0$, satisfying the weighted equation
\[
                           D_{ac}=(H+(4(a-c)^2)^{-1})D.               \tag{1}
\]
Increase $R_0$ so the denominator never vanishes. Assume $D(\cdot,e)\not\equiv0$. No bound on the growth order at $a=\infty$ is required. In particular the assertion is available for a nonzero scalar entry of the weighted short column of NTW40-unwrapped, on its regular cross. It does not apply to an arbitrary logarithmic complementary column.

Let $s\to\infty$, $B\ne0$, $B\to0$, $\beta>0$, $\beta\to\infty$, and set
\[
  c(u)=e+B e^{-u/\beta},\qquad \delta=|B|/\beta,\quad
  \sigma=\sqrt{s\delta}.
\]
Suppose on disks tending to the whole $u$ plane there are holomorphic functions $A$ satisfying $A(u)/s\to \alpha e^u$ locally uniformly, with $\alpha\ne0$. Then it is **impossible** that on every fixed disk
\[
                   |D(A(u),c(u))|\le \exp(-c_* s)                     \tag{2}
\]
eventually, with $c_*>0$ allowed to depend on the disk. A fixed open-disk estimate of this kind suffices if the positive log growth of the left side is $o(s)$ on all fixed disks, by the two-constants inequality.

The argument will use the equations in a whole annulus of the height and an arbitrarily long but fixed interval of imaginary $u$ centers. Such a set of centers is different from a single bounded sector or just two fixed roots.

## 1. Laurent equations and a normalization

Write $r=a-c$ and
\[
                F(r,c)=D(r+c,c)=\sum_{n\in\mathbb Z} a_n(c) r^n .
\]
The expansion has a fixed exterior disk on a smaller $c$ neighborhood. The equation $F_{rc}-F_{rr}=(H+1/(4r^2))F$ gives for **every integer** $n$
\[
                 n a_n'=(n+1/2)^2 a_{n+1}+H a_{n-1}.                  \tag{3}
\]
Use $F_+$ for the nonnegative powers and $F_-$ for the rest. In particular $F_+$ is entire in $r$.

Fix any $L>0$ and use centers $c_y=c(iy)$, $-L\le y\le L$. Define
\[
            M_y=\max_{s/4\le |r|\le s}|F(r,c_y)| .
\]
There is $m\ge0$ independent of the centers with $M_y\gtrsim s^{-m}$ by any nonzero Laurent coefficient of $F(r,e)$ and Cauchy's formula.

For each fixed $K$ and $\epsilon>0$, uniformly in these centers as $s$ grows,
\[
 \sup_{\substack{|r|\ge\epsilon s\\ |c-c_y|\le K\delta}} |F_-(r,c)|
       \le C_\epsilon M_y,\qquad
 \sup_{|c-c_y|\le K\delta} \delta(|a_0'|+|a_1|)\le C M_y .             \tag{4}
\]
Indeed all the coefficients through index $-m$ are controlled by their values at $c_y$ on these disks: each is identically zero or of fixed order at $e$, and $K\delta=o(|B|)$. Use Cauchy from the circle of radius $s$ and the same argument for $a_0'$ with the additional factor $1/|B|$. The lower tail costs $O_\epsilon(s^{-m-1})$ by the fixed exterior Laurent circle. Constants in (4) can be taken independent of fixed $K,L$ for sufficiently large $s$.

Also
\[
           \max_{|r|\ge s/4}|F_-(r,c_y)|=o(M_y)
                      \quad\text{if }s|B|\to\infty.                  \tag{5}
\]
If a nonnegative coefficient at $e$ is nonzero this is immediate. Otherwise, if $a_0\equiv0$ then (3) by induction on derivative order makes all positive coefficients identically zero, hence also the negative ones by downward recurrence. So $a_0$ has finite order $p\ge1$. Positive coefficients have orders at least $p+n$ for $n\ge1$ by (3) and induction on derivative order. Thus $a_{-1}$ has order at least $p+1$, and $a_{-j}$ at least $p+2-j$ for $1\le j\le p+2$ by downward recurrence. Divided by $M_y\ge |a_0(c_y)|\gtrsim |B|^p$ the terms are $O(|B|^2(s|B|)^{-j})$ and the remaining tail is negligible too. This proves (5).


## 2. Propagation on an inner disk

For $D_+(a,c)=F_+(a-c,c)$ we have at fixed $a$, from (3),
\[
 \partial_c D_+=a_0'(c)-a_1(c)+
    \int_0^{a-c}\left(H F_+(w,c)+
          \frac{F_+(w,c)-a_0(c)-a_1(c)w}{4w^2}\right)dw .              \tag{6}
\]
For fixed $K\ge1$ use the norm
\[
                  \sup_{|a|\le 3s/4}|D_+(a,c)| e^{-\lambda |a|},
             \qquad \lambda=C_0(1+\sigma\sqrt K)/s ,
\]
with $C_0$ a large absolute constant. The start norm at $c_y$ is $O(M_y)$ by (4) on the radius-$s$ circle and the maximum principle. The integral operator in (6) has norm $\le C/\lambda$. Along the segment from $c$ to $a$ the weight bounds the first contribution by the norm times $Ce^{O(\lambda)}e^{-\lambda(1-t)|a|}$ at fractional position $t$. For the second term use Cauchy on $|w|=2/\lambda$ when $|w|\le1/\lambda$, giving $C\lambda^2$ times the norm for the quotient. Beyond that radius use $|a_1|\le C\lambda$ times the norm and the weighted bound for $F_+$. All segments stay in the evaluation disk in $a$. Here $\lambda\to0$.

Integrating for $|c-c_y|\le K\delta$ gives, for $s/3\le|a|\le 2s/3$,
\[
                |D(a,c)|\le C(1+K)M_y\exp(C(1+\sigma\sqrt K)).         \tag{7}
\]
Indeed the Gronwall exponent is $CK\delta/\lambda$ by (6), with forcing and $D_-$ estimated by (4). Constants are independent of fixed $K,L$.


## 3. The graph bounds radial growth of the slices

For every fixed $Q\ge4$ and $s/2\le|a|\le (Q+1)s$, choose on a small disk about $a$ of radius comparable to $s$ a branch with $A(u)=a$ and $|u-iy|\le C_Q$. This follows from convergence to $\alpha e^u$ and locally uniform inversion on a fixed compact set of logarithm charts. For any fixed $L$ one may use the same $C_Q$ and lower radius factor once $s$ is large enough. Use the index $\widehat c(a)=c(u)$ on this disk. Then
\[
 |\widehat c(a)-c_y|\le C_Q\delta,\quad |\widehat c'(a)|\le C_Q\delta/s,
 \quad |D_a(a,\widehat c(a))+\widehat c'(a)D_c(a,\widehat c(a))|
                                   \le \exp(-c_Q' s)
\]
by (2) and Cauchy, with $c_Q'>0$ allowed to depend on $L$. On each radial segment from $s/2$ to $(Q+1)s$ take a **continuous** choice. The limiting logarithm lifts that whole segment, and a finite chain of inverse charts gives the same for $A/s$. No consistency between rays is needed.

Fix $K>C_Q+3$. On the ray $a=\tau e^{i\theta}$ use the norm
\[
 P(\tau)=\sup_{|c-c_y|\le K\delta}
           |D(a,c)| e^{-\mu |c-\widehat c(a)|},
                       \qquad\mu=(1+\sigma)/\delta .
\]
Cauchy on a circle of radius $1/\mu$ around $\widehat c(a)$ gives $|D_c(a,\widehat c(a))|\le \exp(1)\mu P(\tau)$. Integrate (1) in $c$ from $\widehat c(a)$ to the test point. In this norm the integral costs $C/\mu$ by exponential integration. Thus
\[
 e^{-\mu|c-\widehat c(a)|}|D_a(a,c)|
       \le e^{-c_Q's} + C_Q(\mu\delta/s+1/\mu)P(\tau).
\]
Motion of the weight costs at most another $C_Q\mu\delta/s$ in the logarithmic estimate. Integrate along the ray at fixed $c$, then take the supremum over its fixed disk and apply Gronwall. This gives
\[
       \sup_{\substack{s/2\le |a|\le(Q+1)s\\ |c-c_y|\le K\delta}}
           |D(a,c)|\le M_y \exp(C_{Q,K}(1+\sigma)).                  \tag{8}
\]
Indeed $\mu\delta+s/\mu\le 2(1+\sigma)$, the initial bound follows from (7), and the graph error can be absorbed since $M_y\gtrsim s^{-m}$. All growth constants are independent of fixed $L$.


## 4. Bounded $\sigma$

On a subsequence with $\sigma$ bounded form
\[
               L_s(t,w)=D(st,c(0)+\delta w)/M_0 .
\]
These functions are locally uniformly bounded on $\mathbb C^*\times\mathbb C$, in the sense of eventual domains. Moreover, for $\epsilon\le |t|\le Q$ and $|w|\le K$, their limiting bounds have the form $C_{\epsilon,Q}(1+K)\exp(C_Q'(1+\sqrt K))$ with constants independent of $K\ge1$. Indeed at $w=0$ we have (8) on each fixed enlarged outer annulus and (4) on negative powers. Thus $F_+$ has sup norm $O_Q(M_0)$ on the disk of radius $(Q+2)s$ there. Repeat §2 on the $a$ disk of radius $(Q+1)s$ with the same $\lambda$, using (4) for the negative powers at $|t|\ge\epsilon$. This proves the bounds including their dependence on $K$.

Pass to a holomorphic limit and assume $B/|B|\to\omega$. The limit $L(t,w)$ is not identically zero by the definition of $M_0$ and compactness of the rescaled annulus after translation by $c(0)/s$. But (2) implies
\[
                       L(\alpha e^u,-\omega u)=0
                                  \quad (u\in\mathbb C).
\]
For each fixed $t\ne0$ this gives zeros at an entire arithmetic progression in $w$. The above growth bound and Jensen's formula on disks about a nonzero value exclude that for a nonzero entire slice: the counting upper bound in radius $K$ is $O(1+\sqrt K+\log(1+K))$, whereas there are order $K$ zeros. This contradiction handles even $\sigma\to0$.


## 5. A finite transform when $\sigma\to\infty$

Let $M=\max_{|y|\le L}M_y$; choose a maximizing $y_*$, and put $c_*=c_{y_*}$ (here the subscript denotes a center instead of a decay constant). From (8) at $Q=4$ and Cauchy on $|r|=4s$,
\[
                |a_n(c_y)|\le M e^{C\sigma}(4s)^{-n}\qquad (n\ge0) .  \tag{9}
\]
The constant $C$ is independent of $L$. Put $u_n=n! H^{-n}a_n$, $n\ge0$. Equation (3) for $n\ge1$ is precisely
\[
          u_n'=u_{n-1}+d_n u_{n+1},\qquad
                     d_n=H\left(1+\frac{1}{4n(n+1)}\right).
\]
In particular $d_n$ is uniformly bounded. Form monic polynomials
\[
 p_1=1,\quad p_2=z,\qquad p_{n+1}=zp_n-d_{n-1}p_{n-1}\quad(n\ge2).
\]
For $N=\lceil A_0\sigma\rceil$, with large fixed $A_0$, set
\[
 Z(z,c)=\sum_{n=1}^N p_n(z)u_n(c),\quad
 W(z,c)=z Z(z,c)+\sum_{j=0}^N a_0^{(j)}(c)z^{-j}.
\]
The exact identity
\[
 (\partial_c-z)W=z\{d_N p_N u_{N+1}-p_{N+1}u_N\}
                                +a_0^{(N+1)}(c)z^{-N}                 \tag{10}
\]
follows by telescoping. The zero-mode derivative terms are essential: there is no free choice of a vanishing constant mode.


Use $R=\gamma s/N$, with $\gamma>0$ small depending only on $H$. On $R/2\le|z|\le 2R$ the polynomials have
\[
 p_n=z^{n-1}\left(1+\sum_{j\ge1}p_{n,j}z^{-2j}\right),\qquad
 \sum_{j\ge1}|p_{n,j}|\, |z|^{-2j}
                  \le \exp(C' n/|z|^2)-1=o(1)
\]
uniformly up to $N+1$ by the recurrence, since $N/R^2\to0$. For all $|y|\le L$, uniformly on the annulus, (9), (10) imply for every sufficiently large fixed $A_0$
\[
            |W(z,c_y)|\le M e^{C_1\sigma},\qquad
        |(\partial_c-z)W(z,c_y)|\le |z|\,M e^{-2N}.                  \tag{11}
\]
Here $C_1$ is independent of $A_0,L$ once $\gamma$ is fixed. For the polynomial terms use $n!\le n^n$ and take $\gamma$ small enough that $2R(N+1)/(4Hs)\le e^{-6}$. This gives a geometric sum, with the last two terms absorbing $e^{C\sigma}$ for large $A_0$. For the derivative terms, if $a_0$ is nonzero of fixed order $p$ at $e$, $M\gtrsim |B|^p$ and $|a_0^{(j)}(c_y)|\le C_j |B|^{p-j}$ for $0\le j\le p$. Here $R|B|\to\infty$ since $R\delta\sim\gamma\sigma/A_0$. For larger $j$ use Cauchy on a fixed disk, giving $C j!\,C_2^j$. The series of those bounds divided by $|z|^j$ through $N+1$ is controlled by its first term since $N/R=O_{A_0,\gamma}(\delta)\to0$.


The order-$N+1$ bound divided by $M$ is at most $C|B|^{-p}(2C_2(N+1)/R)^{N+1}=o(e^{-3N})$ by $|B|\ge\delta$ and $N/R=O_{A_0,\gamma}(\delta)$. When $a_0\equiv0$ these derivative estimates are unnecessary.

## 6. Opposed exponential directions and recovery of the low powers

One of the two intervals of length $L$ from $y_*$ stays inside $[-L,L]$. On that interval the curve of centers has nearly constant tangent direction and speed $\delta$. Use a sector of fixed positive opening about the conjugate of its oriented tangent (normalized to unit length). There
\[
         \Re(z(c_y-c_*))\ge \tfrac12|z|\delta |y-y_*|
\]
for all sufficiently large $s$, uniformly on our annulus. Integrate the identity for $e^{-z(c_y-c_*)}W(z,c_y)$ to the far endpoint of this interval. By (11),
\[
          |W(z,c_*)|\le M\left(e^{C_1\sigma-R\delta L/4}
                                                   +2e^{-2N}\right).
\]
Choose fixed $L$ sufficiently large depending on $A_0,\gamma,C_1$ to make this at most $M e^{-N}$ throughout the indicated sector. The choice is valid since $R\delta=\gamma \sigma^2/N$. On the whole circle $|z|=R$ the two-constants principle now gives
\[
                               |W(z,c_*)|\le M e^{-c_1N} .            \tag{12}
\]
Here $c_1>0$ is absolute after choosing the opening and enlarging $A_0$. Indeed after rescaling and rotation the harmonic probability from the unit circle to a fixed closed disk inside the sector before leaving $1/2<|z|<2$ is bounded below uniformly. Apply subharmonic comparison to the logarithm, using $C_1\sigma$ outside this disk. The estimates specify the order of choices: $\gamma$ first, then $A_0$ arbitrarily large, then $L$, then $s$.


The constant Laurent coefficient of $W$ is $a_0$. Its positive coefficients, in the variable $z/R$, are obtained from $u_n(c_*)R^n$ by a triangular matrix with unit diagonal and off-diagonal column sums $o(1)$ by the polynomial bound. The inverse on $\ell^1$ has norm at most two eventually. Thus (12) gives
\[
                  |a_0(c_*)|+\sum_{n=1}^N |u_n(c_*)|R^n
                            \le (2N+1) M e^{-c_1N}.
\]
Recover only $1\le n\le C_3\sigma$, where $C_3$ is a sufficiently large fixed constant depending on (9), independent of $A_0$. Higher $|a_n(c_*)|s^n$ have sum $o(M)$ by (9). For the low powers the conversion factor is
\[
                 (Hs/R)^n/n!\le
                    \exp(C_4\sigma(1+\log A_0))
\]
by $n!\ge(n/\exp(1))^n$ since $Hs/R=HN/\gamma$. The constant $C_4$ is independent of $A_0$. Choose $A_0$ so large that this costs at most $e^{c_1N/2}$ and $C_3\sigma<N$. Consequently the nonnegative part on $|r|\le s$ is $o(M)$. The negative part on the defining annulus is also $o(M)$ by (5) since $\sigma\to\infty$. This contradicts the choice of $c_*$. The proof is complete.

The argument does not replace the need to produce a common high window. It does not infer smallness on a scaled disk from small values at isolated points or absence of a physical second wall from the existence of a short angular period.
