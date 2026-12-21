# Both signs must pay the same large moments

We stay with one true total, one fixed real projection and the second comparison across the plane $u=0$ of cost2-normal. The construction below removes the ordering hypothesis and treats pressure of any finite order. For a simple pressure slope the conclusion is purely geometric.

## 1. The quantities

In orthonormal coordinates $(a,u,s)$ about a point $P$ suppose the fluid locally is $a>H(u,s)$, where $H$ has zero Taylor jet. Write $Y=(u,s)$, $r=|Y|$ on the tangent plane,
$$
 V=\Re(\eta U_A),\quad R(a,u,s)=(a,-u,s),\quad W=V+V\circ R .
$$
Assume
$$
       V(a,0,s)=0\qquad\text{as a formal series at }P.           \tag{B1}
$$
Thus $W$ is flat, by parity and the Helmholtz recursion in $u$. This is a necessary condition for the mirror rows (9) when $M$ interchanges $a,u$: those rows give equality of the reflected formal fields by the same recursion with respect to the normal to the original mirror, and the Dirichlet trace imposes zero formal restriction to $a=0$. It is also necessary in an arbitrary equal-data orthogonal crossing with the other wall tangent to $u=0$ to infinite order, by taking limits of the equality of derivatives from the unbounded common fluid. Even without either application we can work directly with (B1).

Use a smooth extension for jets and estimates only, writing
$$
 V(a,Y)=(a-H(Y))Q(a,Y),\quad
 Q(a,Y)=\int_0^1 V_a(H(Y)+v(a-H(Y)),Y)\,dv .
$$
Set
$$
 H_e=\frac{H(u,s)+H(-u,s)}2,\quad D=\frac{H(u,s)-H(-u,s)}2,
 \quad q(Y)=V_a(H(Y),Y),\quad
 q_o(Y)=\frac{q(u,s)-q(-u,s)}2 .
$$
The quantity $q$ is a true wall derivative, the normal pressure divided by the factor $\sqrt{1+|\nabla H|^2}$, by the trace condition. Its formal series is nonzero by boundary finite order (cost2-normal §3) and odd in $u$ by (B1), the equation and flatness of $H$. The same nonzero series belongs to $q_o$. Define the signed scalar
$$
          L(Y)=D(Y)q_o(Y),\qquad
          B_n=\int_{0<r<r_*} r^{-n}|L(Y)|\,\frac{dr}{r}\,d\theta,
               \qquad Y=r(\cos\theta,\sin\theta).                 \tag{B2}
$$
The radius $r_*>0$ is any sufficiently small fixed number. Write $B_n^\pm$ for the corresponding positive and negative masses. Flatness ensures finiteness for each $n$. Neither $W$ nor $L$ can vanish identically near the point on the relevant side. Indeed vanishing of $W$ on a local open comparison gives the contradiction of cost2-normal §§3–5 on that comparison component. If $L=0$ near zero, $D=0$ there since some derivative of $q_o$ is bounded away from zero and its zero set therefore has empty interior. Now $W$ has zero trace on the actual common wall there and is flat, which contradicts boundary finite order unless it vanishes locally, already excluded. Thus $B_n>0$ and $B_n^{1/n}\to\infty$ by testing any sufficiently small fixed annulus of positive mass and then shrinking the chosen annulus.

We prove the necessary conditions
$$
     \sum_{n=1}^\infty B_n^{-1/n}<\infty,\qquad
     \frac{B_n^+}{B_n}\longrightarrow\frac12,\qquad
     \frac{B_n^-}{B_n}\longrightarrow\frac12                    \tag{B3}
$$
where the **two limits** are through positive odd $n$. In fact for every $J>0$, uniformly for $|m|\le n-1$ with $m\equiv n-1\bmod2$,
$$
  \left|\int_{0<r<r_*} r^{-n} S_n(kr)e^{im\theta} L(Y)
                                      \,\frac{dr}{r}\,d\theta\right|
                            \le C_J n^{-J} B_n .                 \tag{B4}
$$
Here $S_n$ is the exact radial factor of signed.md. The estimate includes even $n$ with the corresponding odd angular frequencies. If $q_u(P)\ne0$, then $q_o/u$ is smooth of strict sign near $P$. For (B3), including the series, $L$ can then be replaced by $uD$, involving only the tilted wall on one body. For the stronger (B4) the actual $q_o$ is retained. We will deduce also
$$
                      \sum_{n=1}^\infty (B_n^\pm)^{-1/n}<\infty
                                                               \tag{B5}
