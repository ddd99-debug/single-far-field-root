# NEX36-3. Actual incident correction and the exact cost of a full wall multiplier

This concerns the elimination of a diffuse illumination from an already matched pair. The variation is on the full incident function, with the actual walls fixed. The lower bounds remain necessary in joint design problems that also require the same derivative in every incident direction. A bound on this variation by itself cannot exclude wall changes.

## 1. Physical trace, incident modes and cost

Fix arbitrary prescribed $k,d$ and an actual legal axial strictly nested pair $A\Subset B$. Coordinates have axis through the origin. Use the angular space $L^2_{\rm ax}(S^2,d\omega)$ with ordinary area measure and the inner product $\langle a,g\rangle=\int\bar a g$. Write $\mu=\omega\cdot d$, $W=1-\mu$, and
\[
              T g= U_A[Hg]|_{\partial B},\qquad
     Hg(x)=\int_{S^2}e^{ik\omega\cdot x} g(\omega)\,d\omega .
\]
Use the trace space $X=H^{1/2}_{\rm ax}(\partial B)$ and dual $X^*$, with the convention $\langle T^*\Lambda,g\rangle=\langle\Lambda,Tg\rangle$. The same notation $T$ applies to point masses by the actual plane. By exterior uniqueness and continuation an exact mixed match has
\[
                        T(\delta_d+h)=0.
\]
We take the coefficient of the plane to be one throughout. The cost
\[
                 J(h)=\int_{S^2} W |h|^2=\tfrac12\|(\omega-d)h\|^2
\]
is the axial momentum weight of the correction. Put $a=Wh$. Its real differential is $2\Re\langle a,g\rangle$.

There is **no** distribution on the wall representing this half-differential for all incident variations at a nonzero matched $h\in L^2_{\rm ax}$. In particular even if $h$ is a minimum at this pair, its first-order cost cannot be certified by such a multiplier. To see this, any such representation gives $a=T^*\Lambda$ by testing also $ig$. This right side is real analytic on the sphere, since $\omega\mapsto U_A[e^{ik\omega\cdot x}]|_{\partial B}$ depends analytically on direction in every fixed smooth wall norm. For instance expand the plane on a fixed housing and apply the bounded exterior solution operator to its trace on $A$, evaluating on the separated wall $B$. If $a(d)\ne0$, $a/W$ cannot be $L^2$ near $d$. Thus $a(d)=0$, and
\[
            0=\langle\Lambda,T(\delta_d+h)\rangle
                        =\overline{a(d)}+J(h)
\]
forces $h=0$. This is an obstruction to regular cost multipliers, not a necessary multiplier hypothesis for an exact match. In particular it is consistent with the exact smooth nonzero minimum of R998.

The obstruction can be tested by a sequence of explicit smooth directions for smooth $h$. Write $\Pi_j$ for the full spherical harmonic projection through order $j$. Let $K_N$ be the zonal point kernel with multiplier 1 through $N$ tapering linearly to zero over the next $\lceil\sqrt N\rceil$ orders, about $d$. For every fixed wall derivative order,
\[
 \|T(h+K_N)\|\le C(C/N)^N,\qquad
 \|K_N\|_2=(1+o(1))N/\sqrt{4\pi},\qquad
 \langle a,h+K_N\rangle\ \longrightarrow\ J(h).                 \tag{1}
\]
The final assertion follows from smoothness, $a(d)=0$ and the convergence of the tapered spherical series. In the first assertion $T(h+\delta_d)=0$ is used before estimating the tail. In detail, at each fixed degree $j$ the normalized axial basis function $Y_j$ satisfies $Y_j(d)=\sqrt{(2j+1)/(4\pi)}$. The plane Taylor expansion through degree $j-1$ integrates to zero against $Y_j$. Its remainder on any fixed housing, with each fixed number of spatial derivatives, is bounded by $C(C/j)^j$ by the factorial series. The same bound applies to $TY_j$ in every fixed wall norm by exterior stability and separation, and summation absorbs fixed powers of $j$. The norm in (1) follows from the spherical addition formula. These estimates include the three-dimensional axial normalization and both physical walls.

## 2. Complete chamber hypothesis and the sharp dual constant

