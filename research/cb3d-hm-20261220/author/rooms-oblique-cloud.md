# The exact mixed problem with distant sound-soft balls and a central weak source

HM author proof. We compute the wave incident on a fixed central mixed problem when a distant cloud of Dirichlet balls scatters the prescribed plane. We also estimate the entire response to central compactly supported weak sources. The statistical construction of the centers and subsequent attachment of the balls by tubes are separate questions. Throughout, a ball scatters by its exact exterior Dirichlet problem at the fixed frequency.

## 1. Assumptions and conclusion

Use $X=(x,u)$, $u=(y,z)$, $M(x,u)=(-x,u)$, $d=e_z$, $p(X)=e^{ikd\cdot X}$, $k>0$ fixed. The central reference domain $L_*$ is the subgraph $x<f_*(u)$ on a disk and $x<0$ off the disk, with $f_*$ extended by zero at the rim. It has the graph as Dirichlet face and the exterior plane as Neumann face. One may take the radial seed of guide-iteration.md. We only need a fixed bounded Lipschitz deformation of the lower half-space of this form, containing no other walls. Use the outgoing condition on the even extension at the free end. Central graph heights and all their small local changes remain in a fixed ball.

Take $s<T$ sufficiently large, with fixed free annuli between them and beyond $T$, and put
$$
      V_r=\{v\in H^1(L_*\cap B_r):v|_{\Gamma_*}=0\}
                              \qquad (r=s,T).
$$
Here and below $B_r$ without a center is the ball about zero. For an arbitrary $l\in V_s^*$ use the weak source $l(v|_{L_*\cap B_s})$. Dual functionals are antilinear on the tests. This allows arbitrary central compactly supported weak $H^{-1}$ loads acting on the mixed energy space, including weak divergence loads. We use the weak form of $-\Delta-k^2$. Allow **any** perturbation $b\in\mathcal L(V_s,V_s^*)$ of small norm added to that form, acting by the same restriction. In particular this includes small complex volume coefficient changes after a pullback equal to the identity outside the fixed central region. No derivative of a source with respect to a change of coordinates is required. Source coordinates are held fixed.

Use $N=\lfloor C_0R\rfloor$ balls of fixed radius $a>0$ with centers $X_j=R t_j$, $1\le |t_j|\le 2$, $(t_j)_x\le-\delta$, where $C_0>0$, $\delta>0$ are fixed first. Include their reflected centers in the **index list** $(Y_i)_{i=1}^{2N}=(X_j,MX_j)_{j=1}^N$, in either ordering. Only the lower $N$ balls are removed from $L_*$, and every one has zero Dirichlet data on its entire surface. For $i\ne j$ write $r_{ij}=|Y_i-Y_j|$ and $\omega_{ij}=(Y_i-Y_j)/r_{ij}$. Assume
$$
 \begin{split}
     \sum_{i\ne j}r_{ij}^{-2}&=O(1),\qquad
                     \sum_{i\ne j}r_{ij}^{-4}=o(1),\\
     \left\|\left[(1-\delta_{ij})
                  \frac{e^{ikr_{ij}}}{r_{ij}}\,g(\omega_{ij})\right]
                                    \right\|_{\ell^2\to\ell^2}&=o(1)
                         \qquad(g\in C(S^2)).
 \end{split}                                                      \tag{DC1}
$$
Diagonal entries are defined as zero. The second sum implies minimum separation tending to infinity. It suffices to check the last estimate for a uniformly dense countable family of $g$, by the first sum and the Hilbert–Schmidt norm. It also suffices to check direct and reflected lower-receiver blocks. The upper blocks follow by conjugating directions by $M$ and relabeling indices. In a reflected block the diagonal linking a ball to its own image must be included, but if omitted initially it has norm at most $\|g\|_\infty/(2\delta R)$ and contributes $O(N/(\delta R)^2)$ and $O(N/(\delta R)^4)$ to the sums. No quantitative rate of decay in the last estimate is assumed.

For an $M$-even Helmholtz solution $H\in H^1(B_T)$ in $B_T$ define $\mathcal U_b(H,l)$ to be the central mixed solution with source $l$ and that local incoming datum, without balls, restricted to $L_*\cap B_T$. Here $U-H$ has outgoing even Cauchy data at the truncation, as specified in §2. Let $F_a(\omega;d,k)$ be the **FF4** amplitude of scattering by one ball at the origin in free space, with the given incident plane and scattered wave asymptotic to $e^{ik|X|}F_a(\widehat X;d,k)/(4\pi|X|)$. Define the explicit even incident wave
$$
    H_R^{(1)}(X)=p(X)+
       \sum_{i=1}^{2N}
        \frac{e^{ik(|Y_i|+d\cdot Y_i)}}{4\pi |Y_i|}
           F_a(-\widehat Y_i;d,k)\,e^{-ik\widehat Y_i\cdot X}.
                                                                    \tag{DC2}
