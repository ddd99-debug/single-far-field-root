Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$

Use a real projection with phase exactly one. For $\lambda\in\mathbb R$ denote by $\mathcal R_\lambda$ the following one-point Taylor estimate on the graph $a=H(u,s)$ over its tangent plane, with the exterior locally above, $Y=(u,s)$:
$$
   |H(Y)-T_{n-1}H(Y)|\le C^{n+1}[n!\log^{\lambda n}(e+n)]^{1/2}|Y|^n
             \quad (|Y|<c,\ n\ge1).
$$


Keep the true three-dimensional Dirichlet field \(U_A\) for the coefficient-one plane wave, the reflection \(M\) in \(x=0\) leaving the incidence invariant, and the marked exposed transverse point \(P\) with local coordinates
\[
    t=z-b,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,
       \qquad s=y,\qquad Y=(u,s).
\]
Use model units \(k=1\) and \(p=e^{iz}\). All statements rescale to each prescribed positive frequency and incidence direction by the rotation and dilation of **sharp-close**. The wall is \(a=H(Y)\) with \(H(0)=0,\ H'(0)=0\) and fluid above. On a fixed sufficiently small graph disk of radius \(d>0\), use the **least** constant through order \(N\), in the normalization of (R1) of **cost7-rate**,
\[
 C_N(A)=\max\left\{2,\
     \max_{1\le n\le N}
       \left[\sup_{0<|Y|<d}
       \frac{|H(Y)-T_{n-1}H(Y)|}
            {|Y|^n [n!\log^n(e+n)]^{1/2}}\right]^{1/(n+1)}
                  \right\}.                                      \tag{BG1}
\]
It is finite for every smooth wall, and nondecreasing. The real rows refer to the fluid-side jets
\[
        \partial_t^i\partial_s^j\partial_x
                  \Re(\eta U_A)(P)=0\quad (i,j\ge0),\qquad |\eta|=1 .
                                                                    \tag{BG2}
\]
The construction uses \(\eta=1\). Keep the complete boundary, material and own-exterior conditions of the physical problem.

**Necessary condition for every unequal pair.** If (BG2) holds and the complete complex far fields of \(A,MA\) differ, then
\[
                   \sum_{j\ge1}\frac1{j C_{2^j}(A)^2}<\infty.     \tag{BG3}
\]
Exposure here means that the small positive axial cone is in the unbounded common exterior. Consequently, under divergence in (BG3), (BG2) is equivalent to equality of the far fields. There is no assumption of a strict outer-arc reading in this implication.

**Budget criterion on one material.** Fix a finite prefix length \(N_{\rm pre}\ge0\), and sets \(\mathcal J_m\) on the respective progressions \(j=2^m(2l-1)\), \(l\ge1\), with
\[
          \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty,\qquad
        \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)},\qquad
                  \lambda_m=\frac{\pi}{12(m+1)}.                   \tag{BG4}
\]
For any given positive finite numbers \(B_n,\ 2\le n\le N\), where \(N\) can be infinite, put
\[
       \beta_n=\inf_{n\le p\le N}B_p,\qquad
       I_N=\sum_{\substack{j\ge1\\2^j\le N}}\frac1{j\beta_{2^j}^2}.
                                                                    \tag{BG5}
\]
A zero denominator contributes \(+\infty\). At \(N=\infty\) the following conditions are equivalent.

1. \(I_\infty<\infty\).
2. Some exposed unequal pair satisfying (BG2) has \(C_n(A)=O(B_n)\).
3. A single material with all the features listed below has \(C_n(A)=o(B_n)\).

The materials for the third condition satisfy the converse conclusions of **sharp-end**, including a positive quadratic coefficient of \(u^2\), and the exposed-side and interpolation conclusions of **direct-return**. In particular \(b,D>0\) are fixed as there. The crossing is orthogonal at \(P\) on a single transverse seam. The connected room has an isolated Dirichlet eigenvalue one of multiplicity exactly two in its full real space. The positive open exposed side is analytic, with no planar open piece. The physical pressure at \(P\) vanishes and its linear term is \((c_1+i)u,\ c_1>1/2\). The complete real jet (BG2) vanishes. At
\[
 X_j^v=P+(D+(2j+v)^{1/3})^{-1}
                 (\cos\lambda_m\, e_z+\sin\lambda_m\,e_y),
       \qquad v=0,1,
\]
both complex readings \(\partial_x U_A(X_j^v)\) vanish through the prescribed finite prefix. Both real readings vanish for all but finitely many indices of each \(\mathcal J_m\). The visible segments extend to the arc of radius \((D+1)^{-1}\) and angles \([0,\pi/12]\), where \(\Re\partial_xU_A>1/2\). An independent reflected-wall value has modulus \(>1/2\). The material and its reflection have connected common exterior and positive symmetric-difference volume. Their full complex far fields differ. The construction also gives \(\mathcal R_\lambda\) of **sharp-end** for every \(\lambda>1\) on this same wall, with constants allowed to depend on \(\lambda\).

**Uniform finite-order problem.** For the fixed prefix and sets (BG4), one can fix a graph disk, common scales and a family \(\mathcal F\) consisting of materials with all those features, including common starts in (BG4) depending on the lists. It has uniform local bounds as in **cost7-rate**, a uniformly visible axial segment up to the strict arc, and uniform interior field bounds on compact subsegments away from \(P\). There exist \(c,C>0\) independent of \(N\) and the budgets such that
\[
    c\sqrt{I_N}\ \le\
       \inf_{A\in\mathcal F}\ \sup_{2\le n\le N}
                                      \frac{C_n(A)}{B_n}
              \ \le\ C\sqrt{I_N},\qquad 2\le N\le\infty .          \tag{BG6}
\]
For \(I_N=\infty\) every such supremum is infinite. The lower bound holds on any family with the stated uniform local and visibility hypotheses and arc margin. There is no uniformity claim in the initial complex prefix length.