For the sharp upper result use the following specified situation. The axial shell Dirichlet eigenspace $E$ is spanned over $\mathbb C$ by restrictions of the actual matched totals for
\[
       \alpha_+=\delta_d+h_+,\qquad \alpha_-=\delta_{-d}+h_-,
                      \qquad \eta_1,\ldots,\eta_m ,                  \tag{2}
\]
where all listed diffuse densities are smooth and the list is linearly independent. Here $h_+=h$ and the $\eta_j$ have no atoms. A true one-atom match always supplies $\alpha_-$ by conjugating the total and resolving the other radiation sign. With FF4 far pattern $F$, this gives $h_-=\mathcal Rh-ic\mathcal R F$ for $\mathcal Rg(\omega)=\overline{g(-\omega)}$, $c=k/(8\pi^2)$ as in R998. The two restrictions are independent by the two distinct atoms and decay of the other terms at real infinity. In particular (2) applies to **every exact axial doublet match with smooth correction**, including R998 where $m=0$. The spanning assumption is not asserted for arbitrary higher-multiplicity shells.

Choose the smooth correction of least $J$ within its fixed-pair affine space if $m>0$. This exists uniquely because the positive weight is strictly positive almost everywhere, on a finite-dimensional space. Indeed the smooth atom-free matching space is precisely the span of the $\eta_j$: a matching shell restriction expands in (2), and equality of restrictions continues throughout $G_A$ and identifies the inputs by the two incoming amplitudes and free radiation uniqueness. The same assertion holds for $L^2$ densities by their spherical incoming coefficients as in R893. Thus $\langle a,\eta_j\rangle=0$. One may use the reverse mate of this least-cost choice in (2). Set
\[
    b_\pm=\langle a,\alpha_\pm\rangle,\qquad
    L_a=\sqrt{4\pi}\,(|b_+|^2+|b_-|^2)^{1/2}.
\]
In particular $b_+=J(h)>0$ if $h\ne0$. For $h\ne0$ define
\[
 C_a(\epsilon)=\inf\{\|\Lambda\|_{X^*}:
                   \|T^*\Lambda-a\|_2\le\epsilon\}.
\]
Then
\[
            \lim_{\epsilon\downarrow0}
           \frac{\epsilon\log C_a(\epsilon)}{\log(1/\epsilon)}
                                  = L_a .                            \tag{3}
\]
The lower bound in (3) does not need (2), beyond the two genuine marked inputs with smooth corrections. It also applies to any fixed wall norm of distributions of finite order with the corresponding bound on the smooth kernel. A further condition on the shape part of a proposed multiplier does not remove this lower bound.

### Lower bound

Let $a_\Lambda=T^*\Lambda$. Its tail after projection through $N$ has supremum and $L^2$ norms at most $C(C/N)^N\|\Lambda\|$ by the estimate in (1). For the two vectors $\Pi_N\alpha_\pm$ their Gram matrix is
\[
                   \frac{(N+1)^2}{4\pi}I_2+O(N).                   \tag{4}
\]
The mixed point-mass term is $\sum_{j=0}^N(-1)^j(2j+1)/(4\pi)=(-1)^N(N+1)/(4\pi)$, and the smooth terms cost $O(1)$. If the lower bound failed one could choose a sequence with $\|a_\Lambda-a\|_2\le\epsilon$ and
\[
         \log(1+\|\Lambda\|)\le (1-\delta)L_a\log(1/\epsilon)/\epsilon
\]
for fixed $\delta>0$. Take $N=\lfloor(1-\delta/2)L_a/\epsilon\rfloor$. The tail estimate tends to zero, and smoothness of $a$ and $\langle a_\Lambda,\alpha_\pm\rangle=0$ yield
\[
  \big(\langle a-a_\Lambda,\Pi_N\alpha_j\rangle\big)_{j=\pm}
                              =(b_+,b_-)+o(1).
\]
By (4) the Euclidean norm of this vector is at most $(N+O(1))\epsilon/\sqrt{4\pi}$, a contradiction.

### A finite coefficient estimate controlled by the entire wall trace