$$
The two images appear with plus signs and there is no factor $1/2$. Equivalently sum over the lower centers using the pair of plane factors at $-\widehat X_j,-M\widehat X_j$. The equality of the two amplitudes follows from ball symmetry and $Md=d$.

**Claim.** For $R$ large and $\|b\|\le b_0$ with a fixed $b_0>0$ small, the full mixed problem with incident wave $\gamma p$ and source $l$ has a unique total $U_{R,b}$ in the sense that $U_{R,b}-\gamma p$ is outgoing at the free end. The following estimates use fixed reference variables:
$$
 \begin{split}
    \|U_{R,b}\|_{V_T}&\le C(|\gamma|+\|l\|_{V_s^*}),\\
    \|U_{R,b}-\mathcal U_b(\gamma H_R^{(1)},l)\|_{V_T}
           &\le \epsilon_R|\gamma|+\frac C R\|l\|_{V_s^*},
                                           \qquad \epsilon_R\to0 .
 \end{split}                                                      \tag{DC3}
$$
In these norms $U_{R,b}$ denotes restriction to the central truncation. In particular the map from an arbitrary central weak source to the local field converges in **operator norm**, with error $O(R^{-1})$. For the prescribed experiment take $\gamma=1$, $l=0$. The true central incident germ (the incident plane plus the fields radiated by the balls and their Neumann images) differs from $\gamma H_R^{(1)}$ by the second bound in (DC3) in the full-ball $H^1(B_T)$ norm. One can use any fixed smaller ball for $C^q$ norms of this difference for any fixed $q$. The complete central incident return from the central scattered field through the balls and back has norm $O(R^{-1})$ even including all subsequent returns. The assertions and error bounds extend holomorphically in $b$ on the indicated small complex ball, including estimates for every fixed number of derivatives on smaller balls. The constants may depend on $C_0,\delta,a,k,L_*,s,T$ and the fixed bounds in (DC1).

If $H_R^{(1)}$ approximates a chosen even local Helmholtz solution $H_{\rm tar}$ within $\epsilon$ in $H^1(B_T)$, then for the unit plane the central field is within $C\epsilon+\epsilon_R$ of $\mathcal U_b(H_{\rm tar},0)$ there. The local incident data may depend on $x$. Equating them to an $x$-independent wave without this separate approximation would be incorrect. The large distance limit always uses fixed $C_0,\delta,a$ first.

## 2. The isolated central and ball operators

Write $\mathcal H_T$ for the closed Hilbert subspace of $H^1(B_T)$ of even Helmholtz solutions. Use the even outgoing DtN $\Lambda^+$ on the hemisphere at radius $T$. The hemisphere pairing is half the full-sphere pairing of the outgoing DtN on evenly extended traces. The trace extension is bounded on traces of $V_T$ by reflection in the free annulus. The central equation is
$$
 \int_{L_*\cap B_T} (\nabla U\cdot\nabla\bar v-k^2 U\bar v)
       -\langle\Lambda^+U,v\rangle
       +\langle b(U|_s),v|_s\rangle
     =l(v|_s)+\langle(\partial_r-\Lambda^+)H,v\rangle
                    \quad(v\in V_T),                              \tag{DC4}
$$
where $|_s$ denotes restriction to the central $s$-truncation. The last functional is bounded by $C\|H\|_{\mathcal H_T}$ by the Helmholtz equation, the trace theorem and the weak normal derivative on a ball. For $b=0$ the standard truncated outgoing argument gives a bounded inverse, as in oblique-edge.md §1. To recall the needed points, the spherical DtN multipliers in degree $n$ are $k h_n^{(1)\prime}(kT)/h_n^{(1)}(kT)$ with positive imaginary part by the Wronskian and real part $-(n+1)/T+O(1)$. The form is coercive modulo compact volume and trace terms. Imaginary flux forces a homogeneous solution to have zero spherical trace, hence to vanish by continuation from the free end. The same proof works with finitely many disjoint Dirichlet balls in the domain, using a larger hemisphere enclosing them and connectedness. For large $R$ these balls are disjoint from the fixed central geometry and the plane, and connectedness follows by paths detouring around each ball in disjoint annuli. For the isolated central problem a Neumann series now gives (DC4) a bounded inverse uniformly for small complex $b$.

