# Analytic wall motion at the full parabolic crossing

This is a test of a proposed inverse **at the analytic germ**, after the finite-order true construction in §§11–12 of [spectrum-global.md](spectrum-global.md). The local fields in this note are auxiliary Helmholtz solutions. No claim of an outgoing realization of the model pair is made.

## 1. Physical coordinates and shape derivatives

Use $k=1$, the prescribed plane $p=e^{iz}$ and $R(x,y,z)=(-x,-y,z)$ in the actual search. Near the circle $x=0$, $\rho=\sqrt{y^2+z^2}=L$ put
\[
      x=(S^2-T^2)/2,\quad \rho=ST,\quad (z,y)=\rho(\cos\varphi,\sin\varphi),
      \qquad S=\sqrt L+u,\ T=\sqrt L+v .
\]
Work evenly under both $x\mapsto-x$ and $y\mapsto-y$, so the local total is symmetric in $u,v$ and its angular series uses $\cos n\varphi$ for all $n\ge0$. Multiplication by $\sqrt\rho$ changes the exact differential operator at angular order $n$ to a nonvanishing factor times
\[
      L_n=\partial_u^2+\partial_v^2+V_n(u)+V_n(v),\qquad
      V_n(t)=(\sqrt L+t)^2+\frac{1/4-n^2}{(\sqrt L+t)^2}.
\]
This follows from the cylindrical $1/\rho$ term and parabolic metric factor $S^2+T^2$. Write $v_n=V_n(0)$. Use $p_\lambda''+(V_0-\lambda)p_\lambda=0$, $p_\lambda(0)=0$, $p_\lambda'(0)=1$ and
\[
 H_\lambda(u,v)=\tfrac12[p_\lambda(u)p_{-\lambda}(v)
                                      +p_{-\lambda}(u)p_\lambda(v)] .
\]
The model gauged phases are $H_0$ and $120(H_1-H_0)$, just different real normalizations of the two germs in (G19). Both vanish on $u=0$ and $v=0$. Their $u$ derivatives on $u=0$ are
\[
      P(v)=p_0(v),\qquad Q(v)=120[(p_1(v)+p_{-1}(v))/2-p_0(v)] .
\]

Move the two **full signed analytic axes** to $u=\eta b(v)\cos n\varphi$, $v=\eta b(u)\cos n\varphi$ with real $b(0)=0$. Thus the circle stays put and the two walls are exchanged, including when continued into the open fluid. An analytic variation of the two actual phases, if available, must supply symmetric solutions $W_P,W_Q$ of $L_n W=0$ at this order, with
\[
         W_P(0,t)=-P(t)b(t),\qquad W_Q(0,t)=-Q(t)b(t).                \tag{133}
\]
The same equations hold on the interchanged axes. The terms from differentiating the gauge vanish on the wall. For a general symmetric analytic field perturbation these are the angular projections of the two linear equations. They test compatibility to **all orders in the transverse variables**, before continuation to a complete wall or radiation at infinity.

## 2. Exact trace equation

