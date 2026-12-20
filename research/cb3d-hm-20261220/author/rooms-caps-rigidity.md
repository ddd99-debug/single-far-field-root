# All exact hidden-to-room extensions on the folded bodies

HM author proof. Use [rooms-caps.md](rooms-caps.md) through §6, with all its notation. The additional polynomial obstruction of §7 there is independent. The edge-resonance method follows frozen HT/author/edge.md §§1–2, equation (24), and its R1401 antecedent. We derive the meridian coefficients directly and use a separate height count and perturbation sign for this geometry. Here no class of data on the mirror is prescribed. The main new ingredients are a resonance in the edge jets and a count excluding escape to unbounded vanishing order.

Define the **real** subspace
\[
 \mathcal V=\{w\in H^1_0(Q):(-\Delta-1)w=0,\quad \partial_x w|_I=0\}.
\]
This is exactly the space of full room modes restricting to $M$-even Dirichlet modes on $H$. In fact, $H$ is symmetric about $x=0$. The difference $w-w\circ M$ has zero Cauchy data on the aperture, so vanishes in $H$. The true upper hidden wall belongs to $\partial Q$ and the other hidden wall is its reflection. Hence both traces vanish. The converse is immediate and restriction to $H$ is injective by continuation. None of this argument asserts that every room mode has $h_I=0$.

**Theorem.** Choose the polynomials in the folded construction, then take $\delta>0$ sufficiently small and fix it.

1. On the rotating body $\mathcal V=\operatorname{span}_{\mathbb R}\{z\Phi,y\Phi\}$.
2. On the deformations (C5) for all sufficiently small $\epsilon\ne0$, $\mathcal V=\operatorname{span}_{\mathbb R}\{U_\epsilon\}$. This dimension persists as an upper bound on a neighborhood in the topology of smooth paired deformations. In particular the perturbed body cannot supply two independent phases that glue with zero aperture derivative, even without any parity in $y$.

The original two-dimensional compatibility therefore loses one direction when the rotational symmetry is broken as in (C5). In the rotating case only one direction is $J$ even. In both cases the full physical pressure gap, even on modes not satisfying the zero derivative test, is given in (C6).

## 1. Reduction on the rotating body

In this proof $R=\sqrt{a/\delta}$ denotes the **inner** radius. Put
\[
    \Omega=\{(r,x):0<r<R,\quad |x|<f(\delta r^2)\}.
\]
The common chamber is its rotation with the open axis included. By the first-root property $\Phi>0$ inside this chamber. On each half $z>0$ or $y>0$, the relevant function $z\Phi$ or $y\Phi$ is positive and Dirichlet, so the first eigenvalue is one and simple, by the argument in §6 of the companion proof. An angular mode of order $m\ge2$ at one in $H$ is impossible. Indeed its real meridional coefficient times $\cos\phi$ would be an admissible first-mode angular test on the $z>0$ half. Its quotient there is smaller than one by replacing $m^2/r^2$ by $1/r^2$ in the radial energy, with all angular normalization factors cancelling. Admissibility follows also by cutting out the axis and using the order-$m$ vanishing there from smoothness. At order one the two principal-mode conclusions give precisely the two declared restrictions. Since the bodies rotate, the projections at each order preserve the full room and the mirror condition.

It remains to exclude an order-zero mode in $\mathcal V$. This step needs information at the point where a chamber wall is continued through the hidden crossing.

## 2. Finite jets at the inner crossing

Write $t=r-R$ and orient the signed sheet as
\[
        x=g_*(t)=-f(\delta(R+t)^2)
                  =t+p t^2+q t^3+s_4t^4+s_5t^5+O(t^6).
\]
Here $g_*$ is the reflected lower sheet, unrelated to the upper graph $g$ of the companion construction. If $u$ is the meridional coefficient of an angular order $m$, put
\[
             v=\sqrt{R+t}\,u,\qquad
      V(t)=1-\frac{m^2-1/4}{(R+t)^2}.
\]
The equation is
\[
             v_{xx}+v_{tt}+V(t)v=0 .                            \tag{D1}
\]
A common mode is smooth up to the smooth full-room wall through the crossing by ordinary local Dirichlet regularity. Its Taylor series there is even in $x$ because the equality under reflection holds throughout the interior wedge in $H$, up to this point. It vanishes formally on $x=g_*(t)$ by the true zero trace on the opposite sheet and this parity.

For completeness no nonzero mode here has a flat jet. The analytic meridian boundary is straightened conformally by the holomorphic extension of $\zeta\mapsto\zeta-i g_*(\zeta)$ with the conventions $t+ix$ in the original plane. Its derivative at zero is nonzero. Equation (D1) becomes the Laplacian plus a bounded potential. Reflect the solution oddly and the potential evenly across the straightened boundary. There is no derivative jump in this weak equation, and the reflected solution is $H^2$ locally, smooth on each closed half near the point. Flatness would bound the solution and its first two derivatives by every fixed power of the radius on these halves.

