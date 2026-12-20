# Exact zero pairings on an invertible graph

HM author proof and countertest. This concerns the compressed vertical derivative operator of the transpose of (O2), for **real legal graph geometry and the actual outgoing map**. The traces used to test that operator are auxiliary functions. They are not the pressure of the incident plane. In particular no physical match follows from the zero pairings below.

## 1. Statement

Use the disk $D$, the smooth lower face $f$ on $\bar D$, its zero extension $h$ and the lower domain $L_f=\{x<h(u)\}$, $u=(y,z)$, of oblique.md. Put $b=\nabla f$, $A=1+|b|^2$ in $D$. Give the trace $G\in C_c^\infty(D;\mathbb C)$ on that graph and zero Dirichlet trace on the exterior plane. Let $Y[G]$ be the outgoing Helmholtz solution in $L_f$ and define
$$
        Q_k(H,G)=\int_D \bar H\, A\,Y[G]_x(f(u),u)\,du .            \tag{M1}
$$
The $x$ derivative is taken before restriction. The exterior-plane condition allows odd extension at the free end. This is the compressed operator of the bilinear transpose, since the conormal in $du$ plus $b\cdot\nabla G$ is exactly $A Y[G]_x$.

Fix any positive real frequency $k_*$ and any positive integer $m$. There exists one legal, smooth $J$-symmetric interval material and its mirror with two disjoint transverse circular crossings, a right angle at the outer crossing and a bounded common fluid component between them, such that the following hold throughout a complex neighborhood of $k_*$, in particular at nearby upper half-plane frequencies.

* The outgoing oblique graph problem (O2) is invertible.
* There is an $m$-dimensional complex subspace of smooth compactly supported $J$-even graph traces on which **all** entries of (M1) vanish. The subspace can depend on the frequency.

Thus even an exact zero $m$-by-$m$ compression can coexist with absence of the pole. A coercive sign obtained by constant phase rotation of (M1) cannot exclude poles on all such graphs. By taking $m$ large, one can also impose any smaller finite number of complex linear conditions on a nonzero trace with zero self-pairing. This says nothing about an identity using the full pointwise equation $Y_x=0$, or additional tests that depend on the solution of that equation.

## 2. A uniform Dirichlet estimate on a fixed-slope graph

First work at $k=1$. On graphs with $\max|\nabla f|\le L$ and the stated right-angle outer crossing, let $Y$ be an outgoing solution with smooth data on each face. We need the estimate
$$
 \|\partial_\nu Y\|_{L^2(\partial L_f)}
       \le C_L\left(\|Y\|_{L^2(\partial L_f)}
                   +\|\nabla_T Y\|_{L^2(\partial L_f)}\right)         \tag{M2}
$$
for two types of solutions and their differences. One has compact smooth Dirichlet trace on $D$, zero in a neighborhood of the rim and on the exterior plane. The other is a smooth downward wave packet defined below. Use the outward normal $\nu$ from $L_f$. The constant in (M2) is independent of the size of $D$.

For the compact data, existence and uniqueness follow by the argument in oblique-edge.md §1, using zero Dirichlet data for the unknown after a smooth lifting, the odd instead of even hemisphere condition and the Dirichlet energy space. The same argument gives a bounded inverse on the dual space for compact interior loads on each **fixed** graph. At the outer rim the zero-data solution is locally $H^2$ by the strip calculation (E2) with Dirichlet at both ends of the angle $3\pi/4$. Its angular exponents are $4n/3$, $n\ge1$, all greater than one, so no low power remains. This suffices to integrate a divergence identity through the rim. The packet has classical traces there.

The vector field
$$
       2\Re(\overline{Y_x}\,\nabla Y)+e_x(|Y|^2-|\nabla Y|^2)
                                      +2\Im(\bar Y\nabla Y)