For $V=V_n$ let $\mathcal T$ be the real local integral transform
\[
    \mathcal T f(x)=f(x)+\int_{-x}^x K(x,t)f(t)\,dt .
\]
Oriented integrals are meant at negative real $x$. Choose $K$ by
\[
 K_{xx}-K_{tt}+V(x)K=0,\quad
 K(x,x)=-\tfrac12\int_0^x V(r)\,dr,\qquad K(x,-x)=0 .
\]
In $\xi=(x+t)/2,\ \eta'=(x-t)/2$ the equation is $K_{\xi\eta'}=-V(\xi+\eta')K$. Integrate over the rectangle from $(0,0)$ to $(\xi,\eta')$ using the two specified boundary functions. Iterating the double integral on a small complex bidisk gives a uniformly convergent analytic solution for each $n$: the $j$th iterate is bounded by the supremum of the boundary term times $(\sup|V|\,|\xi\eta'|)^j/(j!)^2$. In particular on a disk of radius $a/(1+n)$ in $x$ and $|t|\le|x|$ the kernel has size at most $C (1+n)^2 |x|$ for sufficiently small fixed $a$. On this disk the integral part has norm $O(a^2)$ on bounded holomorphic functions, so $\mathcal T$ is invertible locally on analytic germs by a Neumann series. The same argument in each variable applies to analytic functions of several variables.

Twice differentiating and integrating by parts at the endpoints gives
\[
        (\partial_x^2+V(x))\mathcal T f=\mathcal T f'' ,
            \qquad (\mathcal T f)(0)=f(0),\quad(\mathcal T f)'(0)=f'(0).
\]
The coefficients of $f(x),f(-x)$ in the difference are $V+2(K_x+K_t)(x,x)$ and $2(K_x-K_t)(x,-x)$, both zero. Thus $W=\mathcal T_u\mathcal T_v H$ takes precisely the symmetric harmonic analytic germs to the symmetric $L_n$ germs, with $W(0,t)=\mathcal T H(0,t)$. On the two axes a symmetric harmonic polynomial homogeneous of degree $j$ has equal traces. It is a multiple of
\[
     \Re\{e^{-ij\pi/4}(u+i v)^j\}
\]
for real coefficients. On either axis the multiplier of the corresponding power is $\cos(j\pi/4)$. This is zero at $j=2\bmod4$ only and otherwise has absolute value at least $1/\sqrt 2$. Using the convergent series (and, if necessary, shrinking the radius) proves that (133) is solvable **as an analytic germ** exactly when
\[
       [t^{4j+2}]\mathcal T^{-1}(P b)
           =[t^{4j+2}]\mathcal T^{-1}(Q b)=0\qquad(j\ge0).           \tag{134}
\]
Arbitrary additional harmonic coefficients at degrees $2\bmod4$ are free if they converge, since they prescribe zero traces after transformation. In particular local trace compatibility does not fix the physical solution of a global exterior problem.

## 3. Solving both infinite rows, including the resonant collision

Write $b=\sum b_j t^j$. Define the lower triangular operators
\[
       S_1 b=t^{-1}\mathcal T^{-1}(P b),\qquad
       S_5 b=t^{-5}\mathcal T^{-1}(Q b).
\]
They preserve leading coefficients and have no first subdiagonal. Indeed,
\[
 \begin{split}
    \mathcal T^{-1}t^m &=t^m+\frac{v_n}{2(m+1)}t^{m+2}+O(t^{m+3})\quad (m\ \text{even}),\\
    P&=t-v_0 t^3/6+O(t^4),\qquad Q=t^5-v_0 t^7/14+O(t^8).
 \end{split}
\]
The first follows from the intertwining recurrence below. For the others $\mathcal T_0$ (the transform with angular index zero) maps $\sum_{j\ge0}\lambda^j t^{2j+1}/(2j+1)!$ to $p_\lambda$. In $Q$ the first surviving power before that transform is $t^5$, followed by order nine.

Thus (134) consists of $b_1=0$ and, at each $j\ge1$,
\[
        [t^{4j+1}](S_5-S_1)b=0,\qquad [t^{4j+1}] S_1 b=0 .
\]
The first equation has highest unknown $b_{4j-1}$ with coefficient
\[
             D_{j,n}=\frac{2v_0}{21}
                      -\frac{2 v_n}{(4j+1)(4j+5)}
               \ge 2 v_0(1/21-1/45)>0.                            \tag{135}
\]
The second has highest unknown $b_{4j+1}$ with coefficient one. At $j=0$ the two leading constraints coincide, and $[t^2]\mathcal T^{-1}(Qb)=0$ is automatic. There is no extra rank at that first order. All even coefficients $b_{2j}$ for $j\ge1$ are free. Conversely every such set gives the unique odd coefficients. This computation uses both real phases and their different lowest orders.

### Uniform analytic bound

In particular the freedom in this calculation is not just formal. Suppose the freely chosen coefficients obey
\[
                    |b_{2j}|\le B_n H^{2j},\quad j\ge1,
\]
for some fixed $H\ge1$. The resulting $b$, and a choice of the two symmetric $W$ with no free homogeneous additions in harmonic coordinates, are analytic on fixed disks about zero with
\[
                |b|+|W_P|+|W_Q|\le C B_n e^{C(1+n^2)}.             \tag{136}
\]
Constants and radii depend on $H,L$ only. We are not claiming optimal dependence on $n$.

To prove this, let $\ell_{m,d}=[t^{m+d}]\mathcal T^{-1} t^m$. Then $\ell_{m,0}=1,\ \ell_{m,1}=0$. The vector of initial values and first derivatives is preserved. With $V_n(t)=\sum_{q\ge0} v_{n,q}t^q$ we have $|v_{n,q}|\le C_0^{q+1}(1+n^2)$. Compare coefficients in $(\mathcal T^{-1} t^m)''=\mathcal T^{-1}(\partial_t^2+V_n)t^m$. For $d\ge2$, $A_{m,d}=(m+d)!\ell_{m,d}/m!$ obeys
\[
      A_{m,d}=\mathbf1_{m\ge2} A_{m-2,d}
          +\sum_{q=0}^{d-2} v_{n,q}\frac{(m+q)!}{m!}
                                     A_{m+q,d-2-q}.                \tag{137}
\]
In particular $A_{m,2}=v_n(\lfloor m/2\rfloor+1)$, which gives both parities,
\[
            \ell_{m,2}=
         \begin{cases}
          v_n/(2(m+1)),&m\ \text{even},\\
          v_n/(2(m+2)),&m\ \text{odd}.
         \end{cases}                                               \tag{138}
\]

For $d\ge2$ put $Z_j=1+(1+n^2)/(j+1)$. We claim
\[
                |\ell_{m,d}|\le C_1^d Z_{m+d}^{\lfloor d/2\rfloor}.
\]
Expand (137) completely. At each potential step iterate the first summand zero or more times before using a coefficient $v_{n,q}$. The total index never increases, so with $D=m+d$ there are at most $D+1$ choices of this repetition count per potential step. A nonzero term reaching $d=0$ in $l$ potential steps has $2l+\sum q=d$. There are at most $2^d$ compositions, the factorial products are bounded by $D^{d-2l}$, and the potential factors by $C_0^d(1+n^2)^l$ after increasing $C_0$. Divide by $(m+d)!/m!\ge(D/e)^d$ (the geometric mean of the last $d$ integers is at least that of all $D$). This gives the claim after increasing $C_1$.

For the coefficient from $t^k$ to $t^j$ in either $S_1$ or $S_5$, with $j-k=d\ge2$, this implies the bound
\[
                  C_2^d Z_j^{\lfloor d/2\rfloor}.                  \tag{139}
\]
Convolve with the analytic coefficients of $P/t$ or $Q/t^5$ and use that the output index before the division is $j+1$ or $j+5$. Both have only the identity on the diagonal and a zero first subdiagonal.

Let $B_j^*=\prod_{i=1}^j Z_i$. Choose $D_1$ sufficiently large independent of $n$. The triangular solution satisfies
\[
                      |b_j|\le B_n D_1^j B_j^* .
\]
Indeed the free indices satisfy this for $D_1\ge H$. In the second equation above (135) an earlier term at lag $d\ge2$ costs at most $(C_2/D_1)^d$ of the proposed bound since $B_j^*/B_{j-d}^*\ge Z_j^d$. In the first equation solved at output index $j'=4j-1$, a lag $d\ge1$ from $j'$ uses (139) with shift $d+2$ and final index $j'+2$. Here $\lfloor(d+2)/2\rfloor\le d$, so the same product bound works, losing at most a constant $2C_2^2/\inf D_{j,n}$. Sum the geometric bounds and take $D_1$ large. This proves the induction. Finally $B_j^*\le\binom{j+1+n^2}{j}\le 2^{j+1+n^2}$. The same product estimate with an enlarged $D_1$ applies to $S_1 b,S_5 b$ by (139). For the harmonic extensions on two variables we lose at most a factor $\sqrt2$ and a geometric factor in the coefficients. Applying the two direct transforms on smaller fixed bidisks costs $C e^{C(1+n)}$ by the double-integral series in §2, since $\sum a^{2j}/(j!)^2\le e^{2a}$. This proves (136). In particular it recovers a common disk for all the inverse images used here, beyond the initial small disks of the Neumann argument.

For example choose $b_2=e^{-n^3}$ and all higher even coefficients zero **at every angular order** $n$. Equations (135)–(139) give real signed analytic variations with nonconstant angular curvature, and both gauged phase variations converge with all derivatives on a smaller open neighborhood of the whole circle by normal convergence in a complex strip of $\varphi$. These are nontrivial exact directions in the full analytic *linearized local* problem. The estimate does not establish closure under the nonlinear products of variations, which convolve angular orders. In particular the Gaussian loss in (136) cannot be discarded in a nonlinear iteration.

## 4. Fixed amplitude and the nonlinear Taylor equations

One can solve the full nonlinear **Taylor** equations at finite amplitude. The following bound also yields actual local Helmholtz solutions with exponentially small error on a specified shrinking neighborhood. It does not provide an analytic solution on a fixed neighborhood.

Fix a nonzero real $\eta$, prescribe the even part in $t$ of the common signed graph by $b_{\rm even}=\eta t^6\cos\varphi$, and take the graphs $u=b(v,\varphi)$, $v=b(u,\varphi)$. For $a=1,5$ denote the corresponding fixed model phase in §1 by $H^{(a)}$ and its derivative on the axis by $P^{(a)}=P,Q$ respectively. Seek symmetric corrections $W^{(a)}$ satisfying the gauged PDE order by order, with
\[
       (H^{(a)}+W^{(a)})(b(t,\varphi),t,\varphi)=0
                   \quad\text{for both }a=1,5.                    \tag{140}
\]
These are two real equations on one signed graph. The exchanged equations follow by symmetry. Use exponential Fourier coefficients with real even symmetry, and transforms with index $|n|$ on frequency $n$.

Set all free homogeneous additions of §2 to zero in harmonic coordinates for $W^{(a)}$. Let $h^{(a)}_k$ be the coefficient of $t^{k+a}$ in its harmonic-coordinate trace. It is zero when $k=1\bmod4$. A coefficient at degree $m=k+a$ supplies the symmetric harmonic polynomial of §2 divided by $\cos(m\pi/4)$, followed by both direct transforms. Start graph and corrections at index six. Apply $t^{-a}\mathscr T^{-1}$ to (140), with the transform acting separately on each angular frequency, obtaining
\[
      h^{(a)}+S_a b+N_a(b,h^{(a)})=0,\qquad h^{(a)}=\sum h^{(a)}_k t^k.
                                                                    \tag{141}
\]
Here $N_a$ applies the same axis operator to
\[
 H^{(a)}(b,t)-P^{(a)}(t)b+W^{(a)}(b,t)-W^{(a)}(0,t).
\]
The first difference starts with powers $u^r$ of order $r\ge3$ since $H^{(a)}_{uu}(0,t)=0$ by the equation and the zero trace. The second has $r\ge1$. A contribution from $W^{(a)}$ with input index $k$ and graph coefficients at indices $\ell_i$ has output
\[
              j=k+\sum_{i=1}^r(\ell_i-1)+d,                        \tag{142}
\]
where $d\ge0$ counts total added degree in all transforms. The same holds for the term of degree $k+a$ from $H^{(a)}$ with $k\ge1$ and only the final inverse transform. Thus $N_a$ at $j$ uses unknowns only through $j-5$.

At $j=4i+1$ both $h$ terms vanish. First subtract the equations to solve for $b_{j-2}$ by (135), then solve for $b_j$ using the first phase. At nonmissing indices solve for the $h$ coefficients after determining the graph coefficient. That is, compute $b_{j-2}$ at its own index by looking ahead two powers. Below order six all equations hold with zero unknowns. This gives unique formal real even solutions of (140) in the stated gauge. The use of the two-degree look ahead does not change the already determined lower coefficients.

## 5. A growth bound

Give each unknown of index $k\ge6$ grade $p=k-3$. Its angular frequencies satisfy $|n|\le p$ and
\[
        \|b_k\|_{\ell^1_\varphi}+
        \sum_{a=1,5}\|h^{(a)}_k\|_{\ell^1_\varphi}
                    \le C^k\sqrt{k!}.                              \tag{143}
\]
Here the norm sums absolute Fourier coefficients. Constants may depend on $\eta,L$.

### 5.1. A shift difference

For output index $j$ in $S_a$ and $|n|\le j$ the shift $d\ge2$ costs at most $C^d(1+j)^{\lfloor d/2\rfloor}$ by (139). In $S_5-S_1$ this improves to
\[
                         C^d(1+j)^{\lfloor d/2\rfloor-1}.           \tag{144}
\]
The nonconstant terms in $P/t,Q/t^5$ have shifts at least two and already give the improvement. The remaining term is $\ell_{m+4,d}-\ell_{m,d}$ with $m=j-d+1$. From (137), putting $D=m+2+d$,
\[
 \ell_{m+2,d}-\ell_{m,d}
 =\left(\frac{(m+2)(m+1)}{D(D-1)}-1\right)\ell_{m,d}
       +\frac{\sum_{q=0}^{d-2}v_{n,q}\ell_{m+2+q,d-2-q}}{D(D-1)}.
\]
The multiplier in parentheses is $O(d/D)$ and $|v_{n,q}|\le C^{q+1}(1+j)^2$. Use the bound after (138), then repeat for the next shift by two. This proves (144).

### 5.2. Terms with products

Write $p=j-3-e$ for the grade of the output unknown, with $e=2$ for the equation solving $b_{j-2}$ and $e=0$ elsewhere. For a linear term of shift $d$ the grade loss from output to input is $D=d-e\ge1$, except for the identity from $b_j$ to $h_j$, with $D=0$. In the subtracted equation $d=2$ is the inverted diagonal. For a product (142) let $D$ be $p$ minus the sum of its unknown input grades. Then
\[
 D=
 \begin{cases}
      2r+d-e,&\text{from }W^{(a)},\\
      k+2r+d-3-e,&\text{from }H^{(a)} .
 \end{cases}
\]
Thus $D\ge0$. This proves the frequency bound inductively, since the only nonzero terminal graph input has frequency one at grade three and frequencies add.

For those products the multiplier before the unknown input coefficients is bounded by
\[
                        C^{D+r+1} p^{r+d/2}.                        \tag{145}
\]
In the case of $H^{(a)}$ this follows from analyticity, $k\le D+5$, and the inverse monomial bound following (138). For a correction of harmonic degree $k+a$, consider the term with $u$ exponent $i$ and $v$ exponent $k+a-i$. Its normalized coefficient is at most $\sqrt2\binom{k+a}{i}\le C^{i+1}p^i$. The direct transform in $u$ must raise $i$ to $r$. Its coefficient costs at most $(C p)^{r-i}$ by Cauchy's inequality on the disk of radius $c/(1+|n|)$ from §2, dividing out the original power. Here $|n|\le k-3$. For a shift $q$ in the direct transform in $v$ use two cases.

* If $k+a-i\ge k/2$, all intermediate powers are at least $k/2$. Inverse coefficients at any shift $l\ge2$ cost at most $C^l(1+k)^{\lfloor l/2\rfloor}$ by the estimate after (138). Invert the unit triangular array, summing compositions of $q$ with at most $2^q$ choices, to obtain $C^q(1+k)^{q/2}$.
* Otherwise $r\ge i>k/2$. The direct-transform bound on a fixed small disk costs at most $C^{q+1}e^{C(1+|n|)}$ after dividing out the input power, hence at most $C_1^{q+r+1}$.

Finally the inverse applied after the product has output degree $j+a$ with frequency at most $p$. Its shift $l$ costs at most $C^{l+1}p^{l/2}$. Summing the possibilities for $i$ and the shifts totaling $d$ adds at most a factor $C^{d+r+1}$, absorbed in (145). Fourier multiplication costs at most the product of the norms. The inverse in (135) is uniformly bounded at every frequency.

### 5.3. Summation

For a product node with $m$ children of grades $p_i\ge3$, $m=r+1$ for a correction and $m=r$ for a model term. Their sum is $p-D$. Thus
\[
  \frac{p!}{\prod p_i!}
        \ge \frac{p!}{(p-D-3(m-1))!(3!)^{m-1}}
        \ge \frac{(p/\exp(1))^{D+3(m-1)}}{6^{m-1}} .
\]
The maximum product of factorials at fixed sum occurs by moving all excess to one part. In both cases $D+3(m-1)\ge2r+d$, using $r\ge3$ in the model term. Consequently after dividing by $\sqrt{p!}$ and restoring $\sqrt{p_i!}$ on each child, (145) costs at most $C^{D+m+1}$. At a unary node (144) for $e=2$ and the ordinary bound otherwise give a normalized cost $C^{D+1}$ by the same factorial inequality.

Expand the recursion in ordered rooted trees. The sum of grade losses and leaf grades is $p$. There are at most $p/3$ leaves, fewer branching nodes than leaves and at most $p$ positive-loss unary nodes. Zero-loss unary nodes can only pass from an $h$ to its simultaneous $b$ and cannot repeat consecutively. Hence there are $O(p)$ nodes. The number of terms is at most exponential in $p$: encode the ordered tree by its depth-first balanced parentheses, the node losses by a weak composition of at most $p$, and the types and two phases by a bounded choice at each vertex. Grades are determined from below with each leaf of grade three. At a product node possible splits between the model degree and extra shift are bounded by $C^{D+m+1}$, and (145) already sums internal transform choices. No count of angular assignments is needed in the convolution norm. The product of normalized bounds and leaf costs is at most exponential in $p$. This proves (143).

## 6. What the truncations do on the actual equation

Truncate the $b_k,h^{(a)}_k$ at $k=N$ and apply the two direct transforms exactly to the resulting finite harmonic sums. Divide by $\sqrt\rho$ to recover the local physical variables. The fields solve the three-dimensional Helmholtz equation exactly on a neighborhood of the circle. They have two real components with the indicated independent leading terms. The two moving graphs have the given nonzero sixth coefficient on the whole construction, independently of $N\ge6$.

For some fixed $c>0$ on $|u|,|v|\le c/\sqrt N$ and a fixed small complex strip in $\varphi$ all these fields are uniformly bounded. Indeed a term of index $k$ in the pre-transform polynomials has bound $C^k\sqrt{k!}(c/\sqrt N)^{k+a}$ by (143) and the angular support. The direct transforms cost at most $C e^{Ck}$ separately on each term on this common small disk. Choose $c$ so the resulting series is geometric. The same argument for the graph bounds its displacement by $C' |v|^6$ or $C' |u|^6$ there, retaining the first six powers before majorizing. In particular substitution is allowed on a smaller disk. By (140)–(142) all trace coefficients through degree $N$ vanish after substitution, since the first omitted index cannot contribute at those degrees. Schwarz's lemma on concentric disks or a geometric remainder estimate bounds the **two** real residuals by $C e^{-c' N}$ on $|t|\le c/(4\sqrt N)$.

The decrease of radius matters here. There is no assertion that the nonlinear series converge on a common disk. More fundamentally, the constructed Cauchy data are chosen freely at the seam, whereas a true design would need the **physical** $U_C[p]$ to have those data and continue through the exterior. The wave-group estimate in [log-wedge.md](log-wedge.md) takes a true zero-face solution on a fixed neighborhood as input. The exponentially small nonzero boundary errors here and the shrinking radius do not supply that input.