To see that such flatness is impossible, for half-integral $\tau=j+1/2$ with $j\ge1$ use
\[
  \|\rho^{-\tau-1}h\|_2
       \le \frac2\tau\|\rho^{1-\tau}\Delta h\|_2
\]
in the straightened plane, first for smooth $h$ supported in an annulus around zero. In $\log\rho$ and polar angle, conjugating $\rho^2\Delta$ by the weight gives the multiplier $(i\xi+\tau)^2-n^2$ of modulus at least $\tau/2$ since the two factors have moduli at least $|\tau-|n||$ and $\tau+|n|$. Density gives the same inequality in $H^2$ on the annulus. Apply to the reflected function cut off outside a small ball, with the outer derivatives supported in $\rho_0<\rho<2\rho_0$. An inner cutoff can be removed for each fixed $\tau$ by the flat jet estimates. Absorb the bounded potential term on the right for large $\tau$. Comparing the norm inside $\rho<\rho_0/2$ to the cutoff error in the fixed outer annulus and sending $\tau$ to infinity yields zero in that inner disk. This contradicts continuation.

The leading nonzero homogeneous polynomial of $v$ is harmonic, even in $x$ and vanishes on $x=t$. After normalization it is $\Re(t+ix)^L$ with
\[
                              L=2,6,10,\ldots .                   \tag{D2}
\]
We shall use the next four orders at the same point. In particular this is a trace test in the smooth **full** room. Arbitrary eigenfunctions of the cornered $H$ need not have these jets.

### Second order

For $L=2$ write $v(0,t)=t^2+A t^3+B t^4+C t^5+D t^6+\cdots$ formally and $V=X+Yt+Zt^2+\cdots$. Put $P=\partial_t^2+V$. By (D1), the formal trace through order six is
\[
     v(0,t)-\tfrac12 g_*^2 P v(0,t)
       +\tfrac1{24}g_*^4 P^2v(0,t)
       -\tfrac1{720}g_*^6 P^3 v(0,t).
\]
Here the notation $v(0,t)$ uses the order $(x,t)$. At degrees three and four it gives $A=-p,\ B=5p^2/4-q/2-X/12$. At degree five the coefficient of $C$ is $-4$. Eliminating it and using that the coefficient of $D$ at degree six is zero gives
\[
       -4p^2q+4p s_4+3q^2-2s_5
          +\frac{2}{15}(pY+qX)+\frac{2}{45} Z=0.                 \tag{D3}
\]
For instance $P^2v=v^{(4)}+2Vv''+2V'v'+(V''+V^2)v$ and
$P^3 v|_0=720D+72XB+36YA+28Z+6X^2$, which give the stated identity by collecting the powers.

The order-one angular solution $r\Phi$ has $L=2$ by its double trace zero. Subtraction of its (D3) from the one for any hypothetical order-zero angular solution with $L=2$ forces
\[
                            q=2p/R-1/R^2 .                       \tag{D4}
\]
For $r\Phi$ the initial series of $v$ is a multiple of $(R+t)^{3/2}F_\delta(\delta(R+t)^2)$, so after division by its quadratic coefficient $A=O(1/R)$ and $B=O(1/R^2)$. This follows by factoring the double zero and using $s=a(1+t/R)^2$. Consequently $p=O(1/R)$ and $q\to-1/6$ by the formulas above. Thus (D4) fails for all small $\delta$.

## 3. Uniform bound on the other orders

First the physical half-height of $H$ satisfies
\[
                      \max f\le\pi/2+C_0\delta                   \tag{D5}
\]
on $0\le s<a$. Away from the double zero this follows from (C3) and the uniformly simple first root at the limit. Near $a$ we have $DF_\delta$ bounded strictly below by a positive number. At $x=\pi/2$ formula (C3) is then strictly negative, while the value at zero is nonnegative. This proves (D5). Enclose $H$ in the rectangular box of side lengths $\pi+2C_0\delta,2R,2R$. Dirichlet comparison shows the number of eigenvalues of $H$ at most one, counted with multiplicity, is uniformly bounded. Indeed on this box the first longitudinal integer must be one and
\[
      (\pi/(2R))^2(j^2+k^2)
                  \le 1-\pi^2/(\pi+2C_0\delta)^2=O(\delta)
\]
for the two positive transverse integers. Here $R^2=a/\delta$.