$$
has zero divergence. Its large hemispherical flux has nonnegative limit, since the leading density for a radiating field is $2(1+\omega_x)|Y|^2$ with an integrable remainder of vanishing surface integral. On the graph or exterior plane the normal component is
$$
 \nu_x|\partial_\nu Y|^2+
 2\Re\big(\overline{e_x\cdot\nabla_TY}\,\partial_\nu Y\big)
  +\nu_x(|Y|^2-|\nabla_TY|^2)+2\Im(\bar Y\,\partial_\nu Y).
$$
Here $\nu_x\ge(1+L^2)^{-1/2}$. Absorbing the mixed terms gives (M2). The divergence identity on bounded pieces follows directly by $H^2$ approximation or by the $W^{1,1}$ divergence theorem for this quadratic vector field. The radiation expansion is uniform on the closed lower hemisphere for both types, and the plane trace of the packet decays rapidly.

## 3. A packet giving a negative real part

Choose a real nonnegative nonzero smooth radial function $\gamma(\xi)$ with compact support in $|\xi|<1/2$ in two dimensions. Write $\beta(\xi)=\sqrt{1-|\xi|^2}$. Use
$$
       W(x,u)=\int \gamma(\xi)e^{i(\xi\cdot u-\beta(\xi)x)}\,d\xi.
$$
At bounded $x$ it and its derivatives decay faster than any power of $|u|$. It is outgoing on the **lower** hemisphere. Indeed it is a smooth sphere superposition with density supported in the open lower cap. For $X=r\omega$, $\omega_x\le0$, average the density on the circles $\omega\cdot\theta=s$, using $d\theta=ds\,d\alpha$ on the sphere. The averaged density is smooth through $s=\pm1$ by Taylor expansion in transverse coordinates with odd powers integrating to zero. Its bounds are uniform by compactness and local smooth frames. It vanishes near $s=-1$. Two integrations by parts against $e^{irs}$ give the outgoing $r^{-1}$ term and an $O(r^{-2})$ remainder. The same reasoning for derivatives multiplies the leading term by $i\omega_j$. This argument applies to each fixed translate in $u$.

For a smooth compact graph $x=t a(u)$ on the entire plane, put
$$
 q(t)=\int_{\mathbb R^2}(1+t^2|\nabla a|^2)
                   \overline{W(t a,u)}\,W_x(t a,u)\,du.
$$
By Parseval, $q(0)$ is purely imaginary with negative imaginary part. At zero the derivative of its real part equals
$$
       \int a(u)\left(
        |W_x(0,u)|^2+\Re\big[\overline{W(0,u)}\,W_{xx}(0,u)\big]\right)du .
$$
At the origin the bracket is
$$
       \left(\int\beta\gamma\right)^2
                     -\left(\int\gamma\right)\left(\int\beta^2\gamma\right)<0
$$
by strict Cauchy–Schwarz. Choose nonnegative radial smooth $a$ supported sufficiently near the origin and positive on a smaller disk. Fix $t>0$ small so that
$$
                         q=q(t)=-a_0+i c,\qquad a_0>0.               \tag{M3}
$$
Choose a large positive number $B$ with $B>|c|/a_0+1$.

## 4. One finite material supporting these tests

For large $R$ take $D=\{r=|u|<R\}$. Pick $3m$ centers on the $z$ axis by scaling $3m$ distinct points of $|u|<1/2$ by $R$. Their mutual separations and distances to the rim tend to infinity. Use the first $m$ for low packets and the other two groups for local oscillatory tests.

Away from a fixed-width annulus at the outer rim, start the lower face with height $R^{-1}$. At each low center add the translate of $t a$. At each of the remaining centers add a nonnegative smooth compactly supported bump equal in a small patch to a positive affine function of slope $B e_z$. Such a bump can be made by multiplying $C+Bz$ in local coordinates by a nonnegative radial cutoff supported where this affine function is positive. All choices are fixed as $R$ grows. The lower face is even in $y$.