For \(B_n=1\) and finite \(N\), the middle quantity is the infimum of \(C_N(A)\), of order \(\sqrt{\log\log(e^e+N)}\). Here the selected material may depend on \(N\), but even that material already has (BG2) to every order. Every single unequal material satisfying (BG2) has
\[
                   \frac{C_N(A)}{\sqrt{\log\log(e^e+N)}}
                                      \longrightarrow\infty.     \tag{BG7}
\]
The precise constraint on a proposed envelope is (BG5).

As an **alternative** to (BG4) each budget realization can use the common list below with the conclusions of (Z2) and both real endpoint readings zero, with no additional omissions. The two lists need not be realized together. In this paragraph (Z1)–(Z2) specify real physical sampling points and the measured angular weights. The positive scale $\kappa=\delta r$ and sufficiently large integer $M_0$ may be fixed uniformly across the budgets.

Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
Fix $0<\kappa\le1$ sufficiently small with $\kappa D\le1$, then fix $M_0$ sufficiently large. The bounds of (Z1) and the analytic estimates used for the interpolation and return can be taken uniformly as $M_0$ increases. In (Z2) the positive lower bound may depend on both fixed parameters, and both asymptotics are taken **after fixing** them. In any assertion of uniform costs over Taylor budgets, all budgets use that one schedule with the same fixed choices. Directly,
$$
        |w_{iv}-n|\le C\kappa^3 2^m\gamma_m^3/\sqrt n
                         \le C\kappa^3 n^{-1/4},\qquad
        \rho_{i1}-\rho_{i0}\asymp\kappa^3/\rho_{i0}^2.             \tag{Z1}
$$
Indeed rounding changes the index by at most $2^m$, and $2^m\le n^{1/4}$ for all large $n$ here. The mean-value theorem gives the estimates. In particular the indices do not repeat because the progressions are disjoint and the $w$ intervals in the same direction are disjoint. They can all start past any prescribed finite prefix. All nodes are in the central cone region for the calculation (D27) by enlarging $M_0$.

Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$

Prove the sequence criterion and the two alternatives with the full physical construction. No uniqueness claim for general material pairs and no matched example are involved.

**Sharp angular addition to the joint-list result.** Use the physical local right-angle geometry and any fixed phase satisfying (BG2) with unequal far fields. Put $f(\theta,\tau)=\partial_x\Re(\eta U_A)(P+\tau(\cos\theta\,e_t+\sin\theta\,e_s))$, where the notation at complex arguments denotes analytic continuation of the real reading. Use a sufficiently large fixed $D_1$ as in (AC1). Write $b(g)$ for the coefficient of $\Re z$ in the nonnegative harmonic remainder of $\log(M/|g(z)|)$ after accounting for the zeros in the right half-plane, as defined in (AC5), with $b(0)=+\infty$. Let
$$
 h^{[k]}(w)=\left.\frac{\partial_\theta^k}{k!}
             f(\theta,(D_1+\sqrt{w})^{-1})\right|_{\theta=0},
    \qquad b_k=b(h^{[k]}),\qquad b_*=\inf_k b_k.
$$
For any chosen zeros counted up to their multiplicity in the actual scheduled intervals of the respective directions (at most one count for a simple endpoint), let $W_m^\#=\sum_j k_{mj}j^{-\alpha_m/3}$ with $k_{mj}$ the chosen number of zeros in the $j$th interval. Show $2^{1/3}\limsup_m W_m^\#\le b_*$, including the full accounting (AC7), (AC10), logarithmic-scale zero law and strict finite-center bound (AC20). These are claims at nonmatch and require no imposed arc reading for a single fixed material.

For the **joint-list** alternative in the preceding existence result show that one may choose the common scales and the physical return so as to impose the following additional equality on that same material.
Use the real projection \(\eta=1\), the physical geometry of **sharp-end**, the rounded pairs (Z1) of **direct-joint** and the critical-order budgets of **sp11-budget**. The construction below uses the uniform profiles of (BG10)–(BG17) and replaces the joint interpolator. It retains all the conclusions of **sp11-joint** for a newly fixed common set of scales and the whole schedule (Z1), including \(m=0\). It adds true readings on a sparse central ray. For each resulting material, with \(b_k\) and \(W_m^\#\) as in **sp12-center-v2**,
\[
        0<b_0=\inf_{k\ge0} b_k
             =2^{1/3}\lim_{m\to\infty} W_m^\#
             =2\pi\kappa^2,\qquad \kappa=\delta r>0 .             \tag{AT1}
\]
Here \(W_m^\#\) counts both scheduled endpoints with weight one each. One obtains the same limit on counting **all** real zeros with multiplicity in all the schedule intervals on these rays. The prefix is fixed in advance. One value of the common start is used in (Z1). There are no further deletions in any direction.

In particular the coefficient of the selected zeros in (AC10) cannot be increased even with the strict arc, a real analytic open exposed side, the physical double eigenvalue and all real mirror jets imposed together. The strict inequality at a fixed finite center in (AC20) is compatible with (AT1). Our construction keeps a nonmatching real arc and a separate reflected-wall failure. No equality of far fields is asserted.
The extra equality is not required for the arbitrary-tail alternative. The cost norms and the construction retain their respective quantifiers. No assertion of a nontrivial matched pair or general uniqueness is made.