For an order-zero angular solution its leading harmonic at the corner divides the meridian wedge of opening $\pi/2$ into $L/2$ sign sectors. More precisely choose one ray in each sector strictly inside the wedge, avoiding the leading zeros. The rays, in their successive angular order, have alternating constant signs on sufficiently short initial open segments. Label these segments by the global nodal domains of the meridional solution on $\Omega$. The positive-radius meridian and the rotated domain give the same number of these domains. Paths within one sign through the axis can be moved off it locally, since a nonzero axis point is interior to that sign. Projection of positive-radius paths then gives the assertion.

The labels form a noncrossing partition. Indeed two rays of one label can be connected in that open domain by a simple arc. Truncate the arc at consecutive intersections with the two rays so the part joining them is disjoint from their initial segments except at the endpoints. Together with the segments up to the crossing this gives a Jordan curve. Rays with a different common label interlaced with those two would have to connect across that curve, which is impossible. The argument can use polygonal arcs in general position and rays cut to their constant-sign lengths.

A linearly ordered list of $k$ such alternating labels with no crossings has at least $(k+1)/2$ distinct labels. Induct on $k$: if the first label occurs $j$ times, the $j-1$ intervening nonempty blocks and the suffix cannot repeat one another's labels. Apply the bound to the nonempty blocks and include the first label. Thus there are at least $(L/2+1)/2$ nodal domains. Their separate zero extensions give independent trials of Rayleigh quotient one with disjoint supports. For example the positive restriction on a domain is approximated in $H^1$ by cutting off below level $\sigma>0$ there and taking $\sigma\downarrow0$. Testing the equation gives the energy identity for the restriction. The same applies to negative domains. By the box bound just proved, $L$ is uniformly bounded.

## 4. The remaining resonance

Suppose, along $\delta\downarrow0$, there are order-zero angular common modes with $L\ge6$. By §3 pass to a fixed $L$. The graph jets of $g_*$ converge to those of the positive-slope germ $x=g_\infty(t)$ defined by
\[
                           t^2\cos x-x\sin x=0.                  \tag{D6}
\]
Indeed start with the known order-one angular solution used after (D4). Its normalized plane jets tend to $t^2$, and (D1) for this solution has potential tending with all fixed jets to one. Applying the even recurrence gives the limiting Cauchy solution $t^2\cos x-x\sin x$. The coefficient of $x^2$ is $-1$ at the origin after normalization, so implicit solution for $x^2$ and the signed square root preserve convergence of all fixed graph jets. The germ is odd by (D6).

For the purported order-zero angular solutions normalize each leading form as in (D2). The next three plane coefficients, at degrees $L+j$ with $j=1,2,3$, are successively determined by the zero trace. Indeed their multipliers are
\[
           \Re(1+i)^{L+j}=2^{(L+j)/2}\cos((L+j)\pi/4)\ne0.
\]
All other terms at that degree come from lower data by (D1). At $j=4$ the multiplier vanishes and the remaining compatibility identity has a limit, since the preceding solves and every fixed coefficient are continuous in the potential and graph jets. In particular a possibly unbounded free coefficient at degree $L+4$ cannot affect it.

Compute that limiting identity in polar coordinates $t+ix=\rho e^{i\theta}$. On the limiting sheet
\[
                 \theta=\pi/4+\gamma\rho^2+\eta\rho^4+O(\rho^6),
                 \qquad \gamma=-1/24\ne0 ,
\]
by the cubic term in (D6). The limiting even Helmholtz jets through degree $L+4$ are linear combinations with coefficients $b_j$ of
\[
       \rho^j\cos(j\theta)
       \left[1-\rho^2/(4(j+1))+\rho^4/(32(j+1)(j+2))\right],
                    \quad L\le j\le L+4 ,
\]
truncated to that degree. This follows by applying the polar Laplacian and successively choosing the free harmonic term. Take $b_L=1$. Substitution gives $b_{L+1}=b_{L+3}=0$ and $b_{L+2}=-L\gamma$. At degree $L+4$, dividing by $L\sin(L\pi/4)$, we obtain
\[
               -\eta+\gamma/(4(L+1))-\gamma/(4(L+3))=0 .
\]
Thus $\eta/\gamma=1/(2(L+1)(L+3))$. But the actual limiting solution (D6) satisfies this same identity at $L=2$, giving $1/30$. No $L\ge6$ can meet it. This excludes the remaining angular order zero and proves part 1.

## 5. The broken symmetry

At the perturbed body the $J$-even subspace of $\mathcal V$ has dimension at most one for all small $|\epsilon|$. Otherwise pull two orthonormal modes back by the smooth simultaneous diffeomorphisms of the companion proof. Their bounded $H^1$ energies and compactness give two orthonormal limiting Dirichlet modes at one in the original $Q$. Parity and the evenness on $H$ pass to the limit, for example on every compact subdomain using local convergence and the convergence of the maps. This contradicts part 1. The explicit $U_\epsilon$ realizes dimension one.