$$
separately, including for $uD$ in the slope case.

## 2. A smooth comparison region

All uses of $W$ below as a solution are inside the common fluid of $A,RA$. We replace its local lower endpoint $H_e+|D|$ by $h=H_e+E$ with a smooth nonnegative even-in-$u$ function satisfying
$$
 |D(Y)|\le E(Y)\le C\sup_{|Y'-Y|\le C r^6}|D(Y')|,\qquad
                    E \text{ flat at zero}.                    \tag{B6}
$$
Here and below local radii may be reduced. One construction uses a dyadic radial partition on annuli of size $2^{-j}$, refined by a translated lattice partition at spacing $2^{-6j}$. Use a smooth nonnegative partition built by normalizing bumps on enlarged lattice squares, tensoring the one-dimensional translates; multiply by the radial partition. For each piece take the supremum of $|D|$ on its closed support and form the partition average. The overlap is bounded, all fixed derivatives of the partition at a point are bounded by fixed inverse powers of $r$, and the sampled values are flat at zero. This proves smoothness after assigning zero jets. Taking the even part preserves (B6). In particular every fixed derivative of the new graph is flat at zero. The region $a>h$ is contained in the true comparison; the graph need not belong to a physical material.

Use $w=-W/2$ in the notation of signed.md, $X=(h(Y),Y)$, and $g(Y)=w(X)$. The latter denotes the same trace when pulled to the equator. Let
$$
 I_L(Y)=\int_{|Y'-Y|<r^4}|L(Y')|\,dY',\qquad
 I_W(X)=\int_{|X'-X|<r^4,\ a'>h(Y')} |W(X')|\,dX'.
$$
Both are flat in the sense of bounds of all positive powers. For any $M>0$ we have
$$
                  |g(Y)-L(Y)|
                          \le C_M r^M (I_L(Y)+I_W(X)).           \tag{B7}
$$

First, for every $Y'$ within $C r^6$ of $Y$ one has
$$
                  |D(Y')|\le C I_L(Y)^{2/3}.                    \tag{B8}
$$
To justify it even at pressure zeros of high order, let $j$ be the finite vanishing order of $q_o$ at zero. Some directional derivative of order $j$ is bounded away from zero near zero. On a disk of radius $\rho<r^4/2$ centered at $Y'$, with $\rho$ small, the subset where $|q_o|<c_0\rho^j$ has area at most half that of the disk if $c_0$ is sufficiently small. Indeed on each line parallel to that direction its length is at most $C c_0^{1/j}\rho$, since $j+1$ suitably separated points of small value would contradict the derivative bound by divided differences. More explicitly from a set of length $l$ one can select $j+1$ points with mutual separation $\ge l/(4(j+1))$ by successive deletion, and the divided difference has size at most $C_j c_0\rho^j/l^j$. Integrate the bound on slices. (For $j=0$ no exceptional set is needed.)

On the remaining set a Taylor polynomial for $D$ of degree $p-1$ at $Y'$ has central value bounded by $C_p$ times its average absolute size there. This is uniform over subsets of relative area at least $1/2$: on rescaling to the unit disk, normalized polynomials with coefficient norm one form a compact set and a nonzero limiting polynomial has zero set of area zero, by slicing. The Taylor remainder is at most $C_p\rho^p$. Hence
$$
         |D(Y')|\le C_p\big(\rho^{-2-j} I_L(Y)+\rho^p\big).
$$
Take $p\ge2(2+j)$, $\rho=I_L(Y)^{1/(p+2+j)}$ when positive, allowed by flatness, or let $\rho$ decrease to zero if the integral is zero. This proves (B8).

Similarly $|W_a(X)|\le C I_W(X)^{2/3}$. In an interior cone at $X$ of radius $\rho<r^4/2$ use the Taylor expansion of the ambient extension to degree eleven, obtaining the bound $C(\rho^{-4} I_W+\rho^{11})$ by scaling polynomial coefficients. Take $\rho=I_W^{1/15}$ or pass to the limit in the zero case. No equation for an extension below the graph is used.

By direct expansion at the midheight,
$$
   -W(H_e(Y),Y)/2
        =D(Y)\frac{Q(H_e(Y),u,s)-Q(H_e(Y),-u,s)}2
        =L(Y)+O(|D(Y)|^2).
$$
Moving up to $h$ changes this by at most $C(E|W_a(X)|+E^2)$ by Taylor expansion from the upper endpoint. Thus the total error is at most $C(I_L^{4/3}+I_W^{4/3})$, proving (B7). This quadratic estimate is the reason for using a common smooth majorant and the actual odd pressure, instead of imposing a sign on the trace at the folded graph.

## 3. The estimate with arbitrary equatorial harmonics

We use the cylinder (S2), the cutoff $\chi$, $T=(\log n)/2$, $\tau=n-1/2$ and the sum-space estimate of (S3)–(S4) in signed.md. Here $n$ may be either parity since only the half-integral inverse has so far been used. For clarity write
$$
 Z=e^{\tau t}\chi v,\quad Z_n=\|Z\|_{2+4/3},\quad
 A_n=C_0^n n^{n/2},\qquad
          G_n=\int_{\partial\mathcal C} e^{nt}\chi |g| .
$$
Then $Z_n\le C n^3(G_n+A_n)$ from the same Green pairing with absolute values. We can enlarge $C_0$ finitely many times in each estimate, always independently of $n$.

For each $J>0$ equation (B7) gives
$$
 \int_{\partial\mathcal C}e^{nt}\chi |g-L|
                  \le A_n+C_J n^{-J}(B_n+Z_n).                 \tag{B9}
$$
On $T\le t\le T+2$ use boundedness and enlarge $C_0$. For $t\ge T+2$ and $r=e^{-t}$, the flat coordinate change and its inverse are Lipschitz. Radii in either local integral in (B7) have $|t'-t|\le C r^3$, and $\chi(t')=1$. Since $n\le r^{-2}$ here, the weights at those radii have bounded ratios. Area in $I_L$ is $r'^2\,dt'\,d\theta'$ and volume in $I_W$ is $r'^3\,dt'\,d\theta'$ in the flattened variables, using the respective angular measures. Thus
$$
         I_L(Y)\le C r^{2+n} B_n,\qquad
         I_W(X)\le C r^{3+\tau} Z_n .
$$
For the second bound use Hölder on a cylinder slab of uniformly bounded measure in each part of the sum space. Now (B9) follows by taking $M$ in (B7) large enough and integrating $r^{M+2}$ and $r^{M+3-1/2}$ in $t$. In particular
$$
             Z_n\le C n^3(B_n+A_n),\qquad G_n\le C(B_n+A_n)     \tag{B10}
$$
by absorption. The integral of $r^{-n}|L|$ omitted by $\chi$ costs at most $A_n$, since $r\ge e^{-T-1}$ there and $L$ is integrable with $dr/r$.

For $|m|\le n-1$, $m\equiv n-1\bmod2$, choose the degree $n$ spherical harmonic $Y_{nm}$ vanishing at the equator and with inward derivative $e^{im\theta}$ there. It has a polynomial bound in $n$ in $C^2$, uniformly in the indicated $m$. One verification uses unit $L^2(S^2)$ harmonics with polar axis $b$, $\ell=|m|$, $i=(n+\ell-1)/2,\ j=(n-\ell-1)/2$. From the associated Legendre formula the squared modulus of the equatorial derivative is
$$
   \frac{2n+1}{4\pi}\frac{(n-\ell)!}{(n+\ell)!}
         \left(\frac{(n+\ell)!!}{(n-\ell-1)!!}\right)^2
   =\frac{2n+1}{4\pi}
          \frac{(2i+1)!}{4^i(i!)^2}\frac{(2j+1)!}{4^j(j!)^2}.
$$
The derivative follows also by extracting the linear term from Rodrigues' formula. Each last factor is at least one by the central binomial lower bound. Normalization by this derivative and the ordinary spherical Sobolev bound $\|Y\|_{C^2}\le C\|(1-\Delta_{S^2})^2Y\|_2$ prove the claim.

Test with $e^{nt} S_n(k e^{-t})Y_{nm}$ just as in (S5). The interior equation for the unperturbed adjoint is exact. On the boundary the normal-normal matrix entry differs from one by $O_M(e^{-Mt})$ for **every** $M$ because $h$ is smooth flat. The same bound holds for the matrix perturbation in $W^{1,\infty}$ on slabs. The boundary error is at most $C_M e^{-MT}G_n$ and the volume error at most $C_M n^6 e^{-(M-1/2)T} Z_n$ by the argument of (S5). There is a cutoff term at most $A_n$. Replace the trace by $L$ using (B9) and the uniform bound for $S_n$, and include the omitted integral outside the cutoff. For every $J$ we obtain
$$
 \left|\int_{0<r<r_*} r^{-n} S_n(kr)e^{im\theta} L(Y)
                                      \frac{dr}{r}\,d\theta\right|
                \le C_J n^{-J} B_n + C_J^n n^{n/2}.              \tag{B11}
$$
No estimate of the sign of $W$ on the envelope, or continuation of the physical solution into the material, was used.

## 4. The necessary moment growth

We prove that divergence of $\sum B_n^{-1/n}$ would force $W$ to vanish. Choose $C_0$ large enough in (B10), fix that choice, and set
$$
       M_n=B_n+C_0^n n^{n/2}\quad(n\ge1),\qquad M_0=B_0+1.
$$
This is log-convex by Hölder, convexity of $x\log x$ with value zero at zero and the two-term Hölder inequality. Both $B_n/B_0$ and $M_n/M_0$ have nondecreasing $n$th roots and are positive. If $\sum B_n^{-1/n}$ diverges then so does $\sum M_n^{-1/n}$. Indeed the second sequence of reciprocals is comparable to the minimum of $(B_n/B_0)^{-1/n}$ and $n^{-1/2}$. By dyadic condensation for nonincreasing sequences the condensed series for the minimum still diverges: at every dyadic index where the second term is chosen the condensed term is $\ge1$, or eventually only the first is chosen.

Put $\lambda_n=M_n/M_{n-1}$, nondecreasing and tending to infinity, and
$$
             T_*(s)=\sup_{n\ge0}\frac{M_0 s^n}{M_n}.
$$
Then
$$
 \int_1^\infty \frac{\log T_*(s)}{s^2}\,ds=\infty               \tag{B12}
$$
under this divergence hypothesis. In fact the logarithm is $\sum_{n\ge1}\log^+(s/\lambda_n)$, and each $\lambda_n\ge1$ contributes $1/\lambda_n$ to the integral. To see that $\sum 1/\lambda_n$ diverges, put $a_i=1/\lambda_i$. The geometric mean $(\prod_{i\le n}a_i)^{1/n}$ is bounded by $C n^{-2}\sum_{i\le n} i a_i$ by arithmetic-geometric means applied to $i a_i$ and $(n!)^{1/n}\ge n/e$. Summing proves the implication.

Consider now the actual homogeneous $w$ in the region above the smooth graph $h$. On the set of points in a small physical ball of radius $C_2\rho$ at the origin and with clearance at least $c_2\rho^2$ from $a=h(Y)$, any fixed Cartesian derivative $w_\gamma$ satisfies
$$
             |w_\gamma|\le
          C_\gamma \rho^{-N_\gamma}/T_*(c_3/\rho)               \tag{B13}
$$
for some $c_3>0$. Here $C_2,c_2$ are fixed; we give details because the restriction $T=(\log n)/2$ in (B10) cannot be dropped. For $n\le c_4/\rho^2$ choose $c_4$ small so that the flattened radius in this ball and in smaller balls of radius $c_2\rho^2/2$ centered at the points is at most $e^{-T-1}$. From (B10), the integral of $|w|$ there is at most $C n^3 M_n (C_5\rho)^{\tau+3}$, by integrating the factor $e^{-(\tau+3)t}$ against $Z$ on a half-cylinder and using Hölder in each summand. Interior derivative estimates on the smaller balls cost fixed powers of $\rho^{-1}$. Thus
$$
        |w_\gamma|\le C_\gamma \rho^{-N_\gamma} M_n(C_6\rho)^n .
$$
This holds also for the finitely many low indices by smoothness or flatness after adjustment. For $n>c_4/\rho^2$ we have $M_n(C_6\rho)^n\ge1$ on increasing $C_6$ once, so that the bound still holds by local boundedness of the fixed derivatives. Taking the infimum proves (B13).

We include the normal-complexification argument for arbitrary $T_*$. For $z=x+iy$ with $\Re(1/z)>D_0$ and $\rho=|z|$, one has $x>D_0\rho^2$. All points $(x,Y)$ with $|Y|\le 2\rho$ have the clearance in (B13) for large $D_0$, since $h=O(|Y|^2)$. To evaluate $w_\gamma$ at complex normal coordinate $z$ and $Y=0$, solve
$$
        T_{yy}=(\Delta_Y+k^2)T,\qquad
        T|_{y=0}=w_\gamma(x,Y),\qquad
        T_y|_{y=0}=i\partial_x w_\gamma(x,Y).
$$
Use smooth cutoffs in $Y$ supported within that disk and one on $|Y|\le 3\rho/2$. Fix the cutoff at the center of a small parameter neighborhood and change it on passing to another neighborhood. The values at the desired points are independent of these choices by speed-one domain of dependence. Explicitly, the energy density $(|T_y|^2+|\nabla_Y T|^2+|T|^2)/2$ has flux $\Re(\bar T_y\nabla_Y T)$ of modulus at most the density, and the remaining term in the energy derivative is bounded by $C_k$ times the density. Integrating on shrinking disks and applying Gronwall proves dependence, for either sign of $y$. Existence for smooth cutoff data follows by Fourier transformation in $Y$. Applying the energy estimate on the full space also to derivatives through order two and using $H^2(\mathbb R^2)\subset C^0$, the value at $Y=0$ satisfies (B13) with a possibly larger fixed polynomial loss, accounting for the cutoff derivatives and using the bound for finitely many real derivatives. The solution $T_y-iT_x$ has both initial data zero on the inner disk by the Helmholtz equation. Thus the constructed value is holomorphic in $z$ and agrees on the positive real normal with $w_\gamma$. This step proves the needed bound on a **whole** complex domain; an estimate only on the positive real axis at the logarithmic endpoint would be insufficient.

Compose with $z=(D_0+\xi)^{-1}$ on the right half-plane. The resulting holomorphic function is bounded as $T_*$ dominates each power at infinity. If nonzero, select a nonzero reading $\xi_0>0$ and map the disk via $\xi=\xi_0(1+\zeta)/(1-\zeta)$. After normalization Jensen bounds the means of its nonnegative negative logarithm on all concentric circles by the value at zero. By (B13), on passage to the boundary at small nonzero angle $\theta$ the liminf is at least
$$
       \log T_*(c_7/|\theta|)-C_\gamma(1+|\log|\theta||).
$$
Its integral diverges by (B12), contrary to Fatou's lemma. Therefore all fixed derivatives vanish on the same open real normal segment (or propagate along it by analyticity). This forces $W=0$ in an open comparison, already excluded. The first assertion of (B3) follows.

## 5. Recovery of the two one-sided bounds

By positivity and log-convexity, $(B_n/B_0)^{-1/n}$ is nonincreasing and summable, hence $n B_n^{-1/n}\to0$. Consequently $C_J^n n^{n/2}$ in (B11) is negligible compared with $n^{-J}B_n$ for each $J$, giving (B4). For $m=0$ and odd $n$, the difference made by replacing $S_n(kr)$ by one is $o(B_n)$, since $S_n(kr)-1=O(r^2)$ uniformly on small disks and the normalized positive measures $r^{-n}|L|\,dr\,d\theta/(r B_n)$ concentrate at zero. More precisely outside $r<n^{-1/2}$ the integral costs at most $n^{n/2}B_0$ and inside it the relative error is $O(1/n)$. Thus $(B_n^+-B_n^-)/B_n\to0$, proving (B3). In particular both signs occur in every punctured disk. For each sign the series of the reciprocal roots through odd indices is finite. Apply the same nonincreasing-root property to $B_n^\pm/B_0^\pm$ to fill in even indices. This proves (B5).

If $q_u(P)\ne0$, then $q_o(Y)=u(c+O(r))$, $c\ne0$. Concentration at zero, and the fact that changing the sign of $c$ merely interchanges the two signs, give all the stated transfers to the geometric quantity $uD$. In particular neither sign separately can be bounded by
$$
                 C\exp[-c_1/(r\log(e+1/r))]                     \tag{B14}
$$
on the punctured disk, for any $c_1>0$. Indeed, with such a bound its $n$th moment would be at most $[C'(n+1)\log(e+n)]^{n+1}$, by setting $x=1/r$, absorbing $x^{n+1}$ into the exponential and integrating the remaining $x^{-2}dx$. For the supremum put $v=x/\log(e+x)$, so $x\le C v\log(e+v)$ at large $x$. For $v\le n+1$ the claim follows without the exponential, and at $v=(n+1)t,\ t\ge1$, use $\log(e+(n+1)t)\le t\log(e+n+1)$ and boundedness of $t^2 e^{-c_1t}$. This contradicts (B5). The same reasoning applies to $L^\pm$ for every pressure order.

The criterion applies also to the actual constructions of this round with fixed pressure slope, even when the extra arc reading proves nonmatching. For them the condition responsible for (B1) is the full set of formal real rows. The result is therefore an unavoidable cost already at that earlier step. It cannot be used to infer either equality of the far fields or nonexistence merely from the two signs being present.