Take any ball centered at $x_0$ compactly contained in $B$. This permits an off-axis center and does not require either obstacle to meet the axis. On angular data let $Dg=e^{ik\omega\cdot x_0}g$. Let $g$ be axial $L^2$ data, $U=U_A[Hg]$ and $f=Tg$. Put $\Omega=B\setminus\bar A$. On the actual shell there is some $w\in E$ such that
\[
                \|U-w\|_{H^1(\Omega)}
                            \le C\|f\|_{H^{1/2}(\partial B)}.         \tag{5}
\]
In fact lift $f$ with zero inner trace by a bounded $H^1$ extension, averaged over rotations. The remaining zero-trace function satisfies the Dirichlet equation with right side bounded in $H^{-1}$ by the lift norm. Project away the full kernel, using the bounded inverse of the Dirichlet problem there. This inverse estimate follows directly by expanding in the Dirichlet eigenbasis and using the spectral gap off the given *whole* eigenspace. This proves (5), and the conormal of $U-w$ is controlled in $H^{-1/2}$ by Green's identity and the equation.

Let $q_B(w)=\partial_{\nu_B}w$ with material-outward normal. For the actual outgoing kernel write $S_D,D_D$ for single and double layers on the wall of $D$. In the shell the representations of $U$ from its own exterior problem and from both boundaries give
\[
 U=Hg-S_A q_A(U)
      = S_B q_B(U)-D_B f-S_A q_A(U).
\]
The first identity follows by extending the scattered part by $-Hg$ inside $A$, with the displayed derivative jump, and using outgoing uniqueness. Cancelling and continuing the remaining equality through the connected interior of $B$ gives $Hg=S_B q_B(U)-D_B f$ there. Similarly $S_Bq_B(w)$ is exactly the incident wave of the linear combination $\alpha(w)$ of (2) realizing $w$. Consequently
\[
       \|H(g-\alpha(w))\|_{L^2(\mathrm{ball})}\le C\|Tg\|_X.
\]
The basis of restrictions in (2) is one-to-one by the same continuation and radiation argument as above. On the ball centered at $x_0$, expansion in the **full** spherical harmonics of $D(g-\alpha(w))$ has degree-$j$ radial multiplier $4\pi i^j j_j(kr)$, including for the two point masses. One obtains
\[
    \|\Pi_N D(g-\alpha(w))\|_2\le C(CN)^N\|Tg\|_X .                 \tag{6}
\]
Indeed the radial $L^2(r^2dr)$ multiplier norm on any fixed nontrivial positive subinterval within that ball is at least $c(c/j)^j$ for $j\ge1$: for bounded positive $t$ the Bessel series is $j_j(t)=t^j(1+O(1/j))/(2j+1)!!$ at large $j$, and the finitely many remaining norms are nonzero. Orthogonality proves (6). In particular no claim of analytic continuation of an arbitrary shell state beyond its own incidence has been used.

### Upper bound

In $\Pi_N L^2(S^2)$ let $P$ project orthogonally onto the span of the projected, translated entire list in (2), including the $\eta_j$. Form
\[
             c_N=(I-P)\Pi_N Da,\qquad
             a_N=\Pi_{\rm ax}D^* c_N
\]
with $\Pi_{\rm ax}$ angular axial averaging. The Gram calculation (4) remains true after translation, with only unimodular phases on the point masses. The diffuse block converges to an invertible Gram matrix. All of its couplings to the two atom vectors are bounded since $D\eta_j$ is smooth. The pairings of $\Pi_N Da$ with this diffuse block decay faster than every inverse power by $\langle a,\eta_j\rangle=0$ and smoothness, and the two remaining pairings tend to $b_\pm$ with the same accuracy. Orthogonal projection, first off the diffuse block and then onto the two residual vectors, gives
\[
                 \|a-a_N\|_2\le (L_a+o(1))/N.                      \tag{7}
\]
The inequality permits the final axial projection. In (6), $c_N$ annihilates $\Pi_N D\alpha(w)$. Hence the linear functional $g\mapsto\langle a_N,g\rangle$ has modulus at most $C(CN)^N\|Tg\|_X$. It descends to the trace range and extends by Hahn–Banach with that same bound to $X$. Thus $T^*\Lambda_N=a_N$ with $\|\Lambda_N\|\le C(CN)^N$. Take $N=\lceil(1+\delta)L_a/\epsilon\rceil$ for fixed $\delta>0$ and then let $\delta\downarrow0$. This establishes (3).

The divergence quantifies an actual obstruction of the inverse control, but R998 shows explicitly why a missing continuous multiplier alone is not a proof of pure matching. The proof here does not require interpreting the finite-dimensional criterion as a new resolution. It estimates the cost of recovering the first variation against the entire physical response, including all high angular modes.