Let $W_b(H,l)$ be the even outgoing exterior field on $|X|>T$ with trace $U-H$ continued evenly. Its normal on the hemisphere matches $\partial_r(U-H)$ by (DC4). The spherical outgoing extension is bounded in $H^1$ on fixed exterior annuli by the $H^{1/2}$ trace norm. For example on a separated annulus use the free Green representation with the trace and the outgoing DtN of that trace. Thus on a fixed free annulus strictly outside $T$,
$$
     \|\mathcal U_b(H,l)\|_{V_T}
            +\|W_b(H,l)\|_{H^1(\text{annulus})}
                   \le C(\|H\|_{\mathcal H_T}+\|l\|).
                                                                    \tag{DC5}
$$

Choose a fixed $r_a>a$ and let $\mathcal K$ be the Hilbert space of Helmholtz solutions in $H^1(B_{r_a})$ without a parity restriction. Given a local incident germ $G\in\mathcal K$, let $W_a(G)$ be the **outgoing correction** on $|\xi|>a$ with trace $-G$ at $|\xi|=a$. In this notation the subscript $a$ refers to the ball radius, and $W_b$ above to the central perturbation. To construct $W_a$, use the full-sphere version of (DC4) for the total in $a<|\xi|<r_a$, with $G$ in place of $H$ and no weak source or perturbation. The same energy proof applies. Subtract $G$ in the annulus, and extend the correction by the outgoing DtN at radius $r_a$. It has $H^1$ norm at most $C_a\|G\|_{\mathcal K}$ on any fixed annulus strictly exterior to $r_a$. This operator is valid also at interior Dirichlet eigenvalues of the ball.

For either exterior correction $W$, take a fixed radial cutoff $\chi$ equal to zero inside the truncation and one outside a slightly larger concentric sphere with transition in the free annulus. Extend $\chi W$ by zero on the inner side. The exact free-space identity on the outer side is
$$
     W=\Phi_k * F,\qquad
     F=-2\nabla\chi\cdot\nabla W-(\Delta\chi)W,\qquad
     \Phi_k(X)=\frac{e^{ik|X|}}{4\pi |X|}.                         \tag{DC6}
$$
Indeed $(-\Delta-k^2)\chi W=F$ on full space, including the annular transition, and the outgoing solution with this load is unique. Each source $F$ is supported in a fixed annulus and bounded in $L^2$ by (DC5) or its ball version. The central source is even, since $W$ in that construction is the even exterior correction. Denote the ball source map by $G\mapsto F[G]$. Its FF4 amplitude is
$$
               \int e^{-ik\omega\cdot\eta} F[G](\eta)\,d\eta .
                                                                    \tag{DC7}
$$
For $G=e^{ikd\cdot \xi}$ this is precisely $F_a(\omega;d,k)$. Neither (DC6) nor (DC7) changes the interior boundary conditions. The annular sources are mathematical representations only.

## 3. The interaction on the whole ball spaces

Use the Hilbert sum $\mathcal K_R=\ell^2(\{1,\ldots,2N\};\mathcal K)$. The off-diagonal transfer on these germs is
$$
      (\mathsf T_R\mathbf G)_i(\xi)
             =\sum_{j\ne i} W_a(G_j)(Y_i-Y_j+\xi)
                                     \qquad(|\xi|<r_a).
$$
The **exact** estimate is
$$
                      \|\mathsf T_R\|_{\mathcal K_R\to\mathcal K_R}
                                    =o(1).                        \tag{DC8}
$$
To prove this, for $\xi$ in that ball and $\eta$ in the fixed support of $F[G_j]$, the elementary expansion for $r\to\infty$ is
$$
   \Phi_k(r\omega+\xi-\eta)
       =\frac{e^{ikr}}{4\pi r}e^{ik\omega\cdot(\xi-\eta)}
                                  +O_{C^1_\xi}(r^{-2}).
$$
The error is uniform in the offsets and direction by expanding the distance around $r$ and differentiating. It also holds for any fixed larger observation ball and fixed derivative order there. Use the continuous family of bounded operators on $\mathcal K$
$$
      \mathsf A(\omega)G(\xi)=
        \frac{e^{ik\omega\cdot\xi}}{4\pi}
                 \int e^{-ik\omega\cdot\eta} F[G](\eta)\,d\eta .