We show that the other direction disappears already on $H$. At $\epsilon=0$ the full $J$-odd eigenspace at one on $H$ is simple, spanned by $W_2=y\Phi$. Indeed the half with $y>0$ has first Dirichlet mode given by this positive function. If a sequence of perturbed $J$-odd modes at one existed as $\epsilon\to0$ with $\epsilon\ne0$, a necessary identity for the wall velocity $V_n$ outward from $H$ would be
\[
                      \int_{\partial H} (\partial_n W_2)^2 V_n=0 .
                                                                    \tag{D7}
\]
To justify this without differentiating a corner eigenfunction, normalize in $L^2$, pull back and pass to the limit, obtaining a nonzero multiple of $W_2$ by simplicity. Let $a_\epsilon$ be the pulled-back gradient form minus the mass form. Test both equations with the opposite mode and subtract. Dividing by $\epsilon$ gives $\dot a_0(W_2,W_2)=0$ since the forms vary differentiably in norm and there is weak $H^1$ convergence. For an ambient velocity $V$ this derivative is
\[
       \int_H (\operatorname{div}V)(|\nabla W_2|^2-W_2^2)
            -2\nabla W_2\cdot (DV)\nabla W_2 .
\]
The integrand is the divergence of
$V(|\nabla W_2|^2-W_2^2)-2(V\cdot\nabla W_2)\nabla W_2$ by the equation. Smoothness of $W_2$ and the Lipschitz walls give (D7) with no edge term.

The same identity with $W_1=z\Phi$ in place of $W_2$ **does** hold, since the modes $U_\epsilon$ are exact for all $\epsilon$. Put $\dot\Phi=\partial_\epsilon\Phi_\epsilon|_0$. On the open hidden walls,
\[
                          V_n=-\dot\Phi/\partial_n\Phi
\]
by the defining function. There are only two angular orders in $\dot U=z\dot\Phi$, namely one and three, because its data are $\delta z^3(s-a)^2(s-b)^2$. Write
\[
        \dot\Phi=A(x,r)+B(x,r)\cos(2\phi),\qquad
             v=rB/2,\qquad w=r\Phi .
\]
Indeed $\cos(3\phi)/\cos\phi=2\cos(2\phi)-1$, so $v$ is exactly the order-three cosine coefficient of $\dot U$. Subtracting the zero $W_1$ integral from the left side of (D7) and integrating in angle gives
\[
 \begin{split}
 \int_{\partial H} (\partial_n W_2)^2 V_n
      &=\pi\int_{\partial\Omega} r^3 B\,\partial_n\Phi\,d\ell\\
      &=2\pi\int_{\partial\Omega} r v\,\partial_n w\,d\ell
       =-16\pi\int_\Omega \frac{wv}{r}\,dr\,dx .                   \tag{D8}
 \end{split}
\]
Here $d\ell$ is meridian length and the axis contributes zero. The last equality is Green's formula in measure $r\,dr\,dx$ for angular orders one and three, whose potentials differ by $-8/r^2$. One can first truncate at small $r$ since $w=O(r)$ and $v=O(r^3)$ there.

Finally the exact Cauchy evolution gives
\[
 v=\frac{\delta r^3}{4}
 \cos(x\sqrt{1+\delta D_3})[(s-a)^2(s-b)^2],
 \qquad D_3=4s\partial_s^2+16\partial_s .
\]
Set $u=\sqrt{\delta}\,r$. Then as $\delta\downarrow0$,
\[
 \delta\int_\Omega \frac{wv}{r}\,dr\,dx
  \longrightarrow
  \frac14\int_0^{\sqrt a}\int_{-\pi/2}^{\pi/2}
          u^3 F_0(u^2)(u^2-a)^2(u^2-b)^2\cos^2 x\,dx\,du>0 .
\]
Indeed the polynomial evolutions are uniformly bounded in their rescaled factors on this fixed enlarged rectangle by (D5), and the height tends to $\pi/2$ at every $u<\sqrt a$. Positivity follows from the strict sign of $F_0$ inside. Choose the small fixed $\delta$ also to retain this sign in (D8). This contradicts (D7), ruling out even a sequence of $J$-odd eigenfunctions on $H$ at one for nonzero $\epsilon\to0$.

The perturbed domains are $J$ symmetric, so this and the $J$-even bound give part 2. The same compactness argument for two orthonormal extensions, now at any one fixed perturbed member and with no $J$-parity assumption, gives the stated neighborhood upper bound. In particular no small paired smooth changes of the free exterior face or the aperture can restore two independent zero-derivative phases there. This last assertion concerns exact common restrictions. It does not remove the possibility of nonzero aperture derivative for an unrelated family.