Near the outer rim, with $s=r-R$, use $f=s(s+2)/2$ on $[-3,1/2]$, joining to the positive interior plateau by a smooth convex combination on $[-4,-3]$. Use the same polynomial a little further on the positive side. In particular $f<0$ precisely in $R-2<r<R$ and $f_r=1$ at $R$. On $\bar D$ the heights and slopes are bounded independently of $R$.

Here is an explicit completion outside $D$. Put $R_*=R+2$ and take the upper graph $g=C_R+\sqrt{R_*^2-r^2}$, where $C_R=R_*+C_0$ and $C_0$ exceeds all absolute heights used on the inner graph and the polynomial through $s=1$, by at least two. On $1/2<s<1$ smoothly join the polynomial by a convex combination to $C_R-\sqrt{R_*^2-r^2}$. Use this spherical lower graph for $s\ge1$. Thus the fold is a smooth part of a sphere, $f<g$ throughout the footprint and $g+f>0$. The material $f<x<g$ is a bounded connected open set with a connected embedded smooth complete wall, including the fold. The own exterior is connected because the two vertical free sides lead to the common outer region past the footprint. The mirror is distinct, with the same properties. The only intersections are the two transverse circles, and the central gap $|x|<f$, $r<R-2$ is a bounded common fluid component separated from the exterior by the annulus of overlap. The $J$ symmetry holds. There is no need for a common star center.

For each low center $u_j$ apply a smooth translated radial cutoff to the graph trace of $W_j(x,u)=W(x,u-u_j)$, equal to one up to radius $\eta R$ and zero beyond $2\eta R$. Choose $\eta>0$ so small that these disks are disjoint, avoid all other patches and lie well inside $D$. Denote the resulting compact graph traces by $G_j$ and their exact outgoing solutions by $Y_j$. The uncut traces of $W_j$ on the full lower boundary differ from those prescribed for $Y_j$ by $o(1)$ in face $H^1$, by rapid decay for bounded $x$ and the fixed slope bound. By (M2), $Y_{j,x}$ and $W_{j,x}$ differ in boundary $L^2$ by $o(1)$ as well. It follows that
$$
               \big(Q_1(G_i,G_j)\big)_{ij}\longrightarrow q I_m.
                                                                      \tag{M4}
$$
For diagonal entries translate to the packet center, use bounded slopes and rapid decay to dominate and pass to the limit $f\to t a$ on bounded sets there. For off-diagonal entries the two packet centers separate and the limiting pairing is zero by the same decay.

## 5. Two sets of high-frequency graph traces

Now fix one large finite $R$. On each of the remaining affine patches select a real $J$-even compact smooth cutoff $\chi$ of unit $L^2(du)$ norm. For the plus group put $\xi=e_z$, for the minus group $\xi=-e_z$. In that patch $b=B e_z$ and $A=1+B^2$. Write
$$
 G_N(u)=N^{-1/2}\chi(u)e^{iN\xi\cdot u},\qquad
 \alpha=\frac{1+i b\cdot\xi}{A}.
$$
These are oscillations in **test traces**. The Helmholtz frequency of every field is still one. With $s=x-f(u)\le0$ use the volume trial
$$
       Z_N=N^{-1/2}\chi(u)e^{iN\xi\cdot u}e^{N\alpha s}\theta(s)
$$
where $\theta$ is compactly supported and identically one near zero. Then
$$
         \|Z_N\|_{H^1}=O(1),\qquad
         \|(\Delta+1)Z_N\|_{L^2}=O(1).
$$
Indeed the order-two coefficient cancels by
$A\alpha^2-2i b\cdot\xi\,\alpha-|\xi|^2=0$, and $\Re\alpha>0$. Derivatives of the vertical cutoff cost only exponentially small errors. The residual has norm $O(N^{-1})$ in the dual of the energy space with zero trace. To see this, at fixed $s$ integrate by parts once along $\xi$ in $u$. The residual amplitude after removal of $e^{iN\xi\cdot u}$ and its horizontal derivatives at fixed $s$ have bounded $L^2$ norms. Thus
$$
                 \|Y[G_N]-Z_N\|_{H^1(\text{fixed truncation})}
                               = O(N^{-1})                          \tag{M5}