$$
Continuity in operator norm follows from the fixed supports and the $L^2$ bound on $F[G]$. By (DC6) the $(i,j)$ entry of $\mathsf T_R$ differs from $e^{ikr_{ij}}\mathsf A(\omega_{ij})/r_{ij}$ by an operator of norm at most $C r_{ij}^{-2}$. Any matrix of such errors has operator norm at most $C(\sum_{i\ne j}r_{ij}^{-4})^{1/2}$, by comparison with the scalar matrix of entry norms.

For each $\eta_0>0$ approximate $\mathsf A(\omega)$ uniformly to within $\eta_0$ in operator norm by a finite sum $\sum_\beta g_\beta(\omega)\mathsf A(\omega_\beta)$ using a partition of unity on the sphere. The approximation error in the matrix is bounded by $\eta_0(\sum_{i\ne j} r_{ij}^{-2})^{1/2}$. Each term of the finite sum has matrix norm bounded by the product of the corresponding scalar norm in (DC1) and $\|\mathsf A(\omega_\beta)\|$. This follows by factoring the scalar matrix tensored with the identity on a Hilbert space and the same operator on each component. Thus the limsup of the norm is $O(\eta_0)$ for every $\eta_0>0$, proving (DC8). There is no truncation of the spherical response or assumption that a monopole describes the isolated ball.

Let $\mathcal K_R^+$ consist of vectors with $G_{i'}(\xi)=G_i(M\xi)$ whenever $Y_{i'}=MY_i$. It is invariant under $\mathsf T_R$ by the ball symmetry. We will use only this subspace. Write
$$
 \begin{split}
   \mathsf C_R\mathbf G(X)&=\sum_i W_a(G_i)(X-Y_i)
                                               \qquad(|X|<T),\\
   (\mathsf D_{R,b}H+\mathsf E_{R,b}l)_i(\xi)
                          &=W_b(H,l)(Y_i+\xi)
                                               \qquad(|\xi|<r_a).
 \end{split}                                                       \tag{DC9}
$$
Here $\mathsf C_R:\mathcal K_R^+\to\mathcal H_T$, and $\mathsf D_{R,b},\mathsf E_{R,b}$ map from $\mathcal H_T,V_s^*$ respectively into $\mathcal K_R^+$. The separated sources and receivers in these two formulas give
$$
      \|\mathsf C_R\|+\|\mathsf D_{R,b}\|+\|\mathsf E_{R,b}\|
                         \le C\sqrt{2N}/R=O(R^{-1/2}).             \tag{DC10}
$$
Indeed each individual transfer uses (DC6) with kernel and first derivatives bounded by $C/R$, and bounded source and observation volumes. For $\mathsf C_R$ sum by Cauchy–Schwarz. For the other two take the sum of squares. No oscillatory cancellation at the center has been used.

## 4. Exact coupled solution and effective local wave

Set $\mathbf p_i(\xi)=p(Y_i+\xi)$. This vector lies in $\mathcal K_R^+$ and has norm $O(\sqrt R)$. Let $H$ be the full central incidence and $\mathbf G$ the full local incidences on the balls. Solve
$$
     H=\gamma p+\mathsf C_R\mathbf G,\qquad
     \mathbf G=\gamma\mathbf p+\mathsf T_R\mathbf G
                     +\mathsf D_{R,b}H+\mathsf E_{R,b}l .          \tag{DC11}
$$
Writing $\mathsf L_R=(I-\mathsf T_R)^{-1}$ on $\mathcal K_R^+$, we have $\|\mathsf L_R-I\|=o(1)$ by (DC8). The exact central equation is
$$
 \begin{split}
      \Pi_{R,b}&=\mathsf C_R\mathsf L_R\mathsf D_{R,b},\qquad
      \Sigma_{R,b}=\mathsf C_R\mathsf L_R\mathsf E_{R,b},\\
      H&=(I-\Pi_{R,b})^{-1}
         \big[\gamma(p+\mathsf C_R\mathsf L_R\mathbf p)
                         +\Sigma_{R,b}l\big].
 \end{split}                                                       \tag{DC12}
$$
By (DC10), $\|\Pi_{R,b}\|+\|\Sigma_{R,b}\|=O(R^{-1})$. This also bounds the sum of all repeated central returns, since $\|(I-\Pi_{R,b})^{-1}-I\|=O(R^{-1})$.

To check the solution, use $\mathcal U_b(H,l)$ on the central truncation. Outside it in the lower half-space with the lower balls removed, use
$$
           \gamma p+W_b(H,l)+\sum_i W_a(G_i)(X-Y_i).
                                                                    \tag{DC13}