$$
by the bounded outgoing inverse for this fixed graph.

Pair two high traces by (M1). Write its conormal part, in the $du$ measure, by using the volume lift $Z_N$ of the test trace. Replacing the exact solution in the volume form by its trial costs $O(N^{-1})$ by (M5), and converting back to its classical conormal costs another $O(N^{-1})$ since the residual is bounded in $L^2$ and the lift is $O(N^{-1})$ in $L^2$. The tangential term $b\cdot\nabla G_N$ needs no correction. The patches are disjoint. Each diagonal entry for the trial is $A\alpha=1\pm iB$, so the high block tends to
$$
                  \operatorname{diag}\big((1+iB)I_m,(1-iB)I_m\big).
                                                                      \tag{M6}
$$
For a high test against a fixed low solution the pairing tends to zero by $L^2$ smallness of the test and local smoothness. For the reverse order take a fixed lift supported in the low patch, disjoint from the high trial. The volume pairing tends to zero by (M5) and the drift term vanishes. This proves the full block decoupling in the stated order of limits.

## 6. Exact cancellation without any pole

Let $M$ be the $3m$-by-$3m$ matrix of (M1) in the ordered list of traces. By (M4)–(M6) it can be brought as close as desired to
$$
                M_*=\operatorname{diag}(q I_m,(1+iB)I_m,(1-iB)I_m)
$$
by first choosing a finite large $R$, then a finite large $N$. For Hermitian matrices $P_+,P_-$ write $C=(I_m,P_+,P_-)^\top$ in block-column notation, with blocks $I_m,P_+,P_-$ from top to bottom. At $M_*$ the equation $C^*MC=0$ holds for $P_\pm=t_\pm I_m$ with
$$
                 t_+^2=\frac12(a_0-c/B),\qquad
                 t_-^2=\frac12(a_0+c/B),
                 \qquad t_\pm>0 .
$$
Its real derivative in the Hermitian increments is
$$
         (H_+,H_-)\mapsto
                2t_+(1+iB) H_+ + 2t_-(1-iB)H_- .
$$
This is an isomorphism onto all complex matrices by their decomposition into Hermitian and $i$ times Hermitian parts. The finite-dimensional implicit function theorem gives **exact** cancellation for every sufficiently close matrix $M$. The corresponding traces are independent since the low block is the identity and the patches are disjoint, with nonzero low traces for large $R$. We may fix one such $R,N$ with a strict open margin.

For this fixed graph the entries of $M$ depend continuously on the complex Helmholtz frequency near one. Indeed the compact-data Dirichlet problems use the analytic spherical form, invertible at one, and conormals in these pairings are obtained by fixed compact liftings. The same implicit argument still gives a zero compression throughout a neighborhood. By the discrete-pole result (O3), one can choose a positive real $k_0$ within that neighborhood at which the oblique problem is invertible. Invertibility persists on a smaller complex neighborhood of $k_0$.

Finally dilate the body and its mirror by $k_0/k_*$, with the corresponding dilation of all test traces. The frequency neighborhood scales by the inverse factor, each pairing scales by the positive length factor and all zero compressions persist. This proves the statement. In particular no truncation of a Hankel expansion or approximation of the radiation condition was used to obtain the exact zeros. They are zeros of the paired finite matrices alone.

## 7. Scope of the countertest

For this graph, $\psi=Y[G]$ with a nonzero trace from the constructed subspace cannot have $\psi_x=0$ on the whole graph. If it did, the full transpose problem would have a nonzero kernel despite invertibility. The same distinction holds for each frequency in the stated neighborhood. The obstruction applies to a proposed constant-phase sign for the graph form or to a conclusion based solely on such a compression. It does not show a pole in the upper half-plane. The sector left over in (S1) near the positive real axis remains undecided.