$$
At the joining hemisphere the two values and weak normal derivatives agree by the first equation of (DC11) and (DC4). At each physical ball the other terms in (DC13) form exactly the incident germ $G_i$ by the second equation of (DC11). Their sum with the self correction vanishes on the entire sphere. The upper balls are outside the physical domain, and the paired sum gives Neumann zero on the free exterior plane. The exterior correction is outgoing on the even end. These facts give the full weak equation including $l$ and $b$. There is no imposed equality of fields inside a hidden chamber with the reflection of those fields.

Uniqueness for $b=0$ follows by the real mixed outgoing argument in §2. In this case (DC12)–(DC13) with $\gamma=0$ show that restriction of the solution to $V_s$ has norm at most $C\|l\|$, uniformly in large $R$. A homogeneous solution for small $b$ is a solution for $b=0$ with just the compact weak load $-b(U|_s)$. Hence $\|U|_s\|\le C\|b\|\,\|U|_s\|$ and it vanishes first there, then everywhere by the real uniqueness. Shrink $b_0$ accordingly. This proof avoids using unique continuation for arbitrary complex perturbed coefficients or assuming a uniform full-volume resolvent on balls of growing radius.

The true central incident germ obeys
$$
 \begin{split}
     \|H\|_{\mathcal H_T}
         &\le C\big(|\gamma|+R^{-1}\|l\|\big),\\
     \|H-\gamma(p+\mathsf C_R\mathbf p)\|_{\mathcal H_T}
         &\le C\big[(R^{-1}+\|\mathsf T_R\|)|\gamma|
                                        +R^{-1}\|l\|\big].
 \end{split}                                                       \tag{DC14}
$$
Indeed $\|\mathsf C_R\|\,\|\mathbf p\|=O(1)$ and $\|\mathsf L_R-I\|\le2\|\mathsf T_R\|$ eventually. Each $G=\mathbf p_i$ scatters as the unit plane times $e^{ikd\cdot Y_i}$. The expansion of (DC6) from §3 with propagation direction $-\widehat Y_i$ and (DC7) give
$$
       \|p+\mathsf C_R\mathbf p-H_R^{(1)}\|_{\mathcal H_T}
             \le C\sum_i |Y_i|^{-2}=O(R^{-1}).
$$
Combining this with (DC14) gives the incident assertion, and (DC5) gives (DC3) by linearity. Interior estimates for the homogeneous Helmholtz equation give the stated $C^q$ conclusions on smaller balls. One can take larger fixed truncations at the outset. In particular the scalar amplitude in (DC2) is the exact response of the isolated physical ball, and the error in (DC3) includes all subsequent scatterings.

## 5. Compact complex perturbations

All estimates in the proof for the central inverse and outgoing solution hold on a fixed small complex operator ball. Formulas (DC4), (DC9), (DC11)–(DC12) and their norm-convergent inverse series show that the central weak response in $\mathcal L(V_s^*,V_T)$, the central return operators and the local incident and total fields for the plane are holomorphic in $b$ there. The differences in (DC3) and (DC14) are holomorphic too. Cauchy estimates on a smaller ball preserve their respective orders for any fixed derivative. The proof never differentiates the centers, rotates the entire cloud, or analytically continues an outgoing far-field direction.

For example let $X\mapsto X+w(X)$ be a fixed-domain pullback with small $W^{1,\infty}$ displacement supported strictly inside the central $s$-truncation. For real parameters assume it identifies the Dirichlet and Neumann boundary pieces as required. Set $J=I+Dw$, $j=\det J$. Its contribution to the weak form of the **total** is
$$
    \int_{L_*\cap B_s}
       [(j J^{-1}J^{-T}-I)\nabla U]\cdot\nabla\bar v
                      -k^2(j-1)U\bar v .
$$
This formula uses the ordinary transpose and has a holomorphic extension for small complex $Dw$, with norm in $\mathcal L(V_s,V_s^*)$ at most $C\|Dw\|_\infty$. It covers compactly cut off rotations in a rim collar as well as graph motions. For composed changes the claim is applied to the final fixed-domain coefficients whenever they depend holomorphically on the parameters. A fixed rough source is a weak functional in these coordinates. If it also varies holomorphically, linearity and the uniform bounds apply. Holomorphy under translation of an arbitrary rough physical load is not asserted.

The only globally imposed incoming wave in the cloud experiment with $\gamma=1$, $l=0$ is $p$. The right side of (DC2) is a local comparison in (DC3). In particular this estimate alone gives neither exact edge cancellation nor a connected physical obstacle.
