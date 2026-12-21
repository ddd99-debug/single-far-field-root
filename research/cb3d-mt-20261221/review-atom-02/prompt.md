Run_id: 20261221T070848Z_9ad8fb697e4d. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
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
. Proof:
# theorem thm:sharp-atom-physical-budget

## statement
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

## proof
The preliminary chapters through the arc prescription supply the actual receiver, sector, finite continuation and radiation arguments. Edge-critical proves the necessary implication at the endpoint and includes the general crossing argument. Later chapters build the converse sharpness examples; the operative choices of geometry, incident wave and finite coordinates are specified in sharp-close. All constants and formula numbers are local to chapters. The references to (K2) use the exact series explicitly supplied in sp7-helmholtz, and sharp-plan denotes only the scaled coordinates used here. For the singular tests the statement about failure at the endpoint concerns finite coefficient functionals in §§1–7, not point evaluation. The proofs below use upper and lower bounds at the stated frequency, not a replacement of physical scattering by a static model.

The following sections retain file handles to make the cross-references unambiguous. The coordinate $N$ is distinguished from an integer truncation count by context. A "pair" passes if the product of its two real readings is nonpositive. All substantive scattering and planar estimates used below are included. For orientation, the planar symbol and its rotated real part agree with S. N. Chandler-Wilde and D. P. Hewett, Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens (paper_id and arXiv id 1407.6863, theorem_id 3.1 and 1.7). In the three-dimensional wave-number-one setting the exact multiplier on test densities and the energy bound used here are stated and derived in illumination.md. The differentiated exterior equation and boundary condition are derived in induction.md, compare A. Kirsch, The domain derivative and two applications in inverse scattering theory (paper_id DOI 10.1088/0266-5611/9/1/005, theorem_id 2.1, no arXiv identifier used). Neither supplies the calibration or an extrapolation to an infinite block.



**mirror.md**

# A fixed real observation of the true exterior total

Take coordinates in which $p=e^{iKz}$ with $K>0$, $M(x,y,z)=(-x,y,z)$, $B=MA$. Use the exact hypotheses of the statement, the actual total $U_A$ throughout $G_A$, and one fixed scalar $|\eta|=1$. Write $E$ for the unbounded component of $G_A\cap G_B$. Reflection preserves this component, since it permutes the components, preserves boundedness and fixes the unique unbounded end. It preserves the incidence, the whole physical boundary condition, the operator and the outgoing condition. Exterior uniqueness gives $U_B(X)=U_A(MX)$ on $G_B$ and $F_B(\omega)=F_A(M\omega)$ in FF4.

On $E$ put $W=U_A-U_B$. It is homogeneous and outgoing. On every nonempty relatively open mirror patch in $E$, $W=0$ and $\partial_x W=2\partial_xU_A$. If
$$
 L_A=\Re(\eta\,\partial_xU_A)=0
$$
there, then $\Re(\eta W)$ has zero Cauchy data there. Tangential differentiation and $\partial_x^2=-K^2-\partial_y^2-\partial_z^2$ on solutions give zero full jet, hence vanishing on connected $E$ by interior analyticity. Thus $\eta W$ is purely imaginary on the whole exterior of a large ball. On every enclosing sphere its flux $\Im\int\overline W\partial_r W$ is zero. In the outgoing expansion this flux tends to $K\|F_A-F_B\|_2^2/(16\pi^2)$, by Sommerfeld and FF4. Consequently $F_A=F_B$ on the whole sphere by continuity. Conversely that equality implies $W=0$ near infinity by Rellich and throughout $E$ by continuation, so $L_A=0$ for every constant phase on every such patch. One can also see the last implication from the spherical harmonic coefficients in the exterior of a large ball: outgoing coefficients are multiples of $h_l^{(1)}(Kr)$ and their leading far-field factors are nonzero.

If $|A\triangle MA|>0$, one successful patch therefore yields a counterexample. No symmetry in $y$ is needed. Only with an extra suitable symmetry (in particular $JA=A$ for $J(x,y,z)=(x,-y,z)$) does $MA=MJA$ give a half turn. The same argument on a hidden disk stops at the real projection in its own connected component. There is no outgoing end there. The comparisons use neither the envelope solution nor a mixed half-space solution with Neumann data stipulated on the test plane. The latter would give a spurious success identically.

At a transverse exposed intersection, continuity from $E$ gives one common gradient. The whole-wall zero of each smooth total makes this gradient orthogonal to both tangent planes, hence zero. Both real components of the physical pressure there must vanish. Taking a phase to kill its real component alone does not rectify a nonzero pressure. At a nonempty open subdomain of either own fluid the two quadratures of the true total are real-linearly independent. A nonzero real combination otherwise vanishes throughout the own exterior by continuation. This is impossible on a ray to infinity parallel to the incident direction, since the corresponding sinusoid of amplitude greater than zero cannot be $O(r^{-1})$.

For physical $k,d$ put $s=K/k$, choose $P\in SO(3)$ with $Pe_z=d$, and use $sP A,sP B$. Composition with $P^\top X/s$ gives the actual fields, still with unit incident coefficient. Substitution in FF4 gives $s F(P^\top\omega)$. The projected derivative in direction $Pe_x$ acquires factor $s^{-1}$. All smoothness, connectivity, visibility, and inequalities of positive volume difference persist.


**sector.md**

# An all-length sector and a uniform budget for the actual data

We use the conventions of mirror.md. For this calculation $K=\kappa=1$, $b>0$, $v=u_x$, $a(u)=b\exp(v+v^2 h(u))$, $|h|\le1$ (strict inequality for the ordered template including poles). Take $P=b e_z$, $e=\cos\lambda\,e_z+\sin\lambda\,e_y$, $|\lambda|\le\pi/12$. We can rotate $P,e$ together in the mirror, leaving the physical incidence fixed. All the estimates concern one physical solution at a time.

## The body and the cone

The solid is positive radial with $b e^{-2}\le a\le b e^2$, so it and its own exterior are path connected and its whole wall is a smooth embedded sphere bounding the solid on one side. At $v>0$,
$$
 \log\frac{a(u)}{a(Mu)}\ge 2v(1-v).
$$
The ratio is strictly greater than one at $v=1$ too for $\|h\|_\infty<1$. Thus the two walls meet only at the indicated circle, the common exterior is radial outside their maximum and is connected, and the two open differences are connected bands, each diffeomorphic to an open hemisphere times $(0,1)$ under strict ordering. The symmetric difference has volume at least
$$
 v_0=\frac{2\pi b^3 e^{-6}}3(e^{9/8}-1)
$$
by integrating the radius cubes on $1/4\le v\le3/4$ and its mirror. Here that half-band has area $\pi$. At $P$ the tangent equation is $t=x$ in the coordinates of the prompt. All the tested points over $t>0$ lie on the visible mirror outside the circle. Spherical graphs in this class obeying $\|h\|_\infty\le 1-\epsilon$ and $\|h\|_{C^r}\le H_r$ for each $r$ with fixed finite bounds form a compact set for smooth convergence, by diagonal Arzelà–Ascoli. Any further closed constraints preserve compactness. This specifies a possible budget before any iteration, not a claim that relevant shapes fit every choice of bounds.

Here the angle alone would give only a local sector. In fact for every $u_0>0$ the entire closed cylinder
$$
 P+(u_0+\sigma)e+V,\qquad |\sigma|\le u_0/200,\quad V\perp e,\quad |V|\le0.59u_0
$$
lies outside both solids. Indeed write $Y$ for this point, $r=|Y|$, $V=V_xe_x+V_\parallel(-\sin\lambda\,e_z+\cos\lambda\,e_y)$. We have $r\ge b\cos\lambda+0.995u_0$ and
$$
\begin{split}
 r\log(r/b)&\ge r-b\ge 0.995u_0\cos\lambda-|\sin\lambda||V_\parallel|,\\
 r\log(a(Y/r)/b)&\le (1+0.59/0.995)|V_x|.
\end{split}
$$
The second bound holds also for the reflection. The strict inequality
$0.59\sqrt{(1+0.59/0.995)^2+\sin^2(\pi/12)}<0.995\cos(\pi/12)$ proves the assertion.

## Complex radius

For $z=u_0+i\zeta$ with $|\zeta|\le u_0/\sqrt3$, put
$$
 Q=(P+ze-Y)\cdot(P+ze-Y)=(H+i\zeta)^2+\ell^2
$$
using a bilinear dot and the axial and orthogonal components $H,\ell$ (the latter a length) of $P+u_0 e-Y$, $Y$ any real point of the wall. The cylinder excludes $H=0,\ell\le|\zeta|$, so $Q$ avoids $(-\infty,0]$. Also
$$
 |Q|=\sqrt{H^2+(\ell-|\zeta|)^2}\sqrt{H^2+(\ell+|\zeta|)^2}\ \ge (u_0/200)^2.
$$
Indeed either $|H|>u_0/200$ or $\ell>0.59u_0$. For the principal $R=\sqrt Q$, $|\Im R|\le|\zeta|$ follows from $|Q|\le H^2+\ell^2+\zeta^2$. Moreover $|P+u_0e-Y|\le|R|+|\zeta|$ by taking real parts, so $|Y_x|\le (1+200/\sqrt3)|R|$.

Write $q=\partial_\nu U_A$ with $\nu$ pointing into the fluid. Extension by zero into the body has distributional Helmholtz source $q\,dS$ by Green's formula, so
$$
 U_A=p-\int_{\partial A}\frac{e^{iR}}{4\pi R}q(Y)\,dS_Y
$$
in the fluid with real distance $R$. Here and below we use the uniqueness of an entire outgoing homogeneous wave (Green flux and Rellich). The plane contributes zero to $\partial_x$. With the complex $R$ above the absolute derivative kernel is at most
$$
 (1+200/\sqrt3)\frac{e^{|\zeta|}}{4\pi}(|R|^{-2}+|R|^{-1}).
$$
Compact interior subsets allow holomorphic integration. Put $a_1(z)=\partial_x U_A(P+ze)$ using this continuation, and
$$
 f_e(z)=\tfrac12(\eta a_1(z)+\overline{\eta a_1(\bar z)}).
$$
This is holomorphic, with the required real values. With the right half-plane principal cube root and $\tau(w)=1/(D+w^{1/3})$, any $D>0$ works here. We fix $D=1/4$ for the initial graph experiment. Since $|\zeta|\le1/(2D)$, $u_0\ge\sqrt3|\tau|/2$, $|\tau|^{-1}\le D+|w|^{1/3}$ and $|1+w|\ge\max(1,|w|)$, we have
$$
 \left\|g_e=\frac{f_e(\tau(w))}{1+w}\right\|_\infty
 \le C_{\rm ker}\|q\|_{L^1},\quad
 C_{\rm ker}=(1+200/\sqrt3)\frac{e^{1/(2D)}}{4\pi}
 \left[\left(\frac{400(D+1)}{\sqrt3}\right)^2+\frac{400(D+1)}{\sqrt3}\right]. \tag{S}
$$
For a general transverse wall at this angle only the small-radius version is asserted. Uniform $C^2$ charts with a common housing free from other sheets give a cylinder of axial and radial sizes $u_0/200,0.59u_0$ as above for sufficiently small $u_0$, since even the worst tangent plane clearance divided by $u_0$ is at least
$(0.995\cos\lambda-0.59\sqrt{1+\sin^2\lambda})/\sqrt2>0$.
Then take $1/D$ smaller than that chart scale. Change the schedule explicitly if changing $D$. No critical angle for an oblique ray has been used.

## Flux bound with no inverse discretization

One explicit (large) choice uniform even at internal resonances is as follows. Put $R_0=b e^2+1$, $T=R_0+1$, choose radial $\chi=1$ below $R_0$, zero above $T$, with cubic $1-3s^2+2s^3$, $s=r-R_0$, in between. Set $V=U_A-p+\chi p$, so $(\Delta+1)V=F=(\Delta\chi)p+2\nabla\chi\cdot\nabla p$, $\|F\|_2\le(9+3/R_0)(4\pi(T^3-R_0^3)/3)^{1/2}$. Test with
$$
 \mathcal M V=X\cdot\nabla V+(1-i\max(|X|,T))V .
$$
The divergence of $2\Re(\overline{\mathcal M V}\nabla V)+X(|V|^2-|\nabla V|^2)$ equals $2\Re(\overline{\mathcal M V} F)$ plus $|\nabla V|^2+|V|^2$ inside $T$, and $|\nabla V-i\hat X V|^2$ outside. This follows by the product rule, integrating piecewise across the two spheres where the field and first derivatives are continuous. The flux at infinity vanishes since $\partial_r V-iV,\nabla_{\tan}V=O(r^{-2})$, $\Re(\bar V\partial_r V)=O(r^{-3})$. The inner flux density is $-(X\cdot\nu)|q|^2$. Bounding the forcing by $2(2T+1)\|F\|_2$ times the interior energy square root and completing the square gives
$$
 \int_{\partial A}(X\cdot\nu)|q|^2\le(2T+1)^2\|F\|_2^2,\qquad
 \|q\|_1\le (2T+1)\|F\|_2
 \left(\int_{S^2}a(1+|\nabla_{S^2}\log a|^2)\,d\omega\right)^{1/2}.
$$
The last formula uses $dS/(X\cdot\nu)=a(1+|\nabla\log a|^2)\,d\omega$. Only a first derivative bound enters the latter constant.

## Physical continuity and the nested quantifier

Here are the analytic facts about changing the solid used below. On any fixed smooth member cut the exterior at a larger fixed sphere. Impose the exact outgoing Dirichlet-to-Neumann condition on the scattered part there. The spherical harmonic multipliers of the condition are $K(h_l^{(1)})'(KR)/h_l^{(1)}(KR)$, well-defined by the Wronskian, with positive imaginary part and equal to $-(l+1)/R+O(1)$ at high angular order by the fixed-argument Hankel expansion. Thus the $H^1$ variational form on the truncated domain, constrained by zero inner trace, is coercive up to compact terms (compact volume and boundary $L^2$ embeddings). Its homogeneous kernel vanishes by the imaginary part, outgoing extension and continuation. Fredholm inversion therefore applies. Small smooth changes are pulled back by a smooth near-identity diffeomorphism, equal to the identity away from the wall, obtained in a tubular collar by extending the normal graph change with a cutoff. The forms then converge in norm, and the inverse persists by Neumann series. Interior and smooth-boundary elliptic regularity give smooth convergence on smaller charts after pullback, by bootstrapping the difference equation with coefficients converging at every order. The same argument gives smooth dependence to any fixed finite order in smooth parameters, and analytic dependence in analytic parameters with fixed smooth spatial charts and an analytic family of pullback coefficients. Observations on a fixed exterior compact set may use pullbacks equal to the identity there. This also gives uniform bounds at any fixed order over a compact family. These facts require no simplicity condition for a bounded complementary spectrum.

For $j=2^m(2r-1)$ use the prescribed ray $\lambda_m=\pi/[12(m+1)]$, endpoints $\tau(2j),\tau(2j+1)$. Suppose that in **one** such compact class the simultaneous sign requirements up to $N$ are met for unbounded $N$. Pass to a single smoothly convergent subsequence. At each fixed $j$ the product of the two readings is continuous, hence nonpositive in the limit. This still works with violations whose positive parts tend to zero for each fixed $j$. By the intermediate value theorem each such interval gives one real zero $\xi_j\in[2j,2j+1]$ in the half-plane variable of that ray. These intervals are disjoint.

For a bounded holomorphic function $g$ on the right half-plane and any finite selection of distinct real zeros $\xi>0$,
$$
 |g(w)|\le\|g\|_\infty\prod_{\xi}\left|\frac{w-\xi}{w+\xi}\right|.
$$
Map the half-plane to a disk. Each factor has modulus tending to one uniformly towards the disk boundary. Divide by the finite product, remove the singularities, use the maximum principle on concentric disks and pass to the limit. For any fixed $w$ in the half-plane,
$$
 1-\left|\frac{w-\xi}{w+\xi}\right|^2=\frac{4\xi\Re w}{|w+\xi|^2}.
$$
Thus divergence of $\sum 1/j$ for that ray forces vanishing identically. It diverges on each prescribed class at fixed $m$. At $w=1$ the factor is bounded by $j/(j+1)$. With $c\le |g(1)|$, $C\ge\|g\|_\infty$ and $c>0$, a successful set on this ray must satisfy $\sum\log(1+1/j)\le\log(C/c)$.

Consequently in the limit the actual real projection vanishes on every specified ray. For each sufficiently small fixed positive length it is real analytic in the mirror angle on a common open interval containing the angles and their interior limit. It vanishes on that interval by analytic uniqueness, giving a visible open patch. Apply mirror.md. Conversely any exact mirror match in this class satisfies all the rows using just itself. No sign gap at a row is propagated into the limit. A finite set of initial omissions changes nothing. Different shape budgets for different $N$, or successes on moving rows with no limit condition at fixed $j$, would not give this conclusion.



**illumination.md**


# Finite simultaneous control by reflecting plates and a single plane

This auxiliary construction is for a *finite start* of the induction. The only incident field on any actual material is $p=e^{iz}$. The plane superpositions below describe a limit on a fixed compact set. They are never used as incident data on a final body. The limiting ideal plates will be thickened and joined at fixed positive dimensions before any infinite iteration. The starting idea of focusing with a single tilted disk came from the spectrum subproblem. Here we use weak demodulation to treat a finite array, including all multiple scattering. We work with $K=1$, $d=e_z$, $M(x,y,z)=(-x,y,z)$ and fix a point $P$ on the mirror.

## Finite controls needed

Take a fixed smooth compact receiver solid $C$ with connected exterior and closed boundary. Allow $C$ to depend smoothly on parameters in a sufficiently small closed box by smooth diffeomorphisms supported in a fixed ball. The field to be observed is the total field of this receiver inside a second fixed ball, with both balls initially far from the plates. We want to set, jointly,

* any finite jet of its complex physical pressure at $P\in\partial C$ in surface coordinates (the receiver chart there is fixed),
* finitely many values of $\partial_x U$ at distinct fixed fluid points, and optionally finitely many pressure jets at other distinct fixed wall points.

The plane responses of the central receiver alone for illuminations $e^{i\ell\cdot (X-P)}$ span this complex coordinate space even when $\ell$ ranges only over an open cap. Here jet coordinates are derivatives of the scalar normal trace in two wall coordinates, with no repetitions. We give details to avoid a spectral assumption on $C$. A complex annihilator gives a wall distribution $T$ and first derivatives of point masses $D$ at the exterior observation points (signed so that pairing with a field gives the claimed functional). Let $Z$ be outgoing with $(\Delta+1) Z=-D$ and exterior Dirichlet trace $T$. This is the free convolution $\Phi*D$, $\Phi=e^{i|X|}/(4\pi |X|)$, plus the solution for the residual Dirichlet trace. For smooth data, Green's formula and the scattered plane give
$$
 F_Z(-\ell)=\langle T,\partial_\nu U_\ell\rangle+\langle D,U_\ell\rangle
$$
for incidence $e^{i\ell\cdot X}$, where $\nu$ points from the solid into the fluid and the products are bilinear. Indeed the far field due to a homogeneous exterior solution with boundary data $T$ is $\int(T\partial_\nu p_\ell-p_\ell\partial_\nu Z)$, and the outgoing correction to $p_\ell$ removes the second term. For a dipole source, applying the exterior Green formula to that correction gives the additional evaluation of the scattered part, with the same sign as the free dipole term. Translation of the incident phase only multiplies each column by a nonzero factor.

For clarity about distributional data, one may construct the homogeneous solution by transposition. For a test function $f$ smooth with bounded support up to the wall, solve $-(\Delta+1)Y_f=f$, zero wall and outgoing. The cut-ball variational construction in sector.md and local elliptic estimates bound every fixed wall derivative of $\partial_\nu Y_f$ by finitely many norms of $f$. Define the solution paired with $f$ by $\langle T,\partial_\nu Y_f\rangle$. For smooth $T$ this is exactly Green's formula. Smooth approximations converging to $T$ in a sufficiently negative Sobolev space therefore give distributional convergence up to the boundary, smooth interior convergence by elliptic estimates, and convergence of outgoing fields off an enclosing sphere by the exterior representation. If the resulting homogeneous solution is zero in the open fluid, then $T=0$. In fact for any smooth wall test $g$ construct a smooth compactly supported $Y$ in the closed fluid with zero trace, normal derivative $g$, and $(\Delta+1)Y$ flat on the wall. The normal Taylor coefficients follow successively from the equation, and Borel extension with a collar cutoff realizes them. Its forcing is approximable in every finite smooth norm by tests supported in the open fluid, simply cutting it off in a shrinking collar. Hence $\langle T,g\rangle=0$. This argument suffices also with the smooth trace of $\Phi*D$ subtracted.

A zero pairing on a cap gives zero far field by real analyticity, then zero field off the observation points by Rellich and continuation. The distinct dipole singularities cannot be removable unless every coefficient vanishes. Now $T=0$ as just proved. This proves the span assertion, with complex coefficients. The same proof permits value observations with independent monopole coefficients. All the smooth receiver responses vary smoothly in the parameters near the reference solid.

## A planar estimate with its proof

Use a planar ellipse of the form $c+l\mathcal E$, with $l=\sqrt{L}$ large, and $\mathcal E$ a fixed bounded open ellipse in a two-plane. Translation identifies the plane with $\mathbb R^2$. The single-layer trace is convolution with the restriction of $\Phi$ and has Fourier multiplier
$$
 \sigma(\xi)=\frac{i}{2\sqrt{1-|\xi|^2}},\qquad
 \sqrt{1-|\xi|^2}=i\sqrt{|\xi|^2-1}\quad(|\xi|>1).
$$
Indeed damping by replacing 1 by $1+i\epsilon$ in the wave number, the Fourier transform in the plane reduces the equation for the fundamental solution to a one-dimensional ODE with derivative jump $-1$ and decaying branches. The limit follows by local integrability of the square-root singularity and rapid decay of the test transforms. Use the unitary Fourier transform for Plancherel, with phase $-i \xi\cdot X$.

Use the closure of test densities compactly supported in the open ellipse, with energy norm squared
$$
 \|b\|_{\mathcal S}^2=\int |\sigma|\,|\widehat b|^2.
$$
It controls the ambient $H^{-1/2}$ norm with an absolute constant. For any fixed finite ellipse it is equivalent to that norm on the closure: at bounded frequencies the Fourier transform is controlled by testing against a smooth cutoff times an exponential over the support, and at high frequencies the weights are comparable. The form with multiplier $\sigma$ has real part after rotation by $e^{-i\pi/4}$ equal to the squared norm divided by $\sqrt2$. Thus the single-layer trace equation $S b=-f$ is invertible in this space by Lax–Milgram. Its field is the outgoing potential with density $b$ and trace $-f$ on the ellipse. To see the field interpretation, the sheet distribution is locally $H^{-1}$ by the trace inequality. Convolution gives a locally $H^1$ field by elliptic regularity (equivalently subtract the Yukawa kernel to bound the local singular part), and smooth density approximation gives the trace form above. There is no boundary condition beyond the rim. For a fixed smooth density or distribution in this space the field is outgoing by the free-space formula outside a large ball. For the variational interpretation at a rim, see the thickening argument below.

Let the prescribed incoming trace on the plate be
$$
 f(c+lZ)=e^{il\beta\cdot Z}a_l(Z),\qquad |\beta|\le1,
$$
where $\beta$ is tangential, and $a_l$ belongs to a precompact smooth family on a fixed neighborhood of $\overline{\mathcal E}$. A smoothly extended and cut-off test has ambient $H^1$ norm at most $C l$, so $\|b\|_{\mathcal S}\le C l$. For each fixed $|\gamma|<1$ in the plane and smooth test $B$ on a neighborhood of that ellipse, as $l\to\infty$,
$$
 l^{-2}\left\langle b(c+Y), e^{-i\gamma\cdot Y}B(Y/l)\right\rangle
 =-\mathbf1_{\gamma=\beta}\,\sigma(\gamma)^{-1}
   \int_{\mathcal E} a_l(Z)B(Z)\,dZ+o(1).                      \tag{I1}
$$
The error is uniform for precompact smooth families of amplitudes and tests. We use a bilinear pairing with the displayed negative exponential.

Here are the details. For a fixed ambient smooth compactly supported $B$, the left-hand side is bounded in absolute value in the limit by $C\|B\|_2$, since $l^{-1}$ times the $H^1$ norm of its modulated rescaling approaches $(1+|\gamma|^2)^{1/2}\|B\|_2$. It is also bounded uniformly by $C\|B\|_{H^1}$. Every distributional limit is thus $L^2$ supported on the closed ellipse, with no rim mass. For $B$ supported strictly inside, test the equation with this modulated function and replace the multiplier of the density by $\sigma(\gamma)$. The error is at most $\|b\|_{\mathcal S}/l$ times
$$
 \left(\int_{\mathbb R^2}
 \frac{|\sigma(\gamma+\xi/l)-\sigma(\gamma)|^2}{|\sigma(\gamma+\xi/l)|}
 |\widehat{\overline B}(\xi)|^2\,d\xi\right)^{1/2}.
$$
This tends to zero. Near $\gamma$ use smoothness and dominated convergence. Outside a fixed smaller neighborhood, bound the quotient by $2|\sigma|+2|\sigma(\gamma)|^2/|\sigma|$, rescale, and use rapid decay against the locally integrable singularity and at most linear growth at infinity. The incoming term tends to zero for $\beta\ne\gamma$ by integration by parts, and otherwise gives the displayed integral. Density and the lack of rim mass prove (I1). Precompactness proves the uniform version by subsequences. The argument also applies to finite sums of the indicated carriers. It requires nongrazing for the tested outgoing direction only.

## Arrangement and two transfers

Choose finitely many distinct $\omega_j$ in an open cap inside $\{\omega_x>0\}$, and write $\ell_j=-\omega_j$, $n_j=(d+\omega_j)/|d+\omega_j|$, $\mu_j=n_j\cdot d=n_j\cdot\omega_j>0$. With scalar controls $\delta_j$ in fixed bounded intervals, take
$$
 c_j=P+(L+\delta_j)\omega_j,\qquad
 \mathcal E_j=\{Z\perp n_j:|\Pi_{\omega_j^\perp}Z|^2<2\alpha_j\},\qquad
 0<\alpha_j\le\pi .
$$
All plates have the same scale $l=\sqrt L$. Use the generic conditions below. At plate $j$ allow outgoing unit directions
$$
 b_{j0}=-\omega_j,\qquad b_{jk}=(\omega_k-\omega_j)/|\omega_k-\omega_j|,\quad k\ne j,\ k\ne0 .
$$
All are nongrazing. The tangent projection of any $b_{jk}$, $k\ne0$, differs from the tangent projection of $d$. The tangent projection of any $b_{jk}$ (including $k=0$) differs from that of any incoming $-b_{ji}$, $i\ne0,j$. These conditions hold on an open dense set of the finite tuples. For fixed $\omega_j$, varying a different direction varies the chord direction over an open part of the sphere, and equality of projections to a fixed plane has at most two preimages on the sphere. For the return $k=i$ the excluded equality requires the chord normal to the plane. These are proper closed exceptional sets away from collisions. The conditions are compatible with arbitrarily small perturbations of any prescribed finite list, including repetitions. We can also require that the direction from plate $i$ to the mirror of the center of plate $j$ in scaled coordinates,
$$
 \frac{M\omega_j-\omega_i}{|M\omega_j-\omega_i|},
$$
be nongrazing and have different tangential projection from $d$ at $i$. For $i=j$ this direction is $-e_x$ and is nongrazing. The possible equal projection would require $\omega_j=e_x$ or $d=-e_x$, both avoided. For different indices the same varying-direction argument applies.

Use the maximum of $l^{-1}\|b_j\|_{\mathcal S}$ as the array norm. A density bounded in this norm sends to another plate an incident wave of the form used in (I1), with carrier the tangential projection of the chord direction **at the receiving plate**. Its envelope is uniformly bounded with all derivatives on a fixed larger ellipse. Indeed, with $\Delta=\omega_k-\omega_j$, $b=\Delta/|\Delta|$ and $Z,W$ in fixed bounded sets, expand the distance as
$$
 |c_k+lZ-c_j-lW|
  =L|\Delta|+l b\cdot(Z-W)+ b\cdot(\delta_k\omega_k-\delta_j\omega_j)
  +\frac{|\Pi_{b^\perp}(Z-W)|^2}{2|\Delta|}+O(l^{-1}).
$$
All fixed-order derivatives in $Z,W,\delta$ obey that remainder on bounded sets. Thus after factoring the receiving carrier, the pairing defining the envelope has exactly the test form in (I1), including the normalization $L^{-1}=l^{-2}$, with smooth bounded test factors; the ambient $H^1$ test estimate is enough for boundedness. The same holds for a compact receiver with carrier $e^{-i\omega_j\cdot (X-P)}$ and no spatial rescaling of $X$. Here the quadratic term uses just $W$. All finite derivatives in the observation variables are controlled.

Let $T$ be the operator sending the array of densities to the array of responses to the other plates, using the inverse isolated equations with the negative incident sign. It is bounded independently of $L$. Moreover $\|T^2\|\to0$. Indeed the intermediate density is driven by a finite sum of chord carriers with precompact envelopes. By (I1) its contribution to the next incident trace has envelope tending to zero in any fixed smooth norm, since every incoming-outgoing pairing at the intermediate plate has different tangential projections. The conclusion is uniform under a bounded sequence of starting densities, by the derivative bounds just proved and compactness. Applying the inverse once more proves the claim. Hence $I-T$ has uniformly bounded inverse for large $L$ by $(I+T)(I-T^2)^{-1}$.

Let $a$ denote the isolated responses to $p$. Then $Ta=o(1)$ in array norm by the unequal projections of $d$ and the interplate directions. The exact array response to $p$ differs from $a$ by $o(1)$. All these estimates, including the $o(1)$ assertions about $T^2$ and $Ta$, hold with one parameter derivative in $\delta$. Indeed differentiated interplate kernels have the same carriers and bounded smooth amplitudes because only the $O(1)$ shifts are differentiated; the isolated inverse on the translated reference plane is independent of the shifts. Apply (I1) separately to each differentiated term. These arguments prove array inversion, without neglecting the return to an earlier plate.

## Exact feedback with the receiver

On fixed observation balls, the contribution of isolated plate $j$ is, with all fixed smooth norms and one shift derivative,
$$
 e^{id\cdot P+i(L+\delta_j)(1+d\cdot\omega_j)}
       (e^{i\alpha_j}-1)e^{-i\omega_j\cdot(X-P)}+o(1).             \tag{I2}
$$
Indeed the test direction at the plate is now $-\omega_j$, with the same tangent projection as $d$. The factor in (I1) is $-\sigma^{-1}=2i\mu_j$. Projection of the ellipse to the perpendicular disk has area Jacobian $\mu_j$. The remaining integral including the outgoing normalization is
$$
 \frac{2i\mu_j}{4\pi\mu_j}\int_{|Y|^2<2\alpha_j}
        e^{i|Y|^2/2}\,dY=e^{i\alpha_j}-1.
$$
In particular the shift derivative of its coefficient is that coefficient times $i(1+d\cdot\omega_j)$. The sign corresponds to sound-soft reflection.

An array of bounded norm sends a bounded smooth incident field into the central ball. The central receiver sends its response back with array norm $O(L^{-1})$. In fact its outgoing scattered field and first derivatives on the distant plates have pointwise size $O(L^{-1})$ times the norm of the incoming field on a fixed larger ball by the bounded-domain inverse and Green representation on a surrounding sphere. Testing the smoothly cut-off incoming trace on each plate costs only $O(l/L)$ in $H^1$. These estimates include first shape or shift derivatives, by the smooth inverse for the central solid and the uniform kernel bounds. Consequently the array equation with this feedback is a norm-small perturbation of $I-T$ and remains uniformly invertible. The feedback from the direct receiver response to $p$ has the same order. Its total density array still differs from $a$ by $o(1)$, including one parameter derivative. By construction the superposed field is a genuine outgoing correction with zero trace on the receiver and the plates. These calculations also show the central incident field is $p$ plus the sum in (I2) up to $o(1)$, with the same convergence of all the finite central observations, after the response of the central solid is taken. At the mirror of a plate center the true total has modulus $1+o(1)$: the receiver contribution is $O(L^{-1})$, the isolated array contributions are $o(1)$ by the additional generic direction conditions in (I1), and the error in array norm is $o(1)$. This is a separate test of the field, far from the illuminated receiver.

## Choosing the finite controls

Select a complex basis of the target columns in the open illumination cap by the span argument. First allow repeated directions in the **algebraic** superposition. Express the desired target minus the direct response to $p$ in this basis. Split each coefficient into a finite sum of complex numbers of modulus at most two and nonzero, and add cancelling pairs in both real and imaginary directions. Each number is the coefficient in (I2) for some $0<\alpha_j\le\pi$ and some shift modulo $2\pi/(1+d\cdot\omega_j)$. The phase derivatives of two such cancelling groups per direction give full real rank. This algebraic control does not require bounding the number of plates uniformly for all possible targets. Now perturb directions to meet all the generic conditions. Keep the phase at the center of each control interval equal to its previous value by a bounded choice of the central shift depending on $L$, using the new period. In relative shift variables the limiting finite-dimensional system is a small $C^1$ perturbation of the full-rank system. For any sufficiently large fixed $L$ the true receiver and plate system has the same property by (I2) and feedback. One may append independent real equations on the central geometry whose Jacobian in central shape parameters is invertible in the limit, provided their values and first derivatives converge there and they have zero limiting derivative in the shifts. The block derivative is triangular, with no restriction on the feedback of the central shape into the field observations.

In this and subsequent uses, finite-dimensional persistence at an invertible zero follows as follows. Fix an invertible square minor $J$, fixing other parameters at their reference values. On a sufficiently small closed ball around the zero the derivative multiplied by $J^{-1}$ differs from the identity by at most $1/4$. Under sufficiently small $C^1$ perturbations the difference is at most $1/2$ and the new center defect multiplied by $J^{-1}$ is less than half the radius. Subtracting the preconditioned map from the identity gives a self-map contraction with a regular zero. Thus all the nonzero small tolerances above can be chosen *before* choosing a final positive thickness. This argument is for a fixed finite system only.


**receiver.md**

# A right-angle receiver, the complete eigenspace and a physical finite start

We keep $M(x,y,z)=(-x,y,z)$ and $p=e^{iz}$ with $\eta=1$. Here $b$ will be chosen once by a spectral scaling. The new schedule will use $P=(0,0,b)$, $e_s=e_y$, $e_t=e_z$ and a fixed sufficiently large $D$. This separate test is not the $b=4$ computation.

## The central receiver

Start with a unit crossing circle and a positive radial graph $r=\exp(v+v^2 h(v))$, $v=u_x$, with $\|h\|_\infty<1$ and with $r=(1-v)^{-1}$ near zero. This is possible by cutting off the smooth remainder $[-\log(1-v)-v]/v^2$ there. Thus near the seam $r-X_x=1$, a paraboloid. Arbitrary small smooth axial perturbations of the protruding positive side away from the seam are allowed. Write $C$ for this receiver, $Q=MC\setminus\overline C$ for the negative-side room. The room is connected, Lipschitz with a transverse right-angle rim, and has smooth wall elsewhere, including its two axis poles. See sector.md for the elementary ordering argument. On a true mirror match $U_C|_Q$ would vanish at its whole boundary: the inner face has the original condition and the outer face is adjacent to the connected common exterior. It belongs to $H^1_0(Q)$ by the trace theorem. Its two real components are linearly independent by mirror.md, so a double or higher Dirichlet eigenvalue at one is necessary. The same argument applies after the positive-side additions below since the common exterior remains connected.

There is a choice of the axial shape for which the first eigenvalue in azimuth $m=1$ (angle around the $x$ axis) has real multiplicity exactly two in the **full** room, separated from every other eigenvalue. Indeed in the meridian the form for $m\ge0$ has weight $\rho=(y^2+z^2)^{1/2}$ and potential $m^2/\rho^2$. Take the actual Fourier subspaces in $H^1_0(Q)$, including regularity at the axis. For $m\ge1$ the form domains for their radial factors agree: finite angular energy permits cutting off near $\rho=0$ at vanishing cost by the bound on $\int |f|^2/\rho$. Interior smooth functions away from that axis are a common core. Their ground levels increase strictly with $m\ge1$, since $\rho$ is bounded above. The meridian ground state is simple and positive there. Taking absolute value preserves its Rayleigh quotient, and the interior strong maximum principle gives strict positivity on the connected open meridian. A real ground state changing sign is therefore impossible, giving simplicity by orthogonality. Only $m=0$ can coincide.

Here is a way to remove even a multiple accidental coincidence with $m=0$. Use an outward axial bump on the outer cap of the room near its axis pole (induced from the protruding part of $C$). Let its speed there be $\chi(\rho/\delta)$ for a fixed smooth nonnegative cutoff, constant one near zero and supported below one. The first variation matrix on a normalized real eigenspace is
$$
 -\int h_{\rm out}\,\partial_n \phi_i\,\partial_n\phi_j\,dS .
$$
For use also below, this formula follows by pulling the Dirichlet energy and mass forms back under the moving diffeomorphism. Their difference at the eigenvalue differentiates to the integral of
$$
 (\operatorname{div}X)(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -\nabla\phi_i\cdot(DX+DX^\top)\nabla\phi_j .
$$
Integrating the divergence of $X(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -(X\cdot\nabla\phi_i)\nabla\phi_j-(X\cdot\nabla\phi_j)\nabla\phi_i$ gives the formula, as the motion is supported off the rim. A separated cluster is followed by the finite-rank contour projection of the pulled-back Dirichlet resolvent, smooth by inversion of the coercive shifted form and its resolvent on a fixed contour. Project the initial real basis and orthonormalize with the varying mass Gram matrix. On this space the derivative of the energy matrix is exactly the preceding form difference by differentiating the normalization. This proves the splitting formula (the eigenvalue slopes are the eigenvalues of the derivative matrix by the finite matrix norm estimate).

For $m=0$ the wall derivatives are constant plus $O(\rho^2)$ at the pole by smoothness and axial symmetry. Thus at most one magnitude of the negative bump matrix is of order $\delta^2$, all others are $O(\delta^6)$ by restricting to the kernel of evaluation of that constant. If the evaluation is nonzero, the largest magnitude is bounded above and below by positive multiples of $\delta^2$, by testing any eigenvector with nonzero value of that functional. For $m=1$ the normal slope has the nonzero leading form $a\rho\cos\phi$ or $a\rho\sin\phi$ at the pole. To justify nonvanishing, divide the positive meridian factor by $\rho$ and use
$$
 (\partial_x^2+\partial_\rho^2+3\rho^{-1}\partial_\rho+\lambda)(f/\rho)=0.
$$
The quotient is smooth even in $\rho$ up to this wall in the five-dimensional rotational lift. This follows by taking a smooth extension near the pole and projecting to angular order one, then Taylor expanding in $y,z$ to arbitrary order: only $\rho$ times even powers remain, with smooth remainders at every fixed derivative order. The meridian wall is a smooth graph in $\rho^2$ at the pole. The quotient is positive inside off axis, hence strictly positive inside also on axis by the strong minimum principle for a nonnegative superharmonic solution. Its outward derivative at the pole is nonzero by the interior-ball Hopf lemma. Consequently the common $m=1$ variation has magnitude comparable with $\delta^4$. Choose $\delta$ small and then a small nonzero bump magnitude. This separates $m=0$ without splitting the two angular partners. Scaling all lengths by $b=\sqrt{\lambda_1}$, where $\lambda_1$ is the selected post-bump $m=1$ level, puts that level exactly at one. We now fix the circle, point and axes.

There are three further real shape parameters on the protruding face, off the rim, giving a nonsingular derivative onto the three independent entries of the symmetric $2$ by $2$ matrix minus the identity. Take bumps close to points of a common nonpolar latitude with azimuths $0,\pi/4,\pi/2$, where the meridian normal derivative is nonzero by Hopf's lemma. The outer products of $(\cos\phi,\sin\phi)$ span the symmetric matrices for these angles. The same holds for the integrals of sufficiently concentrated smooth bumps. Reserve a separate attachment disk. This sets up full spectral control including splitting. Neither an isolated pair of trial vectors nor a Rayleigh approximation substitutes for the contour projection.

## Legal thickening and simultaneous calibration

Choose $D$ once, large enough for the common tilted-ray cylinder and for all measurements to remain in a protected chart outside the receiver; here $D$ is independent of the positions of the distant plates. Choose a finite prefix of the specified sample pairs. Calibrate, for example, both components of $\partial_x U$ at every minus endpoint in that prefix, setting them to zero. We can also require any fixed finite list of the *other* real readings at distinct fixed points. The requisite independence is proved in illumination.md. Prescribe the following complex jet in physical orthonormal coordinates on the tangent plane of the receiver:
$$
 N=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,\qquad s=y,\qquad
 q(0)=0,\quad \partial_u q(0)=1+i,\quad \partial_s q(0)=0.          \tag{R1}
$$
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The relevant finite prescription will be specified in §1 of sharp-close.md. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.


Use here a fixed smooth parametrization by the sphere agreeing with the original radial map in a collar of the rim. The tree of additions replaces a disk by a smooth disk. A prescribed collar parametrization can be extended over a disk by interpolating increasing angular lifts to a rotation on a smaller concentric circle. Transport this same parametrization by the control diffeomorphisms.

**induction.md**

## The actual shape derivative and its scale

On a smooth wall with $\nu$ pointing toward the fluid, a real displacement field $\mathcal X$ induces speed $h=\mathcal X\cdot\nu$. For fixed fluid points the Eulerian derivative $V_h$ of the total is outgoing, solves the homogeneous equation and has whole-wall trace $-h q$. This follows by differentiating the pulled-back variational problem of sector.md, undoing the pullback at fixed interior points, and differentiating the zero trace. There is no incident derivative. In a height chart $N=H(u,s)$ a vertical variation $\delta H$ has $h=\delta H/\sqrt{1+|\nabla H|^2}$, and $dS$ cancels this denominator. Let $G(X,Y)$ be the outgoing zero-wall Green function with $-(\Delta_Y+1)G=\delta_X$, constructed by correcting the free kernel. The outgoing boundary term at infinity cancels in bilinear Green's formula; the outward normal of the fluid along the wall is $-\nu$. Thus
$$
 DL_X[\mathcal X]=-\Re\int_{\partial A} h(Y)q(Y)
                  \partial_{X_x}\partial_{\nu_Y}G(X,Y)\,dS_Y.          \tag{D1}
$$

**edge-exact.md**

## 1. True Green function and fixed-order estimates

Take $G$ satisfying $-(\Delta+K^2)G(\cdot,Y)=\delta_Y$, zero wall value and outgoing radiation. One can solve on a large truncated exterior with the exact outgoing spherical boundary operator. Its spherical harmonic multipliers at radius $R_*$ are $K(h_l^{(1)})'(KR_*)/h_l^{(1)}(KR_*)=-(l+1)/R_*+O(1)$. Indeed the outgoing radial solution is proportional to
$$
      \frac{e^{it}}{t}\sum_{j=0}^l
            \frac{i^j(l+j)!}{j!(l-j)!(2t)^j}
$$
by substitution. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They are at most one and tend to one at fixed $m$, giving convergence to $e^{-it}$ with first derivatives on compact intervals. The Wronskian with the conjugate rules out a positive real zero. Thus the form for $-\Delta-K^2$ on $H^1$ with zero inner trace is coercive plus compact, using the positive multiplier $(l+1)/R_*$ in the coercive part and compactness of the volume and trace embeddings into $L^2$. Its kernel is zero by outgoing flux and interior continuation. This gives the inverse bound for loads in the dual space. Inhomogeneous wall data use a lift. Green's function is obtained by correcting the free kernel, and $G(X,Y)=G(Y,X)$ by bilinear Green identity with cancellation of the outgoing flux at infinity.

The inverse bounds persist under small $C^1$ changes by pullback fixed near the outer sphere and the inverse perturbation series. Local fixed-order derivative bounds up to homogeneous walls on smaller charts follow from local $L^2$ bounds and fixed finite smooth chart bounds. In detail, flatten the wall, apply the energy estimate with a cutoff, then tangential difference quotients with the zero trace condition. The gradient of each quotient on a smaller patch is bounded by its $L^2$ norm and the previous energies times coefficient derivative bounds, by testing with the cutoff square times the quotient. The equation recovers the second normal derivative. Iteration and Sobolev embedding give the assertion at any fixed order with a finite increase in required smoothness. Smooth data can first be lifted with a vertical cutoff. For the actual total the forcing at the outer sphere is prescribed by the incident field. These estimates give in particular a uniform $C^2$ bound on that total. Pullbacks also give differentiability in finite smooth shape parameters by differentiating the form and its inverse.

Use scaled coordinates $X=(a,y)$ without changing the directions of the frame, $g(y)=H(ry)/r$, and $G_r(X,Y)=rG(P+rX,P+rY)$ in this frame. The scaled wave number is $Kr$. On fixed bounded **separated** sets in the scaled chart $G_r$ has uniform local $L^\infty$ bounds up to the wall. Indeed a scaled $L^2$ source of norm one in a bounded set corresponds to a physical load $r^{-2}f((\cdot-P)/r)$ of $L^{6/5}$ norm $O(r^{1/2})$. The inverse and Sobolev embedding give bounded scaled $L^6$ norm and Dirichlet energy for the solution. Local homogeneous estimates at separated targets give bounded evaluation. By duality this bounds the kernel in $L^2$ in the load variable. Use the homogeneous equation also in that variable by reciprocity to get pointwise bounds on smaller separated charts. The same argument with fixed physical separations controls kernels and their first derivatives at an enclosing sphere with an inner pole near $P$.





**arbitrary.md finite arc addition**


In addition to the complex prefix readings, take
$$
 \mathcal C=\{P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y):
                                         0\le\theta\le\pi/12\}.
$$
It is disjoint from the prefix, contained in the common visible chart, and at positive distance from the central wall and from its reflection. At the finite start we can ensure $\Re\partial_x U>3/4$ throughout $\mathcal C$ while keeping all the finite equations. Here are the details of the small addition to illumination.md.

For a fixed receiver, append to the finite complex pressure and point coordinates the entire restriction of $\partial_x U$ to $\mathcal C$, in the uniform norm. The span of the plane responses from the available open cap is dense in this product. In the annihilator proof of illumination.md an extra term is a finite complex measure on the arc applied to $\partial_x U$. The corresponding field is the integral of the source $x$ derivative of the Dirichlet Green function against this measure. It is locally integrable near the arc, since the free derivative singularity has order two in dimension three and the correcting term is smooth there. It gives the corresponding far-field pairing by the same Green identity. Rellich and continuation force the combined auxiliary field to vanish off the finite points and arc: removing a finite smooth compact arc and finitely many points leaves the connected three-dimensional exterior connected, by small polygonal detours or general position of paths. The point derivatives are therefore zero as in illumination.md. In a neighborhood of the arc the combined function is locally integrable and zero almost everywhere. Applying the operator distributionally implies the measure paired with $\partial_x$ is the zero distribution. Tests of the form $x f(y,z)$ times a cutoff, with $f$ arbitrary near the arc, give the zero measure. The wall part vanishes by the original argument. This proves the claimed density by separation.

Approximate the desired vector, including constant one on the arc, after subtracting the direct response. Correct the finite coordinates exactly by a previously chosen finite basis whose map into continuous arc functions is bounded. The further coefficient splitting, insertion of cancelling pairs for the finite derivative rank, and perturbation to generic positions use only finitely many directions. The response on the arc changes by arbitrarily little by continuity. In the plate limit and then in the positive-width construction, convergence on a fixed neighborhood of the arc controls the restriction uniformly. Thus retain the arc margin in the whole small finite calibration box. The independent failed reflected-wall test of receiver.md is also retained. The infinite small correction will leave $\Re\partial_x U>1/2$ on the arc. Here one may initially make the finite approximation error less than $1/16$.



**edge-critical**

# A real projected jet at the exact sector threshold

MT author manuscript. One physical Helmholtz experiment, not a claim of general CB uniqueness or a construction of equal traces. The historical input was HT spectrum-endpoint.md II. For the first estimate I use the cap idea in HT spectrum-germ.md §§2–4, spectrum-room.md §2, with details included here. I replace the large Carleman estimate by one complex line and fixed transverse derivatives. This proof does not use the factor-of-two improvement of HT I for a room with a controlled wall.

## 1. Statement and physical role

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

**Claim.** Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

For the mirror $M$ in the question let $B=MA$, with $M$ preserving the incident plane. In coordinates $(x,t,s)$ centered at $P$ with $x$ the mirror normal, $t$ the bisector and $s$ tangent to the seam, the same criterion is
$$
 J_{ab}=\partial_t^a\partial_s^b\partial_x\Re(\eta U_A)(0)=0
                        \quad(a,b\ge0).                   \tag{A2}
$$
Indeed covariance gives $U_B=U_A\circ M$ on its own exterior. All even-$x$ derivatives of $V$ vanish at $P$, and every odd-$x$ jet is obtained from the jet of $2\partial_x\Re(\eta U_A)$ by applying powers of $-\partial_t^2-\partial_s^2-K^2$. Boundary jets here exist by smooth Dirichlet regularity of the two individual fluids. The argument uses the open common wedge only. No identity in hidden fluid has been used. When $2\delta=\pi/2$ the exponent is $\alpha=2$.

## 2. Approximate analytic caps for the real projections

Work first on just one true own side with scalar field $u=\Re(\eta U_D)$, $D=A$ or $B$. Take $n_j=2^j$ and
$$
 r_j=\epsilon[n_j\log(e_0+n_j)]^{-1/\alpha}
$$
for a sufficiently small constant $\epsilon$. Consecutive ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by a constant smaller than one. With $h_j=T_{n_j-1}h$, one has
$$
 \sup_{|Y|\le r_j,\ Y\text{ real}}|h-h_j|\le C_1 e^{-c n_j},\qquad
 |h_j(Y)|\le C_1|Y|^2 \quad(|Y|\le 4r_j,\ Y\in\mathbb C^2).       \tag{A3}
$$
For the first inequality apply (A1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ on the real unit sphere has bound $C^{m+1}(m\log(e_0+m))^{m/\alpha}$ by (A1) at order $m$ restricted to rays and a limit at zero. Real polarization and complexification increase the bound by at most $2^m m^m/m!$. For $m\ge2$ factor out $|Y|^2$, bound the remaining powers of $|Y|(m\log(e_0+m))^{1/\alpha}$ by powers of $4\epsilon$, and sum. The polynomial losses after factoring the two powers are harmless.

Write $a$ for normal distance in these coordinates, with own fluid $a>h(Y)$. Extend $u$ smoothly through its wall on a fixed small chart. Only three bounded derivatives of this extension are needed for the cap comparison. For example in the flattened variable $a-h(Y)$ use on the negative side the Taylor polynomial through order three of $u$ in this variable. Denote this $C^3$ extension by $\tilde u$. On $D_j=B_{r_j}\cap\{a>h_j(Y)\}$, $(\Delta+K^2)\tilde u$ has supremum at most $C e^{-c n_j}$, since it vanishes in the true fluid and the discrepancy strip has that width. The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$.

Solve the homogeneous Helmholtz Dirichlet problem on $D_j$ with boundary value $\tilde u-b_j(Y)$ and denote its solution by $v_j$. This datum is the trace of an $H^1$ function and vanishes on the cap graph. The form with principal term $-\Delta$ is coercive on $H^1_0(D_j)$ by zero extension and the Poincaré inequality on the ball for large $j$. Comparing both signs against a sufficiently large constant times $e^{-c n_j}(2-|X|^2/r_j^2)$ gives
$$
             |v_j-\tilde u|\le C e^{-c n_j}\quad\text{on }D_j .    \tag{A4}
$$
The barrier has positive $(-\Delta-K^2)$ image at least $c' r_j^{-2}$ before multiplication, and comparison uses the same coercivity on positive parts. This argument does not differentiate small positional errors of the wall.

Here are the analytic estimates for these particular Dirichlet caps. On scaling by $r_j$ and flattening by $a/r_j=t+g(Y')$, $g(Y')=h_j(r_jY')/r_j$, the field in a fixed small half-ball $t>0$ satisfies
$$
 Lv=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_{Y'} v_t+
        \Delta_{Y'}v-(\Delta_{Y'}g)v_t+(Kr_j)^2v=0,\qquad v|_{t=0}=0 .
$$
The principal coefficients are uniformly small perturbations of the identity and all coefficient derivatives of order $m$ are bounded by $C_2^{m+1}m!$ by (A3) and Cauchy's formula. Squares in holomorphic expressions denote sums of squares without conjugation. The real form is also in divergence form. Interior-to-the-flat-face smoothness follows by tangential difference quotients and the equation, with a uniform first-order energy estimate from the bounded field. To specify, test against a cutoff square times the field on a larger half-ball for the first estimate. Testing the tangentially differenced equation against a cutoff square times the difference bounds its gradient in $L^2$ by the upper coefficient and derivative bounds and the previous local energy. Each tangential difference has zero trace on the flat face. Iteration and recovery of normal derivatives from $Lv=0$ give all fixed orders locally.

Let $\|\cdot\|_r$ be the $L^2$ norm on the concentric half-ball. For $r$ bounded below and $r+\lambda$ in a sufficiently small fixed half-ball and smooth $w$ vanishing on the flat face, 
$$
 \|D^2w\|_r\le C\big(\|Lw\|_{r+\lambda}+\lambda^{-1}\|Dw\|_{r+\lambda}
                   +\lambda^{-2}\|w\|_{r+\lambda}\big).
$$
Indeed cut off radially, extend oddly and apply $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. The odd extension belongs to $H^2$ since the traces of the first derivatives match. Absorb the principal perturbation before expanding the cutoff.

Fix a small $R_0$. For $R_0/2\le r<R_0$, order $m$, and $p$ normal differentiations, the estimates just given yield
$$
 \|\partial_t^p\partial_{Y'}^\beta v\|_r
     \le A B^m H^p m! (R_0-r)^{-m},\quad p+|\beta|=m.          \tag{A5}
$$
First choose $H$ large, then $B$ large and $A$ for the initial two orders. Induct on $m$ then $p$. For $p\le1$ use the second derivative estimate on a tangential derivative of order $m-2$ with $\lambda=(R_0-r)/m$. The gap shrink in smaller orders costs at most $(1-1/m)^{-(m-1)}\le e_0$. Dividing by the right side of (A5), the cutoff terms cost at most $C H^2(B^{-1}+B^{-2})$. The commutator terms cost at most $C H^2\sum_{l=1}^{m-2}(C_2/B)^l$, since $\binom{m-2}l l!(m-l)!\le m!$ and the derivative of the solution has at most two normal differentiations. For $p\ge2$, isolate the term with $p$ normal differentiations in the corresponding derivative of $Lv=0$ of order $m-2$ having $p-2$ normal differentiations. Its coefficient is at least one. Other top derivatives have fewer normal differentiations and so cost at most $C/H$. Coefficients are independent of $t$, so the smaller orders contribute at most $C/B+C\sum_{l\ge1}(C_2/B)^l$. This closes (A5).

Sobolev embedding on a smaller fixed half-ball gives pointwise bounds $C^{m+1}m!$ for derivatives, absorbing the fixed factorial shifts and $H^p$. Taylor expansion at zero converges to the solution on a smaller real half-ball by the remainder bound and extends holomorphically to a complex ball. Returning to ambient coordinates by the analytic change and rescaling gives $v_j$ on $|X|\le a_0 r_j$ in $\mathbb C^3$ with uniform bounds for a fixed $a_0>0$.

## 3. Coherence and the common-fluid estimate

On a complex ball of radius $a_1r_j$ with a sufficiently small constant $a_1$ one has
$$
                  |v_{j+1}-v_j|\le C e^{-c_1 n_j}.              \tag{A6}
$$
To see this, rescale by $r_j$. The difference on a fixed complex ball is uniformly bounded and on a small fixed real box $\lambda([1,2]\times[-1,1]^2)$ it is exponentially small by (A4), with the first coordinate the fluid normal. A polynomial of degree $m$ has supremum on the complex ball of radius $\lambda$ at most $C_*^{m+1}$ times its real-box supremum, with $C_*$ independent of $\lambda$. For example expand in the three rescaled Chebyshev bases. Each coefficient is bounded by eight times the supremum by cosine integration, each term on the complex ball is exponentially bounded in $m$ by the recurrence, and the number of terms is polynomial. The Taylor polynomial of the difference through degree $m$ misses the difference on both sets by at most $C(C'\lambda)^{m+1}$ by Cauchy's estimate. First arrange $C_* C'\lambda<1/2$, then choose $m$ the integer part of a small fixed multiple of $n_j$ so multiplication of the real error by $C_*^{m+1}$ still leaves exponential decay. This proves (A6).

Telescoping (A6) with Cauchy estimates gives convergence of every fixed derivative at zero and uniform bounds through any fixed order in the smaller complex balls. These limits are precisely the true one-sided jets. Indeed evaluate the Taylor expansions of $v_j$ and $u$ through each fixed order at $X=r_j V_0$ with $V_0$ in a small real box strictly on the fluid side. The fixed derivative tails in the telescoping sum are $O_m(e^{-c' n_j})$, and (A4) holds on the box. Comparing successive powers of $r_j$ identifies the homogeneous terms as polynomials on the open box.

Apply this to both scalar caps and subtract in common coordinates, taking common scale constants for the two caps. Denote the difference by $d_j$. By hypothesis all its coefficients tend to zero. On $|X|\le a_1 r_j/4$ the degree-$l$ term has modulus at most
$$
                C\sum_{m\ge j}e^{-c_1 n_m}(r_j/(2r_m))^l
$$
by telescoping from infinity with the one-variable Cauchy bound on each complex line. For $l\le\epsilon_1 n_j$ this is $O(e^{-c_1n_j/2})$ with $\epsilon_1$ small, since $\log(r_j/r_m)\le C(m-j)$ while $n_m=2^{m-j}n_j$. The tail of higher degrees in $d_j$ is exponentially small by the uniform analytic bound on its own scale. Thus $|d_j|\le C e^{-c_2 n_j}$ on a fixed shrink. At real own-fluid points in that shrink where a cap comparison falls just outside $D_j$, the strip width is $O(e^{-c n_j})$ by (A3). Both the cap and the physical field vanish on their respective graphs and have bounded first derivatives there, by (A6) on the cap side. This gives the same exponential bound for the difference at such points.

For each small $r$ choose the largest $j$ for which $r$ fits inside the final shrink of $r_j$. Then $r\asymp r_j$, $n_j\asymp r^{-\alpha}/\log(1/r)$. We have proved
$$
    \sup_{E\cap B_r}|V|\le C\exp[-c r^{-\alpha}/\log(1/r)].      \tag{A7}
$$
Only the real scalar solutions underwent the cap and subtraction steps. Their real difference need not be outgoing.

## 4. The one-line argument at the endpoint

Write $x_0=\Re z,\ y_0=\Im z$ for a scalar complex parameter $z$. Take
$$
 z=(D+w^{1/\alpha})^{-1},\qquad \Re w>0,                       \tag{A8}
$$
on the principal branch. Then $|z|<D^{-1}$. The disk of possible real singularities of the complex Helmholtz kernel on the segment from $x_0 e$ to $z e$ is
$$
 \mathcal B_z=\{x_0 e+v:v\cdot e=0,\ |v|\le |y_0|\}.
$$
This follows from simultaneous vanishing of the real and imaginary parts of the complex squared distance. Each of the two tangent planes has inward normal $n$ satisfying $n\cdot e=\sin\delta$. On all of $\mathcal B_z$ both plane heights are at least
$$
 x_0\sin\delta-|y_0|\cos\delta
   =|z|^2(\sin\delta\Re(1/z)-\cos\delta|\Im(1/z)|)
   \ \ge\ D |z|^2\sin\delta,                                   \tag{A9}
$$
since $|\arg(w^{1/\alpha})|<\delta$. The two true walls differ from their tangent planes by $O(|z|^2)$ on $B_{2|z|}$. Hence for $D$ large the entire closed tube of radius $4|z|^2$ about the disk belongs to the local common fluid. This proves clearance at the critical angle, not just in strictly smaller subsectors.

Use the Green formula for $V$ in the tube of radius $2|z|^2$ about $\mathcal B_z$, with the free kernel $\exp(iK\sqrt Q)/(4\pi\sqrt Q)$, $Q=(X-Y)\cdot(X-Y)$ without conjugation. The tube is convex and piecewise smooth, and its area is bounded independently of $z$. At a boundary point $Y=x_0 e+d e+v$, $v\perp e$, and $X=(x_0+i\sigma y_0)e$ with $0\le\sigma\le1$,
$$
 |Q|=\sqrt{d^2+(|v|-\sigma|y_0|)^2}
      \sqrt{d^2+(|v|+\sigma|y_0|)^2}\ge 4|z|^4.
$$
In fact the squared distance misses the nonpositive real axis since such a value would place $Y$ on the closed disk. Use the principal square root. The same tube and branch remain valid for a neighborhood of the segment. Real Green representation near the starting point and analytic continuation along the segment identify the germ at the endpoint. Nearby choices agree because either tube also works along sufficiently nearby segments and the real starting germs agree. Thus every ambient derivative of the resulting germ at $z e$ is a well-defined holomorphic function of $w$. No analyticity of either true wall was used here.

For each fixed multi-index $\beta$, differentiating the kernel and its source normal derivative loses only a fixed power of $|z|^{-1}$. The field on the tube boundary has bound (A7) with $r=2|z|$ and the first derivatives lose at most a further factor $C|z|^{-2}$ by the interior estimate on balls. The latter follows, for instance, by lifting $V$ to the harmonic function $e^{Kq}V$ with one extra real coordinate $q$. Therefore for the holomorphic continuation $F_\beta(w)=(\partial^\beta V)(z e)$,
$$
 |F_\beta(w)|\le C_\beta |z|^{-m_\beta}
      \exp[-c' |z|^{-\alpha}/\log(1/|z|)] .
$$
This is bounded on $\Re w>0$, and for large $|w|$ it is at most $C_\beta \exp[-c''|w|/\log|w|]$. The constants need not be uniform in $\beta$.

Such a bounded holomorphic function is zero. Indeed, otherwise take a real $w_0>1$ where it is nonzero. Map the unit disk to $\Re w>1$ by $w=1+(w_0-1)(1+\zeta)/(1-\zeta)$. For the composed function $f$ let $C_0>\sup|f|$. Circular averages of $\log(C_0/|f|)$ at radii below one are at most $\log(C_0/|f(0)|)$, by the mean inequality for $\log|f|$ (or factor out the finitely many interior zeros at radii avoiding zeros). By Fatou applied to this nonnegative integrand the same finite bound holds in the limit on the unit circle away from $\zeta=1$. But at $\zeta=e^{i\theta}$ near one the integrand is bounded below by $c/(|\theta|\log(1/|\theta|))$, a contradiction.

All derivatives of $V$ thus vanish at the same interior real point of the bisector, so analytic continuation gives $V\equiv0$ in $E$. The complex difference of the totals is outgoing because the prescribed incident terms cancel. Its fixed real projection is zero. Evaluating its FF4 expansion along $Kr=2\pi n$ and $Kr=2\pi n+\pi/2$ and multiplying by $r$ gives both quadratures of the FF4 difference zero. Conversely equal far fields imply equality on $E$ by the outgoing spherical expansion outside a large ball and continuation. Every derivative then agrees at the crossing by the smooth one-sided limits. This proves the claim.

## 5. Threshold check

The logarithm actually enters the divergent circular integral. A stronger loss cannot be justified by the local scalar equation and smallness alone. In a straight sector with complex transverse coordinate $Z=t+ix$ and edge variable $s$, take $w=Z^{-\alpha}$, $|\arg Z|\le\delta$, and
$$
          u=\cos(Ks)\Im\exp[-w(\log w)^{-\epsilon}],
          \qquad 0<\epsilon<1 .
$$
For small $|Z|$ this is a nonzero real Helmholtz solution odd in $x$. Indeed the transverse part is harmonic. For $w=T e^{i\theta}$ in the closed half-plane and $T$ large, the argument in the exponent before the minus sign is $\theta-\epsilon\arctan(\theta/\log T)$. Its cosine is at least $c_\epsilon/\log T$, the worst case being $|\theta|=\pi/2$. The modulus is bounded by $\exp[-c_\epsilon |Z|^{-\alpha}/(\log(1/|Z|))^{1+\epsilon}]$, and differentiation loses only polynomial factors. Thus the scalar solution is flat at the edge. It illustrates a limitation of the local sector proof. It is not a physical reflected scattering field and gives no counterexample with a weaker wall hypothesis.

**sp7-wedge**

# Weighted continuation of three-dimensional harmonic polynomials from a cut half-space

The missing angular wedge has opening \(\pi/2\). We use a **single complex line** in the direction \((1,-1,0)\). The two sloping sides of the relevant complex domain can be estimated from real balls in the two measured half-spaces. This gives the exponent \(2\) and the logarithmic threshold \(\lambda>1\), without a subharmonicity claim for the logarithm of a harmonic function in three real dimensions.

## 1. The estimate, including removal of low angular modes

Write \(X=(a,u,s)\in\mathbb R^3,\ R=|X|,\ a=\rho\cos\phi,\ u=\rho\sin\phi\), and let \(S(a,u,s)=(u,a,s)\). Use either pair
\[
\begin{array}{lll}
 \Phi(R)=R^2/\log^\lambda(e+R),&
 \Psi(R)=R^2/\log^{\lambda-1}(e+R),&\lambda>1,\\[2mm]
 \Phi(R)=R^\beta,&\Psi(R)=R^\beta,&1<\beta<2 .
\end{array}                                                       \tag{W1}
\]
Fix any \(\gamma>0\) and any \(L\ge0\). Let \(P\) be a finite sum of homogeneous harmonic polynomials, real or complex, with \(P\circ S=-P\). More generally the same estimates hold with either exchange sign. For \(\rho>L\) set
\[
         I_{\rho,L}=\{\phi\pmod{2\pi}:\rho\cos\phi<-L\}.
\]
At fixed \(\rho,s\) let \(\Pi_L\) be orthogonal projection on this interval in \(L^2(d\phi)\) onto the restrictions of \(1,e^{i\phi},e^{-i\phi}\). The operator is well defined on each such nonempty interval. We impose **no** uniform conditioning assumption on a basis as \(\rho\downarrow L\). Suppose that on the full circle \(P\) has zero modes \(0,\pm1\), at every \(\rho,s\). Put
\[
   E=P-\Pi_L P\quad(a<-L),\qquad
   N_{\gamma,L}(P)=
       \left(\int_{a<-L}|E(X)|^2 e^{-2\gamma\Phi(|X|)}\,dX\right)^{1/2}.
                                                                    \tag{W2}
\]
Here \(dX=\rho\,d\rho\,d\phi\,ds\); a convention with weight \(e^{-\Phi}\) in the squared norm corresponds to \(\gamma=1/2\). Write \(D=\Omega(\Omega^2+1)\) with \(\Omega=a\partial_u-u\partial_a=\partial_\phi\).

**Theorem.** For \(B\ge0\), \(h=B+L+5\) and every multi-index \(\alpha\),
\[
 \sup_{|X|\le B}\left(|\partial^\alpha P(X)|+
                          |\partial^\alpha DP(X)|\right)
 \le C_\alpha\,\exp(C\Psi(h))\,N_{\gamma,L}(P).                  \tag{W3}
\]
The constants depend only on \(\gamma\), the choice in (W1), and for \(C_\alpha\) also the specified derivative. In particular they are independent of the polynomial degree, \(L\) and \(B\). If no projection is subtracted in (W2), the estimate for \(P\) holds without the missing-mode assumption on \(P\). Control of \(DP\) without a missing-mode assumption follows as well by the same proof. For the estimate of \(DP\) in the projected version it is not necessary to assume the missing modes on the full circle. Their absence is used only to recover \(P\).

### Recovering a differentiated harmonic polynomial on the measured side

The angular vector field commutes with the Euclidean Laplacian and reverses sign under exchange of \(a,u\). Hence \(Q=DP\) is a harmonic polynomial with the opposite exchange parity. In the open set \(a<-L\) one has
\[
                             Q=D E                              \tag{W4}
\]
distributionally. Indeed \(D\) differentiates only the angular variable, and kills all three discarded harmonics on the interval. A test function compactly supported in this open set has no endpoint terms in those angular integrations. The projected function is locally square integrable by the slice contraction of the orthogonal projections, without estimates on its three coefficients. Fubini thus proves (W4) even near thin angular intervals. The polynomial \(P\) itself need not be replaced by a globally projected harmonic function.

Choose a fixed radial \(\psi\in C_c^\infty(B(0,1))\) of integral one. For \(X_a<-L-1\), the real harmonic mean identity and (W4) give
\[
 \begin{split}
       Q(X)&=\int Q(Y)\psi(Y-X)\,dY
               =-\int E(Y)D_Y\psi(Y-X)\,dY,\\
       |Q(X)|&\le C(1+|X|)^3
             \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)\right)
                                                  N_{\gamma,L}(P).
 \end{split}                                                       \tag{W5}
\]
The sign follows from \(\operatorname{div}\Omega=0\), so \(D^*=-D\). The cost of differentiating the translated smooth kernel is at most cubic in \(1+|X|\), by the linear coefficients of \(\Omega\). Reflection gives the same bound on \(X_u<-L-1\) because \(Q\) has definite exchange parity. In the unprojected estimate for \(P\) itself take \(Q=P\) in the mean identity and omit \(D\) on the right. This proves the real-side estimates in both versions. In what follows write \(N\) for the corresponding norm. We can assume \(N>0\) by the mean identity and positivity, or use the argument with any positive upper bound in place of \(N\) and then let that bound decrease to zero.

## 2. Real ball estimate for one complex direction

If \(Q\) is any harmonic polynomial and \(e_0\) any real unit vector, then for a real center \(C_0\), radius \(T>0\) and \(|\zeta|<T\),
\[
       |Q(C_0+\zeta e_0)|
           \le C(T-|\zeta|)^{-3/2}\|Q\|_{L^2(B(C_0,T))}.         \tag{W6}
\]
Here the left side uses the complex polynomial extension. To see this, expand about \(C_0\) in homogeneous degrees \(H_n\). Each is harmonic by degree comparison. Their restrictions to \(S^2\) are mutually orthogonal in different degrees by Green's identity on the unit ball, since the outward derivatives are \(nH_n\). For each degree, the squared norm of point evaluation on the sphere is constant by rotational invariance, and its integral is the dimension by expanding in an orthonormal basis. The dimension is at most \(2n+1\), because the value and normal derivative on one coordinate plane, homogeneous of degrees \(n\) and \(n-1\), determine a harmonic polynomial by the Taylor recursion. Therefore
\[
 |H_n(e_0)|^2\le\frac{2n+1}{4\pi}\|H_n\|_{L^2(S^2)}^2,\qquad
 \|Q\|_{L^2(B(C_0,T))}^2
      =\sum_n\frac{T^{2n+3}}{2n+3}\|H_n\|_{L^2(S^2)}^2 .
\]
Cauchy–Schwarz for \(\sum_n\zeta^n H_n(e_0)\) now gives (W6), using
\(\sum_{n\ge0}(n+1)^2 t^{2n}\le C(1-t)^{-3}\), \(0\le t<1\).
The one-real-direction condition in (W6) is essential for this simple ball argument.

## 3. A complex line whose boundary is controlled by those real balls

For a point \(X_0=(a_0,u_0,s_0)\), \(|X_0|\le B\), let
\[
 F(z)=Q(a_0+z,u_0-z,s_0)/N,\qquad z=x+i y,\qquad
              \mathcal W_h=\{|x|<h+|y|\}.
\]
On the left boundary \(z=-h-|y|+i y\), choose the real ball of center and radius
\[
          C_-=(a_0-h-2|y|,u_0+h+2|y|,s_0),\qquad T=2|y|+1 .
\]
The complex point of evaluation differs from \(C_-\) by
\((|y|+i y)(1,-1,0)\), hence by \(\zeta e_0\) with
\(e_0=(1,-1,0)/\sqrt2\) and \(|\zeta|=2|y|\). The gap in (W6) equals one. The **whole** real ball lies in \(a<-L-1\) since its largest first coordinate is at most \(a_0-h+1\le-L-4\). On the right boundary \(z=h+|y|+i y\) use
\[
          C_+=(a_0+h+2|y|,u_0-h-2|y|,s_0)
\]
and the same radius. The displacement is \((-|y|+i y)(1,-1,0)\) and the whole ball lies in \(u<-L-1\). Thus (W5)–(W6), including the ball volume factor, imply
\[
           \log^+ |F(x+i y)|\le C\Phi(h+|y|)
                                     \quad (|x|=h+|y|).           \tag{W7}
\]
For detail, on both balls and their unit neighborhoods the norm of the real argument is at most \(C_0(h+|y|)\) for an absolute \(C_0\). For \(t\ge5\), \(\sup_{r\le C_0t}\Phi(r)\le C\Phi(t)\). In the logarithmic case this follows by splitting at \(\sqrt t\) and comparing logarithms above it. All logarithms of the remaining polynomial factors are \(O(\Phi(t))\). The bound is thus uniform in the initial polynomial and \(B,L\). The equality of the complex-line distance with \(T-1\), made possible by the tangential shift of each center, is what gives slopes exactly \(1\) and \(-1\).

## 4. A shifted-sector maximum principle, with the global growth bound

In the upper part of \(\mathcal W_h\) put \(w=h-i z\), so that \(\Re w=h+y,\ |\Im w|<\Re w\). In the lower part put \(w=h+i z\), with \(\Re w=h+|y|\). Use a holomorphic function on this closed sector away from zero given by
\[
  H(w)=
  \begin{cases}
     w^2[\operatorname{Log}(A+w)]^{-(\lambda-1)},
                           &\text{in the logarithmic case},\\
     w^\beta,              &\text{in the power case}.
  \end{cases}
\]
Use principal branches and a fixed sufficiently large \(A>1\) depending only on \(\lambda\). There are constants \(c,C>0\) such that throughout \(\Re w\ge5,\ |\arg w|\le\pi/4\),
\[
            c\Phi(|w|)\le \Re H(w)\le |H(w)|\le C\Psi(|w|).      \tag{W8}
\]
For the power case use \(\cos(\beta\pi/4)>0\). For the other case let \(\mu=\lambda-1>0\), \(\theta=|\arg w|\), and \(\delta=|\arg\operatorname{Log}(A+w)|\). The two arguments have the same sign and \(0\le\delta\le\theta/\log A\), since \(|\arg(A+w)|\le\theta\) and \(\log|A+w|\ge\log A\). Take \(\log A\ge\max(1,\mu)\), so \(|\arg H|=2\theta-\mu\delta\) lies in \([0,\pi/2]\). For \(\theta\le\pi/8\) its cosine is bounded below by a positive constant. For \(\theta\ge\pi/8\), \(|\arg(A+w)|\) has a positive lower bound depending on \(A\) on this range because \(|w|\ge5\) and \(|\Im w|\ge |w|\sin(\pi/8)\). Consequently \(\delta\ge c_A/\log(e+|w|)\) by the arctangent formula. The angle of \(H\) stays at least \(\mu\delta\) away from \(\pi/2\) in absolute angle, and the cosine is at least \(c_{\mu,A}/\log(e+|w|)\). Since \(|\operatorname{Log}(A+w)|\) is comparable to \(\log(e+|w|)\), (W8) follows.

Let
\[
                  M=\max_{|x|\le h}\log^+ |F(x)|.
\]
On the base \(y=0,\ |x|\le h\) of either half-domain, \(2h\Re(1/w)=2h^2/(h^2+x^2)\ge1\). On the slanted boundaries (W7) and (W8) give a majorant \(C_1\Re H(w)\). Therefore throughout each half-domain
\[
          \log^+ |F(z)|\le C_1\Re H(w)+2h M\Re(1/w).             \tag{W9}
\]
Indeed the left side is subharmonic in this **one complex variable**. The right side is nonnegative harmonic and majorizes it on the indicated edges. On a remote horizontal cut \(y=\pm Y\), \(|w|\) is between \(h+Y\) and \(\sqrt2(h+Y)\). The lower bound in (W8) dominates the logarithm of any fixed polynomial there as \(Y\to\infty\). The cut height may depend on the polynomial, but \(C_1\) does not. Apply the maximum principle in the truncated half-domain and let the cut move out. This proves (W9).

On \(|y|=3h\) inside \(\overline{\mathcal W_h}\) the second term of (W9) is at most \(M/2\), and the first is at most \(C_2\Psi(h)\). On the slanted sides of the bounded region \(\mathcal W_h\cap\{|y|<3h\}\), (W7) likewise gives at most \(C_3\Psi(h)\). Apply the maximum principle once more, now across the base in this bounded region. It gives
\[
                      M\le C_4\Psi(h)+M/2 .
\]
Thus \(|F(0)|\le\exp(2C_4\Psi(h))\), yielding (W3) for \(Q\) without derivatives. In particular the constant at a fixed real point does not depend on the degree. The mechanism uses the logarithmic improvement on the angular sides of the sector, where the real part of \(w^2\) itself vanishes.

## 5. Inversion of the angular multiplier and all derivative bounds

At a full real circle the multiplier of \(D\) in mode \(m\) is \(im(1-m^2)\). Under the missing-mode hypothesis the inversion formula for the finite Fourier polynomial \(P\) gives
\[
      \|P(\rho,\cdot,s)\|_\infty
       \le \left(\sum_{|m|\ge2}\frac{1}{|m|(m^2-1)}\right)
                                  \|Q(\rho,\cdot,s)\|_\infty .   \tag{W10}
\]
Each circle lies on a sphere centered at zero. The estimate therefore recovers the supremum of \(P\) on the entire ball with a constant independent of degree. At the axis use continuity. In particular the inversion is **after** continuation of \(Q\) to full circles. Restricted-arc inversion with uncontrolled low-mode constants has not been used.

For any fixed derivative, use the harmonic mean identity on a real unit ball with the smooth kernel in (W5), now moving the derivative to the kernel. This uses the established supremum on the ball of radius \(B+1\). Since \(\Psi(h+1)\le C\Psi(h)\) for \(h\ge5\), (W3) follows. In particular it holds on the portions with \(a\le-2L\) as well as anywhere in the missing quadrant.

There is also a single bound for derivatives of all orders. For \(n=|\alpha|\ge1\) put
\[
  T_n=\begin{cases}
     \sqrt n\,\log^{(\lambda-1)/2}(e+n),&\text{logarithmic case},\\
     n^{1/\beta},&\text{power case}.
  \end{cases}
\]
For \(V=P\) or \(Q\) as permitted above, one has
\[
 \sup_{|X|\le B}|\partial^\alpha V(X)|
       \le C^{n+1} n! T_n^{-n}\exp(C\Psi(h))\,N.                  \tag{W11}
\]
Indeed (W6) on the real ball of radius \(2T_n\) about \(X\) bounds the complex polynomial \(V(X+\zeta e_0)\) on \(|\zeta|=T_n\) by a constant times its real supremum on that ball. The volume factor cancels \(T_n^{-3/2}\). Apply Cauchy's estimate in \(\zeta\), and use
\(\Psi(h+2T_n)\le C(\Psi(h)+\Psi(T_n))\), \(\Psi(T_n)\le C n\). These inequalities follow by comparing the larger argument to at most three times itself and, in the logarithmic case, using \(\log(e+T_n)\ge c\log(e+n)\). For mixed derivatives the polarization identity for a symmetric \(n\)-linear form bounds its norm on unit vectors by \(n^n/n!\) times its diagonal supremum. Indeed sum the diagonal values on \(\sum_{i=1}^n\epsilon_i v_i\), with signs \(\prod_i\epsilon_i\), over \(\epsilon_i=\pm1\), and divide by \(2^n n!\). The loss is at most \(e^n\) and is absorbed into \(C^{n+1}\).

In the logarithmic case one can thus replace \(n! T_n^{-n}\) by the larger quantity \(\sqrt{n!}\log^{-(\lambda-1)n/2}(e+n)\). Under the missing-mode hypothesis \(P\) and its first transverse derivatives vanish on the axis, by the constant and first angular Fourier coefficients of its Taylor expansion there. Hence on any ball of radius \(B\), \(|P(X)|\le C \rho^2\exp(C\Psi(h))N\), by (W3) for second derivatives.

## 6. Ordinary dilations and the small-radius form

For \(t>0\) let \(P_t(X)=P(tX)\). Dilation preserves both harmonicity and the angular frequencies. The interval \(I_{\rho,L}\) equals \(I_{t\rho,tL}\), so the projections transform exactly. Define the rescaled weight norm
\[
    N^{(t)}_{\gamma,tL}(P)^2
       =\int_{a<-tL}|P-\Pi_{tL}P|^2
                      e^{-2\gamma\Phi(|X|/t)}\,dX.
\]
Then \(N_{\gamma,L}(P_t)=t^{-3/2}N^{(t)}_{\gamma,tL}(P)\). For \(V=P,DP\), (W3) becomes
\[
      \sup_{|X|\le tB}|\partial^\alpha V(X)|
        \le C_\alpha t^{-3/2-|\alpha|}\exp(C\Psi(B+L+5))
                                       N^{(t)}_{\gamma,tL}(P).   \tag{W12}
\]
The same formula without any projection holds in the ordinary version. Conversely replacing \(t\) by \(1/t\) gives the precise relation in the opposite direction.

For \(0<t\le1\) one has the ordinary logarithmic-weight comparisons
\[
 \frac{t^{-2}}{(1+\log(1/t))^\lambda}\Phi(R)
       \le \Phi(R/t)\le t^{-2}\Phi(R),\qquad
 N_{\gamma/t^2,tL}(P)\le N^{(t)}_{\gamma,tL}(P)
       \le N_{\gamma/[t^2(1+\log(1/t))^\lambda],\,tL}(P).
                                                                  \tag{W13}
\]
Indeed \(\log(e+R)\le\log(e+R/t)\le\log(e+R)+\log(1/t)\). For the power weight the exact coefficient is \(\gamma t^{-\beta}\). In either case, as \(t\downarrow0\) the right side norm in (W12) can be bounded by the ordinary norm \(N_{\gamma_0,tL}(P)\) for any fixed \(\gamma_0>0\), once \(t\) is sufficiently small. If only ordinary unscaled weights are needed, applying (W3) directly with \(B,L\) replaced by \(tB,tL\) has constants uniformly bounded as \(t\downarrow0\), without the dilation prefactor in (W12). For a fixed weight the measured norm at a smaller cutoff dominates the one at a larger cutoff, since the squared residual on each arc is the minimum squared error over the three low harmonics and the larger arc contains the smaller one.

For clarity, shrinking a near-origin **inverted** region is a different operation. With \(Y=X/|X|^2,\ r=|Y|\), set \(\widetilde P(Y)=r^{-1}P(Y/r^2)\). The cutoff \(a<-L\) becomes \(Y_a<-Lr^2\), which for \(L>0\) is a ball of radius \(1/(2L)\) tangent to the origin. The exact ordinary weighted integral is
\[
 N_{\gamma,L}(P)^2
  =\int_{Y_a<-Lr^2}
          |\widetilde P(Y)-\Pi_{Lr^2}\widetilde P(Y)|^2
                       r^{-4}e^{-2\gamma\Phi(1/r)}\,dY .         \tag{W14}
\]
Here the projection uses the transverse radius of \(Y\) and the indicated cutoff at fixed transverse radius and axial coordinate, hence fixed \(r\). Inversion preserves the azimuth. The factor follows from \(dX=r^{-6}dY\) and \(P(X)=r\widetilde P(Y)\). Thus a tangent ball of radius tending to zero corresponds to \(L\to\infty\), with the factor in (W3) at fixed \(B\) bounded by \(C\exp(C\Psi(L+5))\). The logarithmic weight in (W14) is exactly \(\exp[-2\gamma/(r^2\log^\lambda(e+1/r))]\). Fixed algebraic powers of \(r\) can be absorbed near zero by changing \(\gamma\) by an arbitrarily small positive amount, because \(\Phi(1/r)/\log(1/r)\to\infty\). Such absorption does not change the logarithmic exponent \(\lambda\).

## Scope

The preceding result is an estimate for harmonic polynomials and their limits in the specified spaces. It cannot by itself substitute for an argument relating those polynomials to actual Helmholtz boundary data. Missing modes of \(P\) are necessary for the projected norm to control \(P\) itself: \(a-u\) is already an antisymmetric harmonic counterexample without that hypothesis. The estimates do not assert the logarithmic weight conclusion at \(\lambda=1\).

**sp7-helmholtz**

# Anisotropic continuation and the exact radial Helmholtz factor in the projected norm

This note uses the real-ball complex-line and shifted-sector estimates (W6)–(W9) of **sp7-wedge.md**. The radial factor is exactly (K2) in **../mt-20261221/kelvin-01.md**, with its index \(n\) equal to the homogeneous degree. The test space, angular projection, transverse weight and radial cutoff are specified here independently.

## 1. Statement

Use coordinates \(X=(a,u,s)\), \(a=\rho\cos\phi,\ u=\rho\sin\phi,\ R=|X|\), and take either pair \((\Phi,\Psi)\) of (W1), in particular \(\Phi(R)=R^2/\log^\lambda(e+R)\), \(\Psi(R)=R^2/\log^{\lambda-1}(e+R)\), \(\lambda>1\). Fix \(\gamma>0\), including \(\gamma=1\). The measured region and weight are
\[
 \mathcal A=\{a<0,\ R\ge1\},\qquad
 w(X)=\exp\!\left[-\gamma\Phi(R)-\frac1{\sqrt\rho}
                                -\frac1{\sqrt{-\cos\phi}}\right].
                                                                  \tag{H1}
\]
On \(I=(\pi/2,3\pi/2)\) let \(\Pi\) be orthogonal projection in
\(L^2(I,e^{-2/\sqrt{-\cos\phi}}d\phi)\) onto the span of \(e^{im\phi}\), \(|m|\le2\). Let \(J=1-\Pi\), acting at each \(\rho,s\). For a function \(f\) on \(\mathcal A\) write
\[
                  \|f\|_w=\|w f\|_{L^2(\mathcal A,dX)},\qquad
                  \mathcal N(f)=\|J f\|_w.                       \tag{H2}
\]
Then \(J\) is a contraction in \(\|\cdot\|_w\). The angular measure and interval are fixed. For functions defined off the measured set as well, \(J\) commutes with positive dilation in the sense of the same angular operation at the dilated slice. A value of \(J f\) on an unmeasured slice is **not** controlled by (H2) without further argument.

Take any finite harmonic polynomial \(P=\sum_{n\ge0}P_n\) in \(\mathbb R^3\) with homogeneous terms of degree \(n\), satisfying
\[
             P(a,u,s)=-P(u,a,s),\qquad
        [e^{im\phi}]P(\rho,\phi,s)=0\quad(|m|\le2)
\]
on every **full** circle. All the \(P_n\) have the same parity and gap by scaling and degree comparison. The result holds equally for the other exchange sign. Define
\[
 \begin{split}
           \mathcal H_\kappa P(X)&=\sum_n P_n(X)S_n(\kappa/R),\\
              S_n(z)&=\sum_{j\ge0}\frac{z^{2j}}
                    {2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
 \end{split}                                                       \tag{H3}
\]
All the integer odd factors in the denominator are nonzero. The series is absolutely bounded by \(\exp(|z|^2/2)\).

**Theorem.** There are constants \(C,\kappa_0>0\), independent of the degree of \(P\), such that for \(|\kappa|\le\kappa_0\),
\[
 \begin{split}
       \mathcal N((\mathcal H_\kappa-1)P)&\le C|\kappa|^2\mathcal N(P),\\
 (1-C|\kappa|^2)\mathcal N(P)&\le\mathcal N(\mathcal H_\kappa P)
                              \le(1+C|\kappa|^2)\mathcal N(P),
                  \qquad C\kappa_0^2\le1/2 .                     \tag{H4}
 \end{split}
\]
In particular the measured norms are equivalent. For every multi-index \(\alpha\), every \(B\ge0\) and \(|\kappa|\le\kappa_0\),
\[
    \sup_{|X|\le B}|\partial^\alpha P(X)|
        \le C_\alpha e^{C\Psi(B+5)}\mathcal N(P)
        \le 2 C_\alpha e^{C\Psi(B+5)}\mathcal N(\mathcal H_\kappa P).
                                                                  \tag{H5}
\]
The estimates are for the original harmonic polynomial and the measured norm of the exact singular probe. They do not bound the singular probe through \(R=0\).

## 2. The near-axis estimate with an arbitrarily small loss in the axial exponent

Set \(N=\mathcal N(P)\). We first prove, for every \(\epsilon>0\),
\[
  |P(X)|+|Q(X)|\le C_\epsilon N
       \exp\big[(\gamma+\epsilon)\Phi(|s|)+C_\epsilon\Psi(\rho+5)\big],
       \quad Q=\Omega(\Omega^2+1)(\Omega^2+4)P .                   \tag{H6}
\]
The separation of \(|s|\) from \(\rho\) in this bound is essential.

The polynomial \(Q\) is harmonic with opposite parity, by the angular commutation and exchange rules in **sp7-wedge.md**. On the open part of \(\mathcal A\), it is the same fifth-order operator applied to \(J P\), in the sense of distributions, because the five discarded angular modes are killed on the open interval. No derivative of the angular weight enters this identity. As in (W5), testing with a unit-radius radial mean kernel in ordinary Lebesgue measure gives for \(a<-3\)
\[
   |Q(X)|\le C(1+\rho)^5
           \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)
                                     +C\sqrt{1+\rho}\right)N.     \tag{H7}
\]
Indeed on this ball \(Y_a<-2,\ |Y|>1\), and its transverse radius is in \([2,\rho+1]\). The two additional inverse weight exponents are bounded by \(1+\sqrt{(\rho+1)/2}\). Derivatives of the kernel with the angular vector field have cost \(C(1+\rho)^5\). Reflection gives (H7) also on \(u<-3\). In particular \(N=0\) forces \(Q=0\) and then \(P=0\) by the full-circle gap. Assume \(N>0\) below.

For fixed \(\epsilon>0\) the elementary radial inequality
\[
         \gamma\sup_{0\le v\le r+t}\Phi(v)
             \le(\gamma+\epsilon)\Phi(r)+C_\epsilon(1+\Phi(t)),
                         \qquad r,t\ge0,                          \tag{H8}
\]
holds for both weights. In the logarithmic case \(\Phi\) is eventually increasing, and
\(\Phi((1+\eta)r)\le(1+\eta)^2\Phi(r)\). The same inequality holds for the power case. Take \(\eta>0\) sufficiently small and split into \(t\le\eta r\) and \(t>\eta r\), using boundedness on the initial compact interval in the first case and \(r+t\le(1+\eta^{-1})t\) in the second.

For a target \(X_0=(a_0,u_0,s_0)\) set \(h=\rho_0+5\), \(\rho_0=\sqrt{a_0^2+u_0^2}\). Use the line \((a_0+z,u_0-z,s_0)\), \(z=x+i y\), and the balls of **sp7-wedge.md** §3 on \(|x|=h+|y|\). These balls are in \(a\le-4\) or \(u\le-4\), respectively. All their points and unit neighborhoods have transverse radius at most \(C_0(h+|y|)\) and norm at most \(|s_0|+C_0(h+|y|)\). Apply (W6) to \(Q\) and use (H7)–(H8). The complex polynomial
\[
           F(z)= e^{-(\gamma+\epsilon)\Phi(|s_0|)}
                                  Q(a_0+z,u_0-z,s_0)/N
\]
satisfies \(\log^+|F|\le C_\epsilon\Phi(h+|y|)\) on those sloping sides. In fact the polynomial factors, ball volume and extra \(C\sqrt{h+|y|}\) in the logarithm all fit this bound. The shifted-sector argument (W8)–(W9) now gives \(\log^+|F(0)|\le C_\epsilon\Psi(h)\). The inverse symbol of the fifth-order angular operator is
\[
          \frac{1}{im(1-m^2)(4-m^2)}\qquad (|m|\ge3),
\]
which is absolutely summable. As in (W10) the full-circle supremum of \(P\) is bounded by a constant times that of \(Q\), and the right side of (H6) is constant on that circle. This proves (H6) also on the axis by continuity.

Taking \(\epsilon=1\) gives the first bound of (H5) for the values. Use a differentiated smooth radial mean kernel for fixed derivatives. The all-order version (W11) also holds with \(N\) since its proof uses only the resulting real ball supremum estimates. For later use, on real arguments,
\[
                         |P_n(X)|\le C N (R/2)^n.                \tag{H9}
\]
Indeed apply (W6) on the ball of radius four centered at zero, using the just proved bound there, and Cauchy's estimate on \(|\zeta|=2\) along each real unit direction.

## 3. Dilations on the measured exterior, including the thin axial region

For \(0<t\le1\) and \(j\ge1\), we claim
\[
 \left\|\mathbf 1_{\{tR\ge1\}}\,R^{-2j} J[P(t\,\cdot\,)]\right\|_w
                            \le C t^{2j-1/2}N .                  \tag{H10}
\]
The indicator and all additional cutoffs used here depend only on \(\rho,s\) and thus commute with \(J\).

We use the radial gain, for some \(c_0>0,\ R_0\ge2\),
\[
            \gamma(\Phi(R)-\Phi(tR))\ge c_0(1-t)\Phi(R)
                           \quad(R\ge R_0,\ tR\ge1).              \tag{H11}
\]
Indeed \(\Phi(v)/v\) is eventually increasing for both weights. If \(tR\) is in that final range, \(\Phi(tR)\le t\Phi(R)\). Otherwise \(\Phi(tR)\) is bounded independently, and one takes \(R_0\) large enough to ensure \(\Phi(tR)\le\Phi(R)/2\) in this case.

Fix \(\eta=c_0/2>0\). First restrict to
\[
                   (t\rho)^{-1/2}\le \eta\Phi(R).
\]
Since the angular weight is unchanged, there is a uniform bound
\[
       \frac{w(X)}{w(tX)}
       =\exp\!\left[-\gamma(\Phi(R)-\Phi(tR))
                              +(1-\sqrt t)(t\rho)^{-1/2}\right]
       \le C t .                                                  \tag{H12}
\]
For \(R\ge R_0\) the exponent is at most \(-c_0(1-t)\Phi(R)/2\). This gives the desired bound at \(t\ge1/2\), and at \(t<1/2\) use \(R\ge1/t\) and \(e^{-c_0\Phi(R)/4}\le C/R\). For \(R\le R_0\) use the bounded exponent on the restricted set and \(t\ge1/R_0\). Changing variables to \(tX\) now gives (H10) on this part: the volume norm costs \(t^{-3/2}\), the radial power gains \(t^{2j}\) and (H12) gains \(C t\). The new points are in the measured region and \(J[P(t\,\cdot\,)](X)=(JP)(tX)\).

On the remaining set
\[
                   (t\rho)^{-1/2}>\eta\Phi(R),\qquad tR\ge1,
\]
the ratio in (H12) can be unbounded. Instead \(t\rho\) is bounded by a fixed constant, since \(\Phi(R)\) is bounded below positively for \(R\ge1\). The near-axis bound (H6) gives
\[
        |P(tX)|\le C_\epsilon N\,\exp((\gamma+\epsilon)\Phi(tR)).
\]
Here \(\Phi(t|s|)\le\Phi(tR)+C\) by eventual monotonicity. Choose \(\epsilon>0\) small depending on \(c_0,\eta\). At \(R\ge R_0\) and \(t\le1/2\), (H11) absorbs \(\epsilon\Phi(tR)\) with at least \(c_0\Phi(R)/4\) remaining, since \(\Phi(tR)\le\Phi(R)\). At \(R\ge R_0\) and \(t\ge1/2\) use
\[
                      \rho^{-1/2}=\sqrt t\,(t\rho)^{-1/2}
                                     >\eta\Phi(R)/\sqrt2 .
\]
This term in the original weight absorbs \(\epsilon\Phi(tR)\) with a positive multiple of \(\Phi(R)\) left. Thus, adjusting constants on \(1\le R\le R_0\),
\[
                       w(X)|P(tX)|\le C N e^{-c\Phi(R)} .         \tag{H13}
\]
The right side is square integrable in the three real variables uniformly in \(t\). The weighted angular projection \(J\) is a contraction on each such slice. As \(R^{-2j}\le t^{2j}\), this part is bounded by \(C t^{2j}N\), completing (H10). In particular no use of a pointwise bound with the full isotropic exponent \(\Psi(R)\) has been made at large \(|s|\) in the small transverse region.

## 4. Exact summation of the singular radial corrections

For \(j\ge1\), write \(P_{\ge j}=\sum_{n\ge j}P_n\), \(P_{<j}=P-P_{\ge j}\). We need the full range including \(tR<1\):
\[
                  \mathcal N(R^{-2j}P_{\ge j}(t\,\cdot\,))
                          \le C t^j N,\qquad 0<t\le1 .            \tag{H14}
\]
When \(tR<1\), (H9) gives \(|P_{\ge j}(tX)|\le C N(tR)^j\). When \(tR\ge1\), (H9) gives \(|P_{<j}(tX)|\le C N(tR)^j\), by summing the factors \(2^{-n}\). For each of these estimates multiply by \(R^{-2j}\), use \(R\ge1\), and apply angular contraction. The resulting \(\mathcal N\) bound is \(C t^j N\) since \(\|1\|_w<\infty\). The remaining full-polynomial term on \(tR\ge1\) is bounded by (H10) and \(2j-1/2\ge j\). This proves (H14).

For \(n\ge j\) the exact denominator identity, by \(j-1\) integrations by parts, is
\[
 \frac{1}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
   =\frac{2^{-j}}{(j-1)!}
          \int_0^1 t^{n-j-1/2}(1-t)^{j-1}\,dt .                 \tag{H15}
\]
The exponent is \(n-j-1/2\) because the degree in (H3) is \(n\) itself. Consequently the norm of
\[
             R^{-2j}\sum_{n\ge j}
                  \frac{P_n(X)}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
\]
is bounded in \(\mathcal N\) by
\[
       \frac{C\,2^{-j}}{(j-1)!}N
                \int_0^1 t^{-j-1/2}(1-t)^{j-1} t^j\,dt
                        \le\frac{2C\,2^{-j}}{(j-1)!}N .
\]
This uses Minkowski and (H14), all sums over \(n\) being finite. For \(n<j\) each reciprocal product has absolute value at most one, including when some odd factors are negative. By (H9) the absolute value of the corresponding sum times \(R^{-2j}\) is at most \(C N\) on \(R\ge1\), with a constant independent of \(j\). Its \(\mathcal N\)-bound is at most \(C' N\) by integrability of \(w^2\).

Finally multiply the two estimates by \(|\kappa|^{2j}/(2^j j!)\) and sum for \(j\ge1\). This bounds the exact projected error by \(C(\exp(|\kappa|^2/2)-1)N\). For a finite polynomial the radial series converges also in ordinary weighted \(L^2(\mathcal A)\), by its absolute bound for \(R\ge1\) applied to each of the finitely many pieces. Thus the series just estimated indeed equals the measured error, and the triangle inequalities give (H4). This finishes (H5) as well.

## 5. Scope of the norm equivalence

The map \(P\mapsto J\mathcal H_\kappa P\) into \(L^2_w(\mathcal A)\) extends to the completion in \(N\) with the same upper and lower bounds. This follows immediately from (H4) applied to differences. Its range there is closed. The fixed-ball estimates (H5) make each Cauchy sequence locally convergent with all derivatives to a harmonic representative. To see that the representative determines the element, convergence on bounded full circles implies convergence of \(J P\) in the weighted norm on each bounded part of \(\mathcal A\) by angular contraction and finite volume. Thus the \(L^2_w\) limit of \(JP\) agrees there with the projection of the representative, and these bounded regions exhaust \(\mathcal A\). The equivalence claims no surjectivity onto the full ambient \(L^2_w\) space. Neither (H4) nor the exponential weights alone establish the smoothness of a boundary potential for any particular physical geometry.

**sp7-exact-sharp §§1–7**

# Failure of finite coefficient estimates with the exact singular Helmholtz factors

This note concerns a **linear dual space** of finite harmonic tests. The radial multiplier is exactly (K2) of **../mt-20261221/kelvin-01.md**, as in (H3) of **sp7-helmholtz.md**. No part of **review-critical** or the earlier sector Carleman argument is needed. We give a direct complex-line proof using all fixed transverse derivatives along the bisector and the half-plane logarithmic mean inequality. We do not infer impossibility of a nonlinear physical calibration from failure of a uniform bound on this linear space.

## 1. Statement

Use \(X=(a,u,s)\), \(R=|X|\), \(S(a,u,s)=(u,a,s)\) and azimuth \(\phi\) about the \(s\)-axis, so \(a=\rho\cos\phi,\ u=\rho\sin\phi\). Fix any integer \(m\ge1\), including the intended \(m=3\). Let \(\mathcal V\) consist of real finite sums \(P=\sum_n P_n\) of homogeneous harmonic polynomials of degree \(n\), antisymmetric under \(S\), with no full-circle azimuthal modes of absolute index less than \(m\). The conditions hold degree by degree by real dilation. Use
\[
 \begin{split}
   \mathcal H_\kappa P(X)&=\sum_n P_n(X) S_n(\kappa/R),\\
   S_n(q)&=\sum_{j\ge0}
       \frac{q^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} ,
 \end{split}                                                       \tag{U1}
\]
with any fixed real \(\kappa\ne0\), including arbitrarily small nonzero values. We take \(\kappa>0\) by evenness. Fix \(\gamma>0,\ \lambda\le1\), and put
\[
  \mathcal A=\{a<0,\ R\ge1\},\qquad
  dM=\mathbf 1_\mathcal A e^{-2\gamma\Phi_\lambda(R)}\,dX,\quad
                    \Phi_\lambda(R)=R^2/\log^\lambda(e+R).
\]

**Theorem.** For every nonzero real linear functional \(\Lambda\) on \(\mathcal V\) supported on finitely many homogeneous degrees, there is **no** constant \(C\) such that
\[
                 |\Lambda(P)|\le C\|\mathcal H_\kappa P\|_{L^2(dM)}
                                     \quad(P\in\mathcal V).       \tag{U2}
\]
The same holds for a nonzero complex-valued real-linear functional by taking a real component after rotation of phase. In particular for each fixed finite collection of coefficients and any prescribed values in their algebraic range, there are finite tests attaining those values whose exact norm on the right tends to zero. This last assertion is justified in §7. No claim of an exact zero norm for a nonzero test is made.

The norm here is larger than the projected one in (H1)–(H2), since both additional weights are at most one and the projection is orthogonal in the angular weight. Thus the negative conclusion also holds for those projected norms. Further shrinking the measured region cannot repair (U2). The proof requires the indicated full testing space. Restricting that space by other conditions is a separate issue.

## 2. The representing measure and its physical-coordinate potential

Suppose (U2) holds. The Hilbert space representation of the induced functional on the closure of the range gives a real \(f\in L^2(dM)\) with \(\Lambda(P)=\int \mathcal H_\kappa P\, f\,dM\). The range is well defined since \(|S_n(q)|\le e^{|q|^2/2}\), by the nonzero odd factors. Use the antisymmetrized measure
\[
                \mu=\tfrac12(f\,dM-S_\#(f\,dM)).
\]
It is supported in \(R\ge1,\ a\le0\) or \(u\le0\), with \(R\ge1\) in both cases. For every degree-\(n\) real harmonic \(H_n\) with angular gap \(|j|\ge m\), including those without antisymmetry,
\[
       \int H_n(X) S_n(\kappa/R)\,d\mu(X)
              =\Lambda\big((H_n-H_n\circ S)/2\big).              \tag{U3}
\]
Moreover for \(g(T)=T^2/\log(e+T)\) and some \(c>0\),
\[
                          \int e^{c g(R)}\,d|\mu|<\infty          \tag{U4}
\]
by Cauchy–Schwarz, since \(\Phi_\lambda\ge g\).

Set \(Y=X/R^2\) and use the real Helmholtz kernel
\[
 V(Z)=\int \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}\,d\mu(X),
                  \qquad Z\in\mathcal C=\{Z_a>0,\ Z_u>0\}.        \tag{U5}
\]
The kernel has no outgoing prescription. Its exact real branch is chosen to match (U1). The sources are at \(|Y|=1/R\le1\) outside \(\mathcal C\). The integral solves the Helmholtz equation, is analytic in \(\mathcal C\) and also is defined and analytic on \(|Z|>1\), where these definitions agree. This follows by uniform analytic bounds on neighborhoods of compact subsets away from the closed source set and finiteness of the measure.

At zero we use a **formal** series obtained by integrating the Taylor coefficients of the individual kernels. For fixed \(X\), in the variables \(W=RZ\), \(\widehat Y=RY\), the kernel in (U5) becomes
\[
              \frac{\cos\big((\kappa/R)
                             \sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}\big)}
                         {\sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}} .
\]
The dot product is complex bilinear and the square root near \(W=0\) is positive there. This is uniformly bounded and holomorphic on \(|W|<1/4\), since \(|\widehat Y|=1\) and \(\kappa/R\) is bounded. Each fixed derivative at zero is thus bounded by a constant times a fixed power of \(R\), integrable by (U4). The coefficientwise series solves the formal Helmholtz equation.

For any homogeneous harmonic \(H_n\), the exact derivative formula is
\[
   H_n(\partial_Z)\frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                          \bigg|_{Z=0}
             =(2n-1)!! H_n(X) S_n(\kappa/R),                    \tag{U6}
\]
with \((-1)!!=1\). In fact \(H_n(\partial_Z)h(r)=H_n(Z-Y)(r^{-1}\partial_r)^n h(r)\) for \(r=|Z-Y|\). In differentiating a function of \(r^2\), every term with an index contraction vanishes against the trace-free symmetric tensor of the harmonic polynomial, leaving exactly the displayed radial operator. At zero the sign \((-1)^n\) arises from \(H_n(-Y)\). Apply the operator to each term of \(\cos(\kappa r)/r\). After removal of \((2n-1)!!r^{-2n-1}\) the coefficient of \((\kappa r)^{2j}\) is
\[
     \frac{(-1)^j\prod_{\ell=0}^{n-1}(2\ell+1-2j)}
             {(2j)!(2n-1)!!}
       =\frac{1}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
\]
For example the equality follows by taking the ratio at \(j+1\) and \(j\), equal on both sides to \(1/[2(j+1)(2n-1-2j)]\), and using value one at zero. Finally \(H_n(Y)=R^{-2n}H_n(X)\), \(r=1/R\), proving (U6).

## 3. Removing the untested angular modes and constructing the comparison wave

For each \(n\) choose the real spherical harmonic \(A_n\) of degree \(n\), antisymmetric under \(S\) and in the full angular gap \(|j|\ge m\), representing the functional in (U3) times \((2n-1)!!\) under the unit sphere inner product. More precisely for every real homogeneous harmonic \(H_n\) of that degree in the angular gap,
\[
         \int_{S^2} H_n(\omega) A_n(\omega)\,d\omega
                    =(2n-1)!!\,\Lambda((H_n-H_n\circ S)/2).
\]
This is finite-dimensional representation; the symmetric subspace is perpendicular to the antisymmetric one by invariance of area. Only finitely many \(A_n\) are nonzero, and some \(A_n\) is nonzero by assumption. Put
\[
             A(\omega)=\sum_n(i\kappa)^{-n}A_n(\omega),\qquad
             U_*(Z)=\int_{S^2} e^{i\kappa Z\cdot\omega}
                                                A(\omega)\,d\omega .
\]
This auxiliary entire Helmholtz solution is real on real \(Z\), by \(A(-\omega)=\overline{A(\omega)}\). It is used solely to represent the putative finitely supported functional. Orthogonality of different harmonic degrees gives
\[
           H_n(\partial_Z)(V-U_*)(0)=0
                   \quad \text{formally for all }H_n
                              \text{ in the angular gap},        \tag{U7}
\]
by (U3) and (U6).

Let \(\Omega=Z_a\partial_{Z_u}-Z_u\partial_{Z_a}\) and
\[
           D=\Omega\prod_{j=1}^{m-1}(\Omega^2+j^2),
                      \qquad W_0=D(V-U_*).
\]
This angular differential operator commutes with the Laplacian. For the pairing at zero,
\[
                 H_n(\partial)(D F)(0)=-(D H_n)(\partial)F(0).
\]
Indeed for a rotation by \(\theta\) in the transverse plane, replacing \(F\) by \(F\circ R_\theta\) replaces \(H_n\) by \(H_n\circ R_{-\theta}\) on the other side. Differentiate at zero and use oddness of the polynomial in \(\Omega\). The polynomial \(D H_n\) is harmonic of the same degree and has the required angular gap, so (U7) gives zero for every harmonic pairing with \(W_0\). The entire formal Taylor series of \(W_0\) vanishes. Otherwise its first nonzero homogeneous term would be harmonic by the Helmholtz equation, and pairing with that term would give the positive sum of squared real coefficients times multi-index factorials. The argument is coefficientwise; no convergence of the series of \(V\) at zero has been assumed.

## 4. Complexification along the bisector and the critical bound

Use orthogonal real coordinates
\[
              t=(Z_a+Z_u)/\sqrt2,\qquad x=(Z_a-Z_u)/\sqrt2,
                         \qquad s=Z_s .
\]
For each fixed pair of transverse derivative orders \(\alpha=(\alpha_x,\alpha_s)\) consider
\[
                 F_\alpha(t)=\partial_{x,s}^\alpha W_0(t,0,0).
\]
We will continue this function in the one variable \(t\). The use of **all** transverse derivatives is important, since one line trace alone would generally be insufficient.

For fixed \(b>0\), consider
\[
           \mathcal D_b=\{t\ne0:\Re t>|\Im t|+b|t|^2\}.
\]
The two roots of the complex squared distance to \(Y\) on the bisector are
\[
                      Y_t\pm i\sqrt{Y_x^2+Y_s^2} .
\]
Both are outside the sector \(\Re t>|\Im t|\), because \(Y_t\le|Y_x|\). For \(t\) in the closure of \(\mathcal D_b\) other than zero, each root is at distance at least \(b|t|^2/\sqrt2\), by the two supporting lines. The squared distance has a holomorphic square root on the larger open sector, fixed by the positive square root on the positive real axis, since the sector is simply connected and the roots are absent. All the indicated derivatives of each kernel at \((t,0,0)\) have this same continuation: differentiate the function of the squared distance near a positive real \(t\) and use the chosen square root in the resulting finite expressions. The angular operator contributes only polynomial coefficients. For \(t\in\overline{\mathcal D_b}\setminus\{0\}\), \(|t|\le1/b\), and the roots remain bounded, so for some constants depending on \(b,\alpha,m,\kappa\),
\[
 \left|\partial_{x,s}^{\alpha}D
             \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                               \bigg|_{(t,0,0)}\right|
                    \le C_\alpha(1+|t|^{-M_\alpha}) .            \tag{U8}
\]
Here and below the complex notation denotes that continuation. This follows by the two root distance bounds, the bounded numerator and its fixed derivatives in the squared distance, and \(1/R\le1\). The bound is uniform in \(X\). On compact subsets of the open sector the distance to the roots is bounded away from zero, so the integrals define holomorphic functions there. In particular they are continuous at the finite nonzero boundary points of \(\mathcal D_b\).

For the differentiated kernel in (U8), denote its Taylor coefficients on the bisector at zero by \(c_l(X)\). The scaled expression used in §2 shows that
\[
                |c_l(X)|\le C_\alpha R^{|\alpha|}(C_0 R)^l       \tag{U9}
\]
for a fixed \(C_0>1\). The angular operator has degree zero under dilation, and the fixed transverse derivatives cost \(R^{|\alpha|}\). Cauchy estimates on a smaller common ball in the scaled variables give (U9) and convergence to the individual kernel for \(C_0 R|t|<1\), consistently with the chosen branch. The corresponding coefficients of \(\partial_{x,s}^\alpha D U_*\) are obtained by integrating these \(c_l\), by the vanishing formal Taylor series of \(W_0\).

We claim that for some positive constants, for all sufficiently small \(t\) in the closed domain other than zero,
\[
                          |F_\alpha(t)|
                    \le C_\alpha e^{-c_\alpha g(1/|t|)}.         \tag{U10}
\]
Here is the remainder estimate. Put \(T=1/|t|,\ \delta=1/(2C_0)\), and \(N=\lfloor \eta g(T)\rfloor\) for a sufficiently small fixed \(\eta>0\). Subtract the Taylor polynomials through degree \(N-1\) from the individual differentiated kernels and from the corresponding differentiated comparison wave. Their integrated polynomial difference is zero by §3. The entire comparison wave has remainder \(O_\alpha(2^{-N})\) for \(|t|\le1/2\), by Cauchy on the unit circle. For \(R\le\delta T\), (U9) gives an individual remainder at most \(2C_\alpha R^{|\alpha|}2^{-N}\), integrable with this same exponential factor by (U4).

For \(R>\delta T\), the actual kernel in (U8) is bounded by \(C_\alpha(1+T^{M_\alpha})\). The truncated polynomial is bounded by
\[
             C_\alpha R^{|\alpha|}N
                        \max\!\left(1,(C_0 R/T)^N\right).
\]
There is \(c_\delta>0\) such that for all large \(T\) and \(R>\delta T\),
\[
          g(R)\ge c_\delta g(T)\big(1+\log^+(C_0R/T)\big).
\]
Indeed on \([\delta T,T]\) use \(g(\delta T)\ge\delta^2 g(T)\), and on \([T,\infty)\) use that \(g(R)/R\) increases and the linear ratio dominates the logarithm. Choose \(\eta\) small enough that \(\eta/c_\delta<c/4\), using the constant in (U4). The last maximum is then at most \(e^{c g(R)/4}\). The fixed powers of \(R,T\) and \(N\) are bounded jointly by \(C e^{c g(R)/4}\) since \(T<R/\delta\). Thus both high-\(R\) contributions integrate to at most \(C e^{-c g(\delta T)/2}\) by (U4). This proves (U10) for every fixed pair \(\alpha\).

## 5. Critical flatness forces a true identity on the open wedge

The map \(t=1/(b+\sqrt\zeta)\), with the principal square root, sends \(\Re\zeta>0\) into \(\mathcal D_b\). Indeed \(\Re(1/t)> b+|\Im(1/t)|\) is exactly the defining inequality. Therefore
\[
                         H_\alpha(\zeta)
                            =F_\alpha(1/(b+\sqrt\zeta))
\]
is bounded holomorphic in the right half-plane with continuous boundary values at all finite points. At large boundary parameter \(|v|\), (U10) gives
\[
             |H_\alpha(iv)|\le C\exp(-c'|v|/\log(e+|v|)).
\]
It follows that \(H_\alpha=0\). To verify this step, if \(H_\alpha\) were nonzero choose \(A_0>0\) with \(H_\alpha(A_0)\ne0\), and normalize by a constant so \(|H_\alpha|\le1\). Apply the subharmonic logarithmic mean inequality to \(H_\alpha(A_0(1+z)/(1-z))\) on circles \(|z|=r<1\). Fatou's lemma for the nonnegative negative logarithm as \(r\uparrow1\) gives
\[
   \int_\mathbb R -\log|H_\alpha(iv)|
                       \frac{A_0\,dv}{\pi(A_0^2+v^2)}
                          \le -\log|H_\alpha(A_0)|<\infty .
\]
But the boundary estimate forces divergence by the integral of \(1/(v\log v)\) at infinity. This proves the asserted vanishing.

Consequently \(\partial_{x,s}^\alpha W_0(t,0,0)=0\) on \(0<t<1/b\) for every \(\alpha\). Differentiating in real \(t\) gives the full jet zero at each of those interior points. Real analyticity in the true open wedge \(\mathcal C\) gives \(D V=D U_*\) on a nonempty open subset and then throughout \(\mathcal C\). Since the sources in (U5) lie in the closed unit ball, the equality continues to the entire connected exterior \(|Z|>1\), which meets \(\mathcal C\) in an open subset. This step concerns only the auxiliary potential of (U5).

## 6. Incompatible incoming and outgoing coefficients

For \(r\to\infty,\ \omega\in S^2\), expansion of the distance in (U5) gives
\[
   D V(r\omega)
       =\frac{e^{i\kappa r} B(\omega)+e^{-i\kappa r}B(-\omega)}
                    {2r}+O(r^{-2}),\qquad
       B(\omega)=D_\omega\int e^{-i\kappa\omega\cdot Y}\,\frac{d\mu(X)}R .
                                                                    \tag{U11}
\]
Indeed \(|r\omega-Y|=r-\omega\cdot Y+O(r^{-1})\) and the expansion after removal of \(r\) is uniform with any fixed number of angular derivatives, by the smooth Taylor expansion in \(1/r\) for \(|Y|\le1\). The angular rotation derivative commutes with the antipodal map. This proves the **plus** relation in (U11) also after applying \(D\).

In the sphere integral defining \(U_*\), the rotation derivative transfers to \(A\) by rotating the variable of integration together with the observation point. Write \(C(\omega)=D_\omega A(\omega)\). Then
\[
          D U_*(r\omega)
          =\frac{2\pi}{i\kappa r}
                \left[e^{i\kappa r} C(\omega)
                              -e^{-i\kappa r} C(-\omega)\right]
                                         +O(r^{-2}).             \tag{U12}
\]
For a direct proof, in the sphere integral use \(\tau=\omega\cdot\omega'\) and integrate \(C(\omega')\) first around the latitude, with azimuthal measure \(d\varphi\). The result is a polynomial in \(\tau\), since \(C\) is a polynomial restricted to the sphere and odd powers of the transverse displacement integrate to zero. Its endpoint values are \(2\pi C(\pm\omega)\). Two integrations by parts in \(\tau\in[-1,1]\) give (U12).

Comparing the two coefficients in (U11)–(U12) is legitimate since \(\kappa\ne0\): one may take sequences with \(\kappa r\equiv0\) and \(\pi/2\pmod{2\pi}\). The plus and minus relations force \(C=0\) on the sphere. This is impossible since \(A\ne0\) and all its modes satisfy \(|j|\ge m\), on which the multiplier of \(D\) is nonzero. This proves failure of (U2) for the exact (U1).

## 7. Simultaneously prescribing finitely many rows with arbitrarily small norm

Let \(L:\mathcal V\to E\) collect finitely many real homogeneous coefficient functionals, and take \(E\) to be its range. Write \(\|P\|_*=\|\mathcal H_\kappa P\|_{L^2(dM)}\). Define \(p(y)=\inf_{LP=y}\|P\|_*\). This finite seminorm on \(E\) must be identically zero. If \(p(y_0)>0\), the nonzero linear functional on the span of \(y_0\) taking \(y_0\) to \(p(y_0)\) extends to \(E\) dominated in absolute value by \(p\), by real Hahn–Banach. Composing with \(L\) would contradict (U2). Thus each fixed list in the range has exact finite-test realizations with norms tending to zero. Equivalently tests with any prescribed finite initial block deleted are dense in the full test completion. This density is in the dual test norm; it is **not** an assertion that any physical data can be calibrated with small changes.

**cost8-axis**

# 由缝上零法导恢复四次壁迹的解析性

## 1. 结论

在实半盒
\[
     0<a<1,\quad |u|<1,\quad |s|<1
\]
内令 \(F\) 为 \((\Delta+\kappa^2)F=0\) 的解，\(|\kappa|\le\kappa_*\)。在闭底面局部连续，且 \(M=\|F\|_\infty<\infty\)。假定
\[
        F(0,u,s)=u^4 b(s)-d\,u^3,\qquad
        F_a(0,0,s)=0\quad (|s|<1),                                  \tag{A1}
\]
其中 \(d\) 为常数（可取 \(d=\delta c\)）。第二式只须按 \(a\downarrow0\) 的单侧导数理解。实解或复解均可。

有 \(r_*,C>0\)，只依赖固定盒和 \(\kappa_*\)，使每个 \(|s_0|\le1/2\) 处 \(b\) 解析延拓到 \(|s-s_0|<r_*\)，\(F\) 解析延拓到
\[
                |a|,|u|,|s-s_0|<r_*
\]
的整复盘，且这两个延拓的模和 \(|d|\) 都不超过 \(C M\)。特别地，不需要预先控制 \(b\) 的任何高阶导数，也不需要独立控制 \(F\) 的高阶范数。对固定尺寸的其他内外半盒，只改变常数。结论对 \(\kappa=0\) 一致有效，且所有构造为线性。

## 2. 消去 \(u\) 和初始界

以下各步在固定内盒完成，允许有限次固定缩小，最后保留 \(|s|\le1/2\)。先把 \(F\) 关于 \(a\) 奇延拓为分布 \(F^o\)。则
\[
                    W=\partial_u^5 F^o
\]
在整盒满足同一齐次方程。为验证，不必假设 \(b\) 光滑。对测试函数 \(\phi\) 在正半盒取
\(\psi(a,u,s)=\partial_u^5[\phi(a,u,s)-\phi(-a,u,s)]\)，故底面处 \(\psi=0\)。乘一维截断 \(\chi_\varepsilon(a)\)，在 \(a\le\varepsilon\) 为零，\(a\ge2\varepsilon\) 为一，第 \(j\) 阶导数至多 \(C_j\varepsilon^{-j}\)。用齐次方程配对 \(\chi_\varepsilon\psi\)。交换项
\(2\chi_\varepsilon'\psi_a+\chi_\varepsilon''\psi\)
为 \(O(\varepsilon^{-1})\)，支撑于厚 \(O(\varepsilon)\) 的条带。它与 \(F(0,u,s)\) 的积分精确为零，因每项带五次 \(u\) 导数。与 \(F(a,u,s)-F(0,u,s)\) 的积分由连续性趋零。于是 \(\int_{a>0} F(\Delta+\kappa^2)\psi=0\)，这正是所需断言。

\(W\) 有统一的解析估计，仅用 \(M\)。具体地，将 \(W\) 乘 \(e^{\kappa y}\) 加一个实变量成为调和分布。在任一固定内球上与固定小的光滑径向单位平均核卷积，即得该分布本身。可先对分布光滑化用球平均，再取分布极限。将五个导数移到核上便得函数模至多 \(C M\)。再用内球调和 Poisson 核的解析性，在更小的固定复球内也有模界 \(C M\)，所有固定阶导数有同型界。下文对其他有限阶分布也使用同一论证。


在 \(a>0\) 上 \(\partial_u^5 F=W\)。故
\[
       F(a,u,s)=\sum_{j=0}^4 c_j(a,s)u^j+
                   \int_0^u \frac{(u-v)^4}{4!} W(a,v,s)\,dv .
\]
取内区间五个互异的固定 \(u\)，解固定插值矩阵，得 \(c_j\) 都连续至底面，模不超过 \(C M\)。\(W\) 为奇函数，在 \(a=0\) 为零，故底面上的系数就是 (A1) 的系数。特别地 \(|d|\le C M\)。

在 \((a,s)\) 平面写
\[
 D=\partial_s^2+\kappa^2,\qquad L=\partial_a^2+D,\qquad
 \begin{array}{ll}
   g=F(a,0,s),& P=Lg=-\partial_u^2F(a,0,s),\\
   Q=L^2g=\partial_u^4F(a,0,s),&
   R=L^3g=-\partial_u^6F(a,0,s)=-W_u(a,0,s).
 \end{array}
\]
这些等式在正侧由原方程给出。\(g,P,Q\) 连续至边界，模不超过 \(C M\)，\(R\) 已解析跨界且有统一复界。底面有
\[
             g=g_a=P=0,\qquad Q=24b .                                 \tag{A2}
\]

## 3. 降六阶为二阶

在正侧定义
\[
             Z=4Dg_a-2a D P+\tfrac a2 Q-\tfrac{a^2}2 Q_a .
\]
则
\[
 \boxed{\displaystyle
         LZ=-\tfrac32 aR-\tfrac12 a^2R_a=:\mathcal R,\qquad
          Z(0,s)=0,\qquad Z_a(0,s)=12 b(s).}                           \tag{A3}
\]
确实 \(L(4Dg_a)=4D P_a\)，第二项给 \(-4D P_a-2a DQ\)，第三项给 \(Q_a+aR/2\)，最后一项给 \(-Q_a-2aQ_{aa}-a^2R_a/2\)。合并用 \(LQ=R\)。边界上 \(g_{aa}=P-Dg=0\)，代入 \(Z,Z_a\) 即得。右端 \(\mathcal R\) 的解析界已知，未对 \(b\) 作任何无界除法。

以下补充低正则性时的边界解释。若最初解光滑到壁，可直接跳到第 4 节。首先 \(g\) 的奇延拓在二维上满足
\(L g^o=P^o\)，
用第 2 节的薄条带论证，此时 \(g(0,s)=0\)。因此 \(\Delta g^o=P^o-\kappa^2 g^o\) 有界，\(g^o\) 至少 \(C^1\)。具体地，截取局部右端与二维对数核卷积，一阶核局部可积，平移在局部 \(L^1\) 中连续，故获得连续梯度；剩项调和。这保证原来在 (A1) 给的单侧 \(g_a\) 点值也就是其分布迹。


其次对任何紧支光滑 \(\varphi(s)\)，\(Q_\varphi(a)=\int Q(a,s)\varphi(s)\,ds\) 满足
\(Q_\varphi''=R_\varphi-Q_{D\varphi}\)，右端连续至 \(a=0\)。故 \(Q_\varphi\) 为至界 \(C^2\)。同理 \(P_\varphi,g_\varphi\) 有所需的单侧各阶，依次用
\(P_\varphi''=Q_\varphi-P_{D\varphi}\)，
\(g_\varphi''=P_\varphi-g_{D\varphi}\)。
因此 (A3) 的边界等式按 \(s\) 分布成立。上述迹连续依赖测试函数，可在任一固定小正 \(a\) 取初值，按这些一维等式积分至零。对分离变量测试函数核实的分布式也给一般测试函数，例如在包含支撑的矩形上对光滑函数作 Fourier 展开并在两变量分别加紧支截断。

## 4. 解析特解与奇延拓

令
\[
   Z_0(a,s)=\sum_{j\ge0}
       \frac{(-1)^j}{(2j+1)!}
           \int_0^a (a-v)^{2j+1} D^j \mathcal R(v,s)\,dv .
\]
这是 \(L Z_0=\mathcal R\) 的解析特解，零值、零法导给在 \(a=0\)。积分沿直段，逐项两次 \(a\) 微分给方程。由 \(\mathcal R\) 的已知解析界，固定缩小 \(s\) 盘后有
\(\|D^j\mathcal R\|\le C M C_1^{2j}(2j)!\)，
故在固定小复盘上级数正规收敛，模至多 \(C M\)。

\(Z-Z_0\) 有零值，因此它的奇延拓是分布齐次解。这可先在 \(s\) 测试后用 (A3) 的一维迹验证，零值消去一阶跳跃的分布项，跨界法导相等。要使常数不依赖高阶导数，记 \(g^e,P^e,Q^e\) 为三个连续函数的偶延拓；则
\[
       Z^o=4D\partial_a g^e-2a D P^e
                        +\tfrac a2 Q^e-\tfrac{a^2}2 \partial_a Q^e .
\]
这是精确分布恒等式，因为一阶微分连续偶延拓时没有附加面测度。右侧仅为固定阶数的、系数有统一模界 \(C M\) 的分布。对 \((Z-Z_0)^o\) 作第 2 节同样的调和提升、径向卷积和 Poisson 核估计，得到统一解析界 \(C M\)。于是 \(Z\) 解析跨界。由 (A3)，\(b(s)=Z_a(0,s)/12\) 在固定稍小复盘解析且有上界 \(C M\)。若先按分布取迹，连续性给逐点相等。


## 5. 整个解的解析恢复

设 \(f(u,s)=u^4 b(s)-d u^3\)，按上节已有固定复域估计。取
\[
       F_0(a,u,s)=\sum_{j\ge0}
             \frac{(-1)^j a^{2j}}{(2j)!}
                     (\partial_u^2+\partial_s^2+\kappa^2)^j f(u,s).
\]
同样由 Cauchy 估计和几何求和，在固定小复盘上给出解析齐次解，模至多 \(C M\)。真实 \(F-F_0\) 有平面零迹，其奇延拓按第 2 节的截止证明为分布齐次解。由调和提升的统一内解析界，即得所求的 \(F\) 解析延拓与模上界。所有固定缩小次数有限，依赖的是盒的内余量与 \(\kappa_*\)，对 \(|s_0|\le1/2\) 一致。

上述代价没有使用 \(\kappa\) 的下界，没有把有限阶 \(C^m\) 常数当作解析常数，也不假设存在全空间出射延拓。这里用 (A1) 的三次项系数为常数：第 3–4 节仅凭第五次 \(u\) 导数的消去、二阶平面迹为零和轴上条件就能恢复 \(b\)，而第 5 节恢复整个 \(F\) 时还需另一个系数也解析。

**cost8-root**

# 体势的单点估计及其非负零面

沿用 sharp-plan 的缩放坐标 \(X=(a,u,s)\)，局部缝为 \(a=u=0\)。取固定的 \(\lambda>1\)，记
\[
   \Phi(t)=t^2/\log^\lambda(e+t),\qquad
   M_n=[n!\log^{\lambda n}(e+n)]^{1/2},\quad M_0=1,\qquad
   L_n=\sqrt{n\log^\lambda(e+n)}\quad(n\ge1).
\]
下述估计只在原点取 Taylor 多项式，不由所有阶在整个邻域内的 Gevrey 导数上界推出。

## 1. 势的估计

设实源 \(q\) 支撑在固定球内，积分在 \(a'<0\) 上取，\(Y=(a',u',s')\)。记 \(d_Y=|a'|\)，\(R=|Y|\)。假设有 \(\gamma>0\) 使每个固定 \(j\) 的
\[
                A_j=\int |q(Y)|\,d_Y^{-j}
                            e^{\gamma\Phi(1/R)}\,dY <\infty .          \tag{H1}
\]
允许随固定的 \(j\) 改变常数。若指数写为 \(\Phi(r/R)\) 且尺度 \(r>0\) 已经固定，也有 (H1)，只需将 \(\gamma\) 下调到依赖该尺度的正数。本文不要求这个指数在尺度趋零时仍保持正下界。

令 \(V=\Gamma_\kappa*q\)，
\(\Gamma_\kappa(X)=\cos(\kappa|X|)/(4\pi|X|)\)，
整体负号亦可，\(|\kappa|\le \kappa_*\)。在半盒 \(a\ge0\) 中 \(V\) 光滑到界，流体中满足 \(\mathcal L V=(\Delta+\kappa^2)V=0\)。对每个固定的多重指标 \(\sigma\)，\(p=|\sigma|\)，都有
\[
 \begin{split}
 \left|\partial^\sigma V(X)-T_{n-1}\partial^\sigma V(X)\right|
           &\le C_p^{n+1} A_{p+1}\, M_n |X|^n,\qquad n\ge1,\\
 \left|[\partial^\sigma V]_n(Z)\right|
           &\le C_p^{n+1} A_{p+1}\, M_n |Z|^n,\quad Z\in\mathbb C^3 .
 \end{split}                                                         \tag{H2}
\]
第一行的 \(X\) 为真实半盒中的点，\([\,]_n\) 表示在原点的第 \(n\) 次齐次项。关键是 \(A_{p+1}\) 的指标与 Taylor 阶数 \(n\) 无关。

确实，对实 \(a\ge0\) 有 \(|X-Y|\ge d_Y\)，故每个固定阶核导数至多为 \(C_p d_Y^{-p-1}\)。可逐阶受控微分直至边界。对每个源点，核在以原点为心的复球 \(|Z|\le c_0R\) 中有固定平方根支，因为
\[
       |(Z-Y)\cdot(Z-Y)-R^2|
                    \le(2c_0+c_0^2)R^2 .
\]
取小 \(c_0\)，在该球的稍小球上 \(\sigma\) 阶核导数至多 \(C_p R^{-p-1}\)，由 Cauchy 在固定比例的球上求导即可。以一复变量限制于直线，得第 \(j\) 次齐次项界
\[
                   C_p R^{-p-1}(C|Z|/R)^j .
\]
当 \(|X|\le c_1 R\) 时用几何余项；其余点用真实核界和上述前 \(n\) 项的和，注意此时 \(|X|/R\ge c_1>0\)。合并后，核的整段 Taylor 余项有上界
\[
                 C_p^{n+1}d_Y^{-p-1} (|X|/R)^n .
\]
故只须估计
\[
                 \sup_{t>0} t^n e^{-\gamma\Phi(t)}
                                        \le C^{n+1}M_n .             \tag{H3}
\]

当 \(t\le L_n\)，用 \(L_n^n\le e^{n/2}M_n\)。当 \(t=L_n v,\ v\ge1\)，由
\[
 \log(e+L_n v)\le C_\lambda\log(e+n)\log(e+v)
\]
得 \(\Phi(L_n v)\ge c_\lambda n v^2/\log^\lambda(e+v)\)。函数
\(v\exp[-\gamma c_\lambda v^2/\log^\lambda(e+v)]\)
有界，故 (H3) 成立。把核余量乘 \(|q|\) 积分并使用 (H1)、(H3)，就得到 (H2)。复齐次项的界由同一估计给出，零阶直接用实核界。

## 2. 根的准确范围

取实场 \(F=P+V\)，\(P\) 在原点实解析，\(F\) 在正半盒满足 \(\mathcal L F=0\)。例如在 cost8-axis 的条件下，\(P\) 的解析性也可由该处的轴向引理获得。于是 (H2) 的两条界对 \(F\) 也成立，右边的 \(A_{p+1}\) 可换成 \(A_{p+1}+\|P\|_{\rm an}\)，其中后者是在固定小复球上的上确界，并允许调整 \(C_p\)。

假设所有小 \(s\) 上
\[
 P(0,u,s)=u^4 b(s)-\delta u^3,\qquad P_a(0,0,s)=0,\qquad
 V=V_a=V_u=V_{uu}=0\quad (a=u=0).
\]
于是 \(F=F_a=F_u=F_{uu}=F_{aa}=0\) 于该缝，最后一项由方程与 \(F_{ss}=0\) 得。记
\[
  A=F_{uuu}(0)/6=-\delta+V_{uuu}(0)/6,\qquad
  B=F_{au}(0),\qquad h_*=-A/B .
\]
所需横截条件是 \(B\ne0\)。在计划中的高频源下，\(V_{au}(0)=0\)，因此 \(B=P_{au}(0)=1+O(\delta)\)。具体说，对负半空间外按零延拓的源，假设每个 \((\rho,s)\) 上角模 \(0,\pm1,\pm2\) 均为零。中心在缝上的 \(\partial_a\partial_u\Gamma_\kappa\) 核仅有二阶角模，故该导数积分为零。亦可仅要求 \(V\) 在 \(C^2\) 中足够小。若只给出列明的四条轴零式，混合导数应另核实，因二次齐次项 \(au\) 本身就满足这些轴零式。

若 \(h_*>0\)，则原点附近有光滑非负零图 \(a=H(u,s)\)，经过原点且与平面相切。在计划的尺度上，若 \(|V_{uuu}(0)|\le C(\delta r+\delta^2)\)，取 \(r,\delta>0\) 充分小即满足此正性。更一般地，若已给定经过原点的光滑非负零图，即使 \(h_*=0\)，下述估计仍对它成立。结论是在一个固定小实圆盘内，常数 \(C\) 与 \(n\) 无关，
\[
         |H(u,s)-T_{n-1}H(u,s)|
                    \le C^{n+1}M_n |(u,s)|^n,\qquad n\ge1 .       \tag{H4}
\]

事实上，对有界的 \(h\ge0\)，令
\[
 \begin{aligned}
 J(u,s,h)={}&\tfrac12\int_0^1 (1-v)^2 F_{uuu}(0,vu,s)\,dv\\
 &+h\int_0^1 F_{au}(0,vu,s)\,dv\\
 &+u h^2\int_0^1 (1-v)F_{aa}(vu^2h,u,s)\,dv .
 \end{aligned}                                                     \tag{H5}
\]
先沿 \(a\) 做二阶积分展开，再用缝上的消失式展开前两项，严格得到
\[
          F(u^2h,u,s)=u^3J(u,s,h),\qquad J(0,0,h)=A+Bh .
\]
这个等式对 \(u\) 两种符号成立，定义右端不涉及除以 \(u\)。当 \(h_*>0\) 时直接在 \(h_*\) 邻域用光滑隐函数定理得正根 \(h(u,s)\)，令 \(H=u^2h\)。

任一已给定的光滑非负零图经过原点时，\(\nabla H(0,0)=0\)。缩小邻域使 \(|H_u|\le1/2\)。事实上 \(H(0,s)=0\) 对所有小 \(s\) 成立。否则令 \(d=H(0,s)>0\)，代入 \(u=d\) 得 \(d/2\le H(d,s)\le3d/2\)。而缝上逐 \(s\) 展开给出
\[
         F(a,u,s)=F_{au}(0,0,s)au+O((a+|u|)^3),
\]
其系数在小邻域中绝对值有正下界，余项一致，故 \(F(H(d,s),d,s)\ne0\) 于足够小的 \(d\)，矛盾。由非负性还得 \(H_u(0,s)=0\)，沿 \(u\) 用积分余项可写 \(H=u^2h\)，\(h\ge0\) 光滑。由连续性 \(J(u,s,h(u,s))=0\) 包括 \(u=0\)，故 \(h(0,0)=h_*\)。

## 3. 由场估计到零图估计

对每个 \(N\ge1\)，用各自原点的 \(T_{N-1}\) 替换 (H5) 的三个场导数，所得多项式记为 \(J_N\)。令 \(z=(u,s)\)。对小实 \(z\) 与有界实 \(h\ge0\)，三个积分中的评价点均有范数 \(\le C|z|\)，于是 (H2) 给出
\[
               |J(z,h)-J_N(z,h)|\le C^{N+1}M_N|z|^N.                \tag{H6}
\]
这里 \(p\le3\)，只消耗固定的 \(A_3,A_4\) 与解析场界。尤其没有 \(|z|/|u|\) 的损失。

在复区域 \(|h-h_*|\le2,\ |z|\le c/L_N\) 有
\[
             |J_N(z,h)-(A+Bh)|\le C|z|                            \tag{H7}
\]
且 \(c\) 可与 \(N\) 无关。因为对 \(1\le j<N\) 有 \(M_j\le L_j^j\le L_j L_N^{j-1}\)，三个场导数的正次齐次项代入后由 (H2) 分别至多为
\[
             C^2|z|\sum_{j=1}^{N-1} L_j(C|z|L_N)^{j-1}\le C'|z|
\]
只要 \(Cc\le1/2\)。第三项的常数系数也乘 \(u h^2\)。在 \(|h-h_*|\le1\) 内，用 Cauchy 对 \(h\) 求导，得 \(|\partial_h J_N-B|\le C'|z|\)。再减小 \(c\)，映射 \(h\mapsto h-J_N(z,h)/B\) 在该闭盘内自映且压缩率至多 \(1/2\)，从而有一致有界的全纯根 \(h_N(z)\)，实输入时为实。取固定实圆盘使 \(|h(z)-h_*|\le1\)，再令 \(c/L_1\) 小于该盘半径。对实 \(|z|\le c/L_N\)，由 (H6) 和压缩率得到
\[
             |h(z)-h_N(z)|\le 2|B|^{-1}|J_N(z,h(z))|
                         \le C^{N+1} M_N |z|^N .                     \tag{H8}
\]
这里仅对真根 \(h(z)\) 使用 (H6)，故即使 \(h_N\) 取负值也没有把真实场延续到负半空间。

(H8) 说明 \(h_N\) 和 \(h\) 的 \(T_{N-1}\) 完全相同。沿复直线用 Cauchy 估计，当 \(|z|\le c/(2L_N)\)，\(h_N\) 的 Taylor 余项至多为 \(C(L_N |z|/c)^N\)。当 \(|z|\ge c/(2L_N)\) 仍在所取小实圆盘内，真根 \(h\) 有界，而上面相同的 Taylor 多项式至多为
\[
    C\sum_{j<N} (L_N|z|/c)^j\le C^{N+1}(L_N|z|)^N .
\]
用 \(L_N^N\le e^{N/2}M_N\) 即证 \(h\) 有 (H4) 的同型估计。乘上 \(u^2\)，阶数平移两位，并用 \(M_{n-2}\le M_n\)，即可得 (H4)，\(n=1,2\) 直接由有界性得出。

以上传递证明只要求势已满足 (H1)，不提供产生该源的逆算子，也不宣称临界指数的源必定存在。

## 4. 混合导数的反检验

单就真实体势而言，四条轴零式确实没有强迫 \(V_{au}\) 小。以 \((a',u')=\rho(\cos\theta,\sin\theta)\)，在 \(\cos\theta<0\) 的一个严格内子弧，取非负光滑权 \(\chi\) 紧支且在小段上正。令 \(T\) 为 \(\sin(2\theta)\) 在带权内积下投到 \(1,\cos\theta,\sin\theta,\cos(2\theta)\) 的投影。令
\[
  q(Y)=w(\rho,s')\,\chi(\theta)(\sin(2\theta)-T(\theta)),
\]
其中非负非零光滑 \(w\) 紧支在靠近零的小环带和短轴段内，避开 \(\rho=0\)。于是 (H1) 成立。在缝上计算前述四个量，核的角依赖属于被消去的四维空间，故它们都为零。而混合导数在原点的核为
\[
  \frac{\rho^2}{2}\left(\frac{\Gamma_\kappa''(R)}{R^2}
                    -\frac{\Gamma_\kappa'(R)}{R^3}\right)\sin(2\theta).
\]
圆括号以 \(3/(4\pi R^5)\) 为首项，环带足够小时为正。角积分为 \(\|\sin(2\theta)-T\|_{L^2(\chi)}^2>0\)，因三角多项式在开弧上的恒等即为全局恒等。故 \(V_{au}(0)\) 非零，缩放源即可指定任意实值。此例解释了为何须保留计划中的二阶正弦模消去或独立小量界，未否定退化根可由其他条件处理。

**sharp-axis**

# Solving on the actual line where the plane derivative changes sign

In this chapter all lengths are scaled, with small wave number $\delta>0$. We write $X=(a,u,s)$, $Y=(u,s)$ and
$$
  T_2=au,\qquad T_3=-a^3-u^3+3au^2+3a^2u,\qquad
  T_3^o=-a^3+3au^2 .
$$
For the half-space $a>0$ use the **real** Poisson integral
$$
    \mathscr P_\delta g(a,Y)=
      \int_{\mathbb R^2}
      \frac{a(\cos(\delta R)+\delta R\sin(\delta R))}{2\pi R^3}
                     g(y)\,dy,\qquad R^2=a^2+|Y-y|^2.               \tag{E20}
$$
It solves Helmholtz and has boundary value $g$. The assertions follow by differentiating the real free fundamental solution and by the approximate identity at $\delta=0$, the extra kernel bounded on fixed sets by $C\delta^2 a/R$. For smooth compact data this is smooth to the wall. For instance on bounded sets the supremum is bounded by $C\|g\|_\infty$ for a fixed support box; lift the trace and use local equation estimates on smaller boxes. This also bounds each prescribed finite derivative norm by a fixed larger norm of the data. Its normal derivative at a point where $g$ vanishes to order at least three is
$$
  \int K_\delta(Y-y)g(y)\,dy,\qquad
  K_\delta(v,z)=\frac{\cos(\delta\sqrt{v^2+z^2})
           +\delta\sqrt{v^2+z^2}\sin(\delta\sqrt{v^2+z^2})}
                    {2\pi(v^2+z^2)^{3/2}},                       \tag{E21}
$$
by dominated convergence for the difference quotient. No hypersingular integral at a general nonzero trace will be used without subtraction.

## 1. Input and scope

Fix an even smooth cutoff $\psi$ with $0\le\psi\le1$, equal to one for $|u|\le1$ and zero for $|u|\ge2$. We will choose a fixed large $L$ below. Take a smooth cutoff $\chi(s)$ between zero and one, equal to one on $|s|\le L$ and zero for $|s|\ge2L$. Fix also $0\le\theta(u,s)\le1$ supported in $|u|,|s|<1/2$ and identically one for $|u|,|s|<1/4$. Other cutoffs below can all be taken even, using fixed smooth profiles with rescaled arguments for the large intervals.

Take a smooth real Helmholtz solution $B$ on a box containing $0\le a\le 2,\ |u|\le 5,\ |s|\le4L$, zero on the planar bottom. Assume
$$
       \|B-T_2-\delta T_3^o\|_{C^{m+3}}\le C_0\delta^2,\qquad m=20 .       \tag{E22}
$$
Here and below constants may depend on $L,C_0$. In applications we have the same bounds at every fixed order. Take another smooth real solution $V$ on this closed half-box with
$$
  \partial_a^i\partial_u^j V(0,0,s)=0\quad (i+j\le2).
$$
Assume $\|V\|_\infty\le A$ on the half-box and that the trace $v_0=V(0,\cdot)$ has $C^{m+4}$ bound $C_1 A$ on the part of the box separated from the smaller central region $\{|u|,|s|<1/8\}$. No high derivative bound near $P$ in terms of $A$ is assumed.

There exist smooth $w,b$ supported respectively on $|s|<4L$ and $|s|<L$, $w=0$ for $|s|\le3$, with
$$
             \|w\|_{H^m}+\|b\|_{H^{m-3}}\le C(\delta^2+A),           \tag{E23}
$$
whenever $\delta,A$ are sufficiently small. Put $v=u-w(s)$ and
$$
 \begin{split}
        g(u,s)&=\psi(v)\big(-\delta\chi(s)v^3+v^4 b(s)\big)
                              +\theta(u,s)v_0(u,s),\\
        F&=B+\mathscr P_\delta g .
 \end{split}                                                       \tag{E24}
$$
The equations to be solved are
$$
                    F_a(0,w(s),s)=0\qquad (|s|\le 2L).             \tag{E25}
$$
These are equations for the pressure on the **reference plane**. On that plane $F=g$, which need not be zero. Smooth dependence in the fixed-order data used below in particular gives continuity of the selected solutions in (E23). If the data converge in every smooth norm on the indicated compact sets, the selected solutions converge in every fixed smooth norm as well.

## 2. The inverse to first order

The translation-invariant operator for the fourth power term at $\delta=0,w=0$ is convolution on the $s$ line by
$$
             K(z)=\int v^4\psi(v) K_0(v,z)\,dv .
$$
This integrable function has symbol $p(\xi)$ satisfying
$$
      c\langle\xi\rangle^{-3}\le p(\xi)\le C\langle\xi\rangle^{-3},
             \qquad |p'(\xi)|\le C\langle\xi\rangle^{-4}.           \tag{E26}
$$
Use the Gamma integral for $(v^2+z^2)^{-3/2}$ and the Fourier transform of a Gaussian to obtain, up to a positive factor,
$$
        \int_0^\infty e^{-\xi^2/(4t)}
              \int_{\mathbb R} v^4\psi(v)e^{-tv^2}\,dv\,dt .
$$
The inner integral is comparable to $(1+t)^{-5/2}$. Integration on $t\ge1+\xi^2$ proves the lower bound; substitution on the remaining part gives the upper bound. Differentiation for $|\xi|\ge1$ gives the extra decay. At bounded frequencies use $zK(z)\in L^1$.

Use a circle of period $16L$ with representatives $-8L\le s<8L$ and unnormalized Lebesgue measure. Let $S$ denote convolution by the periodization of $K$, so its multipliers are $p(\xi)$ on the frequency lattice. It is uniformly bounded invertible from $H^{m-3}$ to $H^m$ by (E26). Use the ordinary derivative norms or their equivalent Fourier norms. Choose $\gamma(s)$ equal to one for $|s|\le3$, zero for $|s|\ge4$. Choose $\chi_1$ equal to one for $|s|\le L/2$, supported on $|s|<L$. Let $\tau$ equal one on $|s|\le 3L$, supported on $|s|<4L$. Set for a single unknown $y\in H^m$,
$$
                  w=\tau(1-\gamma)y,\qquad
                  b=\chi_1 S^{-1}(\gamma y).                       \tag{E27}
$$
Let $\zeta$ equal one on $|s|\le 2L$ and be supported in $|s|<3L$. Solve on the circle
$$
         \mathscr E(y)=y+\zeta(s)\{ F_a(0,w(s),s)-y\}=0.           \tag{E28}
$$
The physical fields in (E28) are evaluated only on that support; the physical integrals still use the line and the compactly supported representatives.

At $\delta=0,A=0,B=au,y=0$, the derivative is the identity plus an error of operator norm $O(1/L)$ on $H^m$. Indeed $w+S S^{-1}(\gamma y)=y$ where $\zeta\ne0$. Put $\omega=2\pi/(16L)$. For $B_1=S^{-1}(\gamma y)$,
$$
 \|(e^{i\omega s}-1)B_1\|_{H^{m-3}}\le C L^{-1}\|y\|_{H^m}.
$$
To verify this, commute the factor past $S^{-1}$. The difference of the reciprocal symbols at neighboring frequencies is bounded by $C\omega\langle\xi\rangle^2$ by (E26). On the support of $\gamma$ the factor and all its required derivatives are $O(\omega)$. Since the factor is bounded away from zero at $|s|\ge L/2$, the loss on multiplying $B_1$ by $\chi_1$ is $O(1/L)$ in operator norm. Finally the periodic images of $K$ omitted for the integral against $b$ on $|s|\le3L$ cost $O(L^{-2})$ there in $H^m$. Indeed their kernels and all fixed derivatives are bounded by $C_j L^{-3}$ in sum on these separated intervals by (E21), with an $O(L)$ factor between the two $L^2$ norms. The cutoffs are uniformly bounded multipliers on these integer Sobolev spaces. Fix $L$ so the total linear error is less than $1/8$.

## 3. The moving-axis estimate without derivative loss

We give the nonlinear mapping details because a bound on arbitrary gradients of an extension of the datum on the plane would lose derivatives here. Let $p_0=3$ or $4$, and let $f$ denote the corresponding coefficient $-\delta\chi$ or $b$ on the circle. The contribution to (E21) on the support of $\zeta$ can be written
$$
 \int\int \sigma(z)\,v^{p_0}\psi(v)
        K_\delta\big(v-w(s)+w(s-z),z\big) f(s-z)\,dv\,dz,         \tag{E29}
$$
with $\sigma$ supported inside $|z|<8L$ and equal to one on $|z|\le5L$. This expression on the circle uses the physical integral on $|s|\le3L$, since the supports of $f$ there give no images. Indeed the smallest distance to a nontrivial image is at least $11L$. It is analytic for $w$ in a small ball of $H^m$ as a function with values in the bounded operators $H^{m-p_0+1}\to H^m$. This assertion uses analytic dependence on $w$ in (E29), not on $s$.

To prove it, expand in $w(s)-w(s-z)$. The order $j$ kernel is
$$
           K_j(v,z)=\sigma(z)v^{p_0}\psi(v)
                     (-1)^j\partial_v^j K_\delta(v,z)/j!.
$$
For any fixed $l\ge0$ and $d=(v^2+z^2)^{1/2}>0$ in the supporting box,
$$
             |\partial_z^l K_j(v,z)|
                \le C_l^{\,j+1} d^{p_0-3-j-l}.
$$
Indeed on a sufficiently small fixed relative complex polydisk the squared distance is separated from zero and the real kernel formula is holomorphic with bound $C d^{-3}$. Cauchy and the fixed cutoffs give the estimates, also with an extra factor $O(\delta^2)$ for the change from $K_0$ in the meaning of (E21). For small Lipschitz norm of $w$ the Taylor expansion converges under the integral since the $j$ differences compensate $d^{-j}$. We show convergence in operator norm as well.

For $j$ functions $w_i$ use frequencies $\xi_i$ and let $\eta$ be the frequency of $f$. Omitting harmless fixed period factors the multiplier is
$$
 \int\int K_j(v,z)e^{-i\eta z}\prod_{i=1}^j(1-e^{-i\xi_i z})\,dv\,dz .
$$
If $\sum_i|\xi_i|\le|\eta|/2$, use
$1-e^{-i\xi z}=i\xi z\int_0^1 e^{-it\xi z}dt$. The remaining phase has frequency of magnitude at least $|\eta|/2$. On each dyadic annulus $d\asymp h$ the $L^1$ bound for $K_j z^j$ with a smooth annular cutoff is $C^{j+1}h^{p_0-1}$. Each of up to five $z$ derivatives gives an extra $h^{-1}$ with polynomial factors in $j$ absorbed into $C^{j+1}$. Integration by parts up to five times and dyadic summation bound the multiplier by
$$
               C^{j+1}\langle\eta\rangle^{1-p_0}
                                      \prod_i|\xi_i| .
$$
This also handles $j=0$. Weight the output by $\langle\eta+\sum\xi_i\rangle^m$ and use the Fourier $\ell^2$ norm with $m-p_0+1$ derivatives on $f$, and $\ell^1$ with one derivative on each $w_i$. Convolution and Cauchy–Schwarz give the assertion on this frequency region.

Otherwise $j\ge1$ and some $|\xi_i|$ is maximal among these $j$ frequencies, at least $|\eta|/(2j)$. Use the bound two for this one difference and $|\xi_k z|$ for the others. The integrable majorant on each annulus now costs $C^{j+1}h^{p_0-2}$. After summation the output weight is at most $(1+3j)^m\langle\xi_i\rangle^m$ times a fixed constant. Put the full $\ell^2$ weight on this $w_i$ and the remaining factors, including $f$, in $\ell^1$. Summing over the possible maxima still costs only $C_m^{j+1}$. These estimates of absolute convolutions prove norm convergence and the same operator estimates with an $O(\delta^2)$ loss for the kernel change. In particular one has a continuous derivative and the small perturbation of the derivative needed for (E28).

## 4. The remaining terms and smoothness

The term from $B$ in (E28) is
$$
         w+3\delta w^2+O(\delta^2)
$$
in $H^m$ on the cutoff interval, with the same bound for the derivative of the error, by (E22), the chain rule and the algebra property of $H^m$. The cubic term in (E29) is zero at $w=0$ by oddness, even for nonzero $\delta$.

The contribution of $\theta v_0$ on the axis is smooth with $H^m$ size at most $C A$, and its dependence on $y$ costs at most $C A$ in first derivative. Near $|s|<1/8$ use $w=0$ and subtract $V$ from $\mathscr P_\delta(\theta v_0)$. The difference has zero plane trace there and in a fixed larger box, so it extends oddly as a homogeneous solution. Its supremum is bounded by $C A$, and interior estimates bound every required derivative on a smaller box. The subtracted $V_a(0,0,s)$ is zero. For clarity, throughout the fixed transition away from the center one can use the odd extension on $|s|<3/16$ and the fixed-order bound on $v_0$ on the part $|s|>1/8$, with local boundary estimates on separated boxes. For example a $C^{m+4}$ bound on the trace controls $m+1$ derivatives there by lifting in $H^{m+4}$ and using integer Sobolev embedding; on a fixed overlapping middle interval within $|s|<1/4$ the odd extension and the zero axis derivative suffice. Whenever $w$ can be nonzero, $|s|>3$ and the actual integral is separated from the support of $\theta v_0$. Thus its composition with $w$ is a bounded smooth map in the small Sobolev ball. These arguments also give corresponding bounds with a fixed finite number of extra derivatives whenever needed and available.

Consequently on a small fixed ball the derivative of (E28) differs from identity by less than $1/2$, after reducing the parameters. Its value at zero has size at most $C(\delta^2+A)$. The iteration $y\mapsto y-\mathscr E(y)$ on the ball of twice this bound supplies a solution and (E23), with continuous dependence. We record why this solution is smooth for smooth inputs, even if the smallness was only imposed at one Sobolev order. Translate all the fixed coefficient functions of $s$, cutoffs and data by a common small amount on the circle. In particular when the high term is regarded as the given smooth plane function $\partial_a\mathscr P_\delta(\theta v_0)(0,u,s)$ evaluated at $u=w(s)$, translate that entire given function in $s$. Extend the coefficients smoothly off the relevant cutoff intervals before doing this. Formula (E29), $S$ and $S^{-1}$ commute with translations in the corresponding variables. The translated equation depends smoothly on the translation parameter in the same Banach spaces, by the estimates just proved and ordinary composition with the given smooth coefficients. Its derivative in the unknown is invertible at the solution. By the implicit function theorem and local uniqueness the translated solution is the translate of $y$, and is smooth in the translation parameter in $H^m$. Thus $y$ has every distributional derivative in $H^m$. The same argument with converging smooth data and implicit differentiation proves the last continuity assertion in §1. This completes the axis solve.

**sharp-high**

# Paying all mirror-odd moments and preserving the axis equations

## 1. Actual singular tests with a gap in azimuth

In this chapter $(a,u,s)$ are still scaled, the wave number is $\delta>0$, and $r$ is another small number, chosen independently of sufficiently small $\delta$. Fix $\lambda>1$. Use the variables $\xi$, $R=|\xi|$, $\rho=(\xi_a^2+\xi_u^2)^{1/2}$, $\phi$ in the $(a,u)$ plane, and the weight $w_*$ given by $w$ in (H1) of sp7-helmholtz, with $\gamma=1$. It is unrelated to the axis shift $w(s)$ of (E27). Use that chapter's measured set $\mathcal A$, angular projection $J$ off modes $|m|\le2$ and Hilbert space
$$
     \mathcal D=J L^2(\mathcal A,w_*^2\,d\xi;\mathbb R).
$$
For $x\in\mathcal D$, use the **auxiliary** real potential
$$
 V_x(X)=\int_{\mathcal A}
   \frac{r\cos(\delta|X-Y|)}{R |X-Y|}\,x(\xi)w_*^2(\xi)\,d\xi ,
             \qquad Y=r\xi/R^2 .                                 \tag{H20}
$$
All sources satisfy $Y_a<0$, $|Y|\le r$. This is an ordinary signed volume density after the real inversion (and absorption of a constant $4\pi$ for the fundamental solution convention). We only evaluate on $a\ge0$. For every fixed nonnegative integer $p$,
$$
       \|V_x\|_{C^p(a\ge0,\ |X|\le C_0)}
                   \le C_p r^{-p}\|x\|_{\mathcal D}.                \tag{H21}
$$
Indeed $|X-Y|\ge |Y_a|=r \rho|\cos\phi|/R^2$, and all fixed powers of $R,\rho^{-1},|\cos\phi|^{-1}$ are absorbed in the squared integral by the weight. Apply Cauchy–Schwarz. Even the additional weight $\exp(c\Phi(r/|Y|))$ for some fixed $c>0$ on the absolute density times any fixed $|Y_a|^{-j}$ is admissible. Here $\Phi(R)=R^2/\log^\lambda(e+R)$; constants may depend on $r$ in the individual integral estimates. Away from a fixed neighborhood of the origin every fixed derivative is bounded by $C_p r\|x\|$ for small $r$, by separation. For each fixed $r$ the potential map sends weak convergence on bounded Hilbert balls to smooth convergence on fixed closed half-boxes by these uniform bounds and pointwise weak continuity.

At each axis point $(0,0,s)$ all derivatives with at most two transverse differentiations vanish exactly. The kernel there is independent of source azimuth, and differentiating it up to twice transversely introduces angular powers of order at most two. These integrals vanish by angular orthogonality in $\mathcal D$. At the origin the same argument says that the harmonic coefficients of the formal jet have no modes $|m|\le2$ (use the differentiation formula below).

For any homogeneous harmonic polynomial $P_n$ of degree $n$ use $P_n(\partial)$ for its constant coefficient differential operator. Then
$$
  \frac{r^n}{(2n-1)!!}\,P_n(\partial_X)V_x(0)
     =\left\langle x,J(P_n S_n(\delta r/R))\right\rangle_{\mathcal D},   \tag{H22}
$$
with the entire radial series of (H3) of sp7-helmholtz. The formula holds also for $n=0$ with the empty factorial one. To verify it, contraction with a trace-free symmetric tensor gives
$$
 P_n(\partial_X) h(|X-Y|)
     =P_n(X-Y)(d^{-1}\partial_d)^n h(d),\qquad d=|X-Y|.
$$
Terms with a pair of contracted indices drop out. Apply this to each term of $\cos(\delta d)/d$ at $X=0$. The leading radial coefficient with the sign from $P_n(-Y)$ is $(2n-1)!!d^{-2n-1}$. After removing this factor, successive coefficients of $(\delta d)^{2j}$ have ratio $1/[2(j+1)(2n-1-2j)]$ by the differentiated powers. Substitution of $Y=r\xi/R^2$ gives (H22). This computation has not discarded any regular or singular Helmholtz order.

## 2. Solving for the high modes of an analytic input

For a homogeneous Helmholtz jet the scalar derivatives $P_n(\partial)$ for all homogeneous harmonics determine the jet. Indeed after subtracting terms of lower degree, the next difference is harmonic and the pairing with itself is a sum of factorial-weighted coefficient squares on real polynomials. The pairing is invariant under orthogonal changes of variables by tensor contraction. In particular the mirror-odd part is tested by the antisymmetric harmonics alone. To see the separation by angular order without any spectral assumptions, apply the rotations of $(a,u)$ and Fourier project this finite polynomial identity.

Let $E$ be a real analytic Helmholtz solution in a fixed ball, with holomorphic bound $C_E$ on a fixed complex neighborhood of zero. Suppose its antisymmetric formal part under $a,u$ interchange has no modes $|m|\le2$. On the finite test space of sp7-helmholtz define
$$
       \mathscr L_E(P)=
             -\sum_{n\ge3}\frac{r^n P_n(\partial)E(0)}{(2n-1)!!}.          \tag{H23}
$$
On the unit ball of $\|J\mathcal H_{\delta r}P\|_w$ its contribution from $n\ge j$, $j\ge3$ fixed, is at most $C_j r^j C_E$ for small $r$. In fact (H5) gives a uniform bound of $P$ on a fixed ball. The homogeneous coefficients are bounded by $C^{n+1}$ from the harmonic ball Poisson formula at complex arguments in a small polydisk, followed by Cauchy. Likewise every order-$n$ derivative of $E$ has size at most $C^{n+1} n! C_E$, and $n!\le(2n-1)!!$. The number of monomials grows polynomially. Thus the series of bounds is geometric for small $r$. For a bound $D_3$ on the third homogeneous antisymmetric coefficients we obtain a norm bound
$$
        \|\mathscr L_E\|\le C(r^3D_3+r^4 C_E).                     \tag{H24}
$$
The $C_E$ here can always be computed after subtracting any analytic symmetric function.

The Riesz representative $x'$ of (H23) on the closure in $\mathcal D$ of the vectors $J\mathcal H_{\delta r}P$ exists and obeys (H24). The map is well-defined by the lower bound (H4) and the harmonic estimates (H5). It uses real scalars. By (H22) the jet of $E+V_{x'}$ is mirror symmetric. The weights, measured set and projection are fixed as $\delta r$ is chosen, and we will use continuity for fixed $\delta,r$ only. Convergence of each Taylor coefficient of $E$ with uniform analytic bounds implies norm convergence of $x'$ by the geometric series just proved.

## 3. The analytic input actually supplied by the axis solve

Use the axis construction (E22)–(E25) with $V=V_x$. Use $A=C_2\|x\|$ in that construction by (H21) and separation. Define
$$
                E=F-V_x=B+\mathscr P_\delta g-V_x .
$$
In a fixed central half-box, $E(0,u,s)=u^4 b(s)-\delta u^3$ and $E_a(0,0,s)=0$. Thus the analytic recovery of cost8-axis applies. Moreover $E$ vanishes on the axis and there its first transverse derivatives and both pure transverse second derivatives vanish by the trace, the equation and the axis condition. The antisymmetric part has zero transverse Taylor terms through degree two, because the mixed term $au$ is symmetric. This gives precisely the required angular gap: for transverse order $m$ the coefficients of the mode are determined by the coefficient of its lowest power $\rho^{|m|}$ as an analytic function of $s$. The successive powers $\rho^{|m|+2j}$ are obtained by applying $-(\partial_s^2+\delta^2)$ to the preceding coefficient and dividing by $4j(j+|m|)$ by the equation. This proves the gap for the whole jet.

We now check the estimate at order three separately. Let $B_*$ be the analytic solution with zero planar value and normal derivative $u+3\delta u^2$ on the plane. Its odd Cauchy series converges uniformly on each fixed box by the factorial denominators, since the tangential operator consists of $\partial_u^2+\delta^2$ on polynomials of degree at most two. It differs from $T_2+\delta T_3^o$ by $O(\delta^2)$ on fixed real and complex boxes. Put
$$
               E_*=B_*+\mathscr P_\delta(-\delta\chi(s)u^3\psi(u)).
$$
The Poisson term is odd in $u$ and even in $s$. Its normal derivative along the axis vanishes and its trace in the central box is $-\delta u^3$. It has no terms of degrees below two: oddness leaves only a possible linear $u$, excluded by the trace. Its degree-three term is exactly $\delta(-u^3+3a^2u)$ by the harmonic equation at that degree and the trace, with no other possible monomials by these parities. The degree-two term is a multiple of $au$. Thus the third jet of $E_*$ is symmetric. The analytic estimate of cost8-axis applied to the Poisson term gives a complex bound $C\delta$ there. In particular $E_*-T_2$ has size $O(\delta)$ in that fixed analytic neighborhood.

On a fixed real half-box,
$$
                   \|E-E_*\|_\infty\le C(\delta^2+\|x\|).           \tag{H25}
$$
Indeed $B-B_*$ is $O(\delta^2)$ by (E22). The change in the data for the Poisson term has that stated bound by (E23), (E24), (H21), and the real supremum estimate for (E20) suffices. The difference $E-E_*$ again has the trace and derivative required by cost8-axis, with $d=0$ there; hence (H25) holds on a fixed smaller **complex** ball. In (H24) one may take $D_3=C(\delta^2+\|x\|)$ and $C_E=C(\delta+\|x\|)$, by subtracting $T_2$. This is where the cubic term of the chosen sign and the second order pressure of $B$ enter. In particular
$$
               \|x'\|\le C r^3(\delta^2+\|x\|+r\delta) .          \tag{H26}
$$
All constants are uniform in the indicated small parameters for fixed bounds in (E22). Choose $M_1>4C$ and the ball
$$
                  \|x\|\le M_1 r^3(\delta^2+r\delta).
                                                                  \tag{H27}
$$
Choose $r$ sufficiently small first, then $\delta$ sufficiently small. The map to $x'$ stays inside (H27). For fixed $\delta,r$, weak convergence of $x$ on this ball and smooth convergence of $B$ give norm convergence of $x'$, by (H21), the continuity of the axis construction, (H25), and (H23). For the analytic convergence one may also take subsequences on the fixed complex ball and use identity on the real half-box. This proves compactness and continuity of this part of the map. No uniform convergence issue over a varying number of harmonic tests remains.

## 4. The full displaced graph on the reference piece

We need a genuine graph on the whole measured support of (E24), not just its germ. In the following estimates $r$ is already fixed small, with $\delta$ subsequently small. For $v=u-w(s)$, $|s|\le2L$, $|v|\le 3$, write
$$
                     g(u,s)=v^3 C_*(u,s).
$$
By (E23)–(E24), (H21), (H27),
$$
 \begin{gathered}
             C_*\le0,\qquad \|C_*\|_{C^j}\le C_{r,j}\delta
                       \quad (0\le j\le 9),\\
             C_*\le-\delta/2\quad (|u|,|s|\le1/4).
 \end{gathered}                                                     \tag{H28}
$$
In fact $w=0$ on the support of $\theta$, where $\psi=\chi=1$. The quotient of the last term by $u^3$ is bounded by $C r^{-3}\|x\|\le C M_1(\delta^2+r\delta)$ by the exact zero through order two and Taylor's integral formula. Take $r$ and then $\delta$ small enough to make this at most $\delta/4$. The $b$ correction is supported where $\chi=1$ and has $|v b|\le\delta/4$ by (E23). The remaining regions have just the nonpositive cubic factor times cutoffs. Derivatives follow by using the same integral formula and (H21), with $r$ fixed. The function $C_*$ is smooth to all orders by the axis result. The field $F$ is $O_r(\delta)$ close to $au$ in $C^5$ on a fixed smaller half-box still containing the support (allowing small positive $a$), by (E20),(E22) and the corresponding bounds through sufficiently many orders on $g$. In particular the needed $C^5$ bound uses at most nine derivatives of the datum by the local lift and Sobolev estimate.

To find the graph, put $a=v^2 h$. The exact equation after removing $v^3$ is
$$
 0=C_*+h\int_0^1 F_{au}(0,w(s)+\sigma v,s)\,d\sigma
           +v h^2\int_0^1(1-\sigma) F_{aa}(\sigma v^2 h,u,s)\,d\sigma .
                                                                  \tag{H29}
$$
This uses (E25), and holds through $v=0$ as a smooth equation. Its derivative in $h$ is at least $1/2$ for sufficiently small $h\ge0$, and its value at zero is nonpositive. There is a unique small nonnegative root, with $C^2$ norm $O_r(\delta)$ by implicit differentiation. Smoothness, including at the zero root, follows by the ordinary implicit theorem using smooth extension from the closed half-box for this purpose only. No actual value in the physical field is needed below the reference plane. Put
$$
                            H(u,s)=v^2 h(u,s)\ge0 .
$$
The root is zero where $C_*=0$. In particular the smooth compactly supported extension by zero to the whole plane is valid. Across $|s|=2L$ the derivatives tend to zero to every order because $C_*$ has this property, the coefficient functions in (H29) have bounded derivatives up to that edge, and the implicit derivative is separated from zero. Equivalently extend the right-hand side smoothly, continuing the displayed integral formula for its coefficients, and solve where the constant term has become identically zero. At $|v|=3$ there is already an open zero collar. The dependence on converging data for fixed $r,\delta$ is continuous in $C^2$ and, for smooth convergence, to every fixed order. This proves a true zero graph $F(H,u,s)=0$ above the entire reference piece.

Near zero $H=u^2 h$ and $h(0,0)>0$, with upper and lower bounds by fixed positive multiples of $\delta$. The representation $F=E+V_x$ satisfies all hypotheses of cost8-root, by (H20), the weight estimate after (H21), and (H25). Its $F_{au}(0)$ is $1+O_r(\delta)$ and $F_{uuu}(0)/6<0$ by (H28). Therefore on a fixed small real disk for the chosen parameters
$$
        |H(Y)-T_{N-1}H(Y)|
         \le C^{N+1}[N!\log^{\lambda N}(e+N)]^{1/2}|Y|^N,\qquad N\ge1 .
                                                                  \tag{H30}
$$
The constants are permitted to depend on the chosen $r,\delta$ but not on $N$.

**sharp-close**

# Return to the one physical plane wave

## 1. The finite chart and the two length scales

Use the central receiver before the plates with its full spectral controls. Flatten a small disk of the wall in the $(a,u,s)$ chart at $P$ exactly onto $a=0$, using a smooth cutoff on a disk twice as large. A smooth height and its first derivatives vanish at $P$, so this changes the embedding by arbitrarily little in $C^1$ as the disk shrinks. Transverse stability, spectral separation and the three independent derivatives of the full spectral matrix persist by the pullback and transverse-chart argument above; the derivatives are supported away from this disk. Recalibrate the spectral entries. The reference disk is an auxiliary interface for the two different real domains below. On a neighborhood of the marked point the final wall will have a nonzero quadratic term.

Specify a fixed $D$ in the common visible chart. Include both endpoints of the prescribed finite prefix and the outer arc as in the finite construction. At the **reference** wall, with physical coordinates in model units and pressure toward the fluid, prescribe the real pressure up to degree two as
$$
                           u+3u^2 .
$$
For the imaginary pressure prescribe its value and first jet initially as $u$. Include in the regular finite system the three real entries for the full room spectral defect, and both components of the complex readings at both endpoints. Each is an independent finite coordinate by the supplied receiver and illumination proofs, with the arc handled by the measure argument. Thus these prescriptions are possible, even though the quadratic coefficient is not part of the initial (R1). The leading term is still $(1+i)au$. We retain a finite regular family with this real pressure fixed through degree two, using the other listed outputs minus their targets as local coordinates
$$
                           z=(z_0,z_*) .
$$
Here $z_0$ is the real number giving the imaginary pressure value at $P$. The remaining coordinates $z_*$ include its first derivatives minus target, spectral entries and the prefix, all real coordinates. The open planar disk is fixed for this reference family. No use is made of analytic approximation on this disk. Choose a small closed parameter box inside the chart and retain strict margins above $1/2$ for the real reading on the whole arc and for the field modulus at an exposed reflected point. The finite geometry, all widths, positions, schedule, and this chart are fixed before the new small length scales.

Write $U^0=F^0+iG^0$ for the true reference field at $z$ in the box. The real and imaginary parts extend analytically through the plane by odd reflection. After the scaling $X_{\rm model}=P+\delta X$, here in the indicated orthonormal frame, put
$$
                      F^0_\delta(X)=\delta^{-2}F^0(P+\delta X).
$$
It satisfies (E22) with $B=F^0_\delta$ uniformly by Taylor's theorem and the equation. Indeed the order-three coefficient is the unique harmonic with zero trace and pressure $3u^2$, namely $T_3^o$. All fixed scaled boxes fit in the reference chart once $\delta$ is small. Choose also a fixed scaled ball about zero containing the closed boxes of the axis argument in its interior. As input use
$$
                             B=F^0_\delta+R_{\rm in},              \tag{R20}
$$
where $R_{\rm in}$ is real, odd in $a$, solves the scaled equation throughout that ball and is bounded by $\delta^2$ there. Interior estimates show that (E22) holds with a fixed enlarged $C_0$. We restrict $|z_0|\le\delta^{3/2}$ and $|z_*|\le\delta^{1/2}$ (Euclidean norm in the second group).

Use (H27) and the constructions of sharp-axis and sharp-high, with the constants now fixed by this input box. Choose $r$ sufficiently small for all required estimates, and then $\delta$ sufficiently small depending also on $r,N$ and the finite chart. We are free to require the whole physical location of the graph change separated from every finite endpoint and from the outer arc. In the reference chart replace $a_{\rm model}=0$ by
$$
          a_{\rm model}=\delta H(u_{\rm model}/\delta,s_{\rm model}/\delta).
                                                                  \tag{R21}
$$
The rest of the boundary is unchanged at this $z$. Equation (H29) gives $H\ge0$ with $\|H\|_{C^2}\le C_r\delta$, so the new exterior is a subset of the reference exterior, and the displacement has size $O_r(\delta^2)$, first derivative $O_r(\delta)$, with bounded second derivatives. All higher derivatives exist, with no uniform assertion as $\delta\downarrow0$. The prescribed transversal tangent and point remain unchanged. The room, legal domains, complete walls, connected exteriors and single seam stay in the same topological class by the small $C^1$ change. The visible cone can be kept uniform: on the changed chart the slope is small, and the corresponding mirror directions have a positive angular margin. This gives clearance as well for the entire segments to the fixed arc, using compactness off a small chart. A closed ball strictly in the room supplies a positive volume margin.

## 2. Coupled radiation with the correct real wall at a fixed point

For this computation only, use the reference exterior for a real component $F^b$ and the new exterior for an imaginary component $G^b$. Both solve the real Helmholtz equation, with real boundary values
$$
       F^b|_{\rm ref}=\delta^2 g(u_{\rm model}/\delta,s_{\rm model}/\delta),
                     \qquad G^b|_{\rm new}=0 .                    \tag{R22}
$$
The first datum is zero away from the scaled chart. On one fixed outer sphere use the **single complex** exterior radiation operator for $F^b+iG^b$ with forcing exactly that of $e^{iz_{\rm model}}$. This means splitting the usual complex truncated equation into its real and imaginary components with the same real test spaces in the undeformed case. Only the second domain is changed inside, so one can use a graph pullback for it equal to identity near the outer sphere, and the same two real components of the outer operator. At zero change the real matrix operator is exactly the invertible complex operator as a real system. The matrix therefore remains invertible with uniform inverse, since the modified volume form differs by $O_r(\delta)$ in operator norm. This step supplies neither another experiment nor a freedom in the incoming amplitude.

Pull back the second component by vertical displacement (R21) in a collar of thickness comparable with $\delta$, with a smooth cutoff equal to one at the wall, denoting the result by $\widetilde G^b$. In the truncated reference domain,
$$
       \|F^b-F^0\|_{H^1}+\|\widetilde G^b-G^0\|_{H^1}
                               \le C_r\delta^{7/2}.              \tag{R23}
$$
In fact the real datum has a lift with this bound by (E24),(H27),(H28): its value is $O_r(\delta^3)$, its gradient $O_r(\delta^2)$ in a volume $O(\delta^3)$. The imaginary form change against $G^0$ has the same dual bound. Its coefficient has size $O_r(\delta)$ there and the old gradient is $O(\delta)$ by zero trace, $|z_0|\le\delta^{3/2}$ and the bounded old derivatives. Thus (R23) follows from the joint inverse. This estimate includes the interaction between both real components at the sphere.

Define in the real reference half-chart
$$
 R_{\rm out}(X)=\delta^{-2}(F^b-F^0)(P+\delta X)
                                  -\mathscr P_\delta g(X).       \tag{R24}
$$
It has zero value on the plane by (R22), so it extends oddly as a homogeneous scaled solution across the **entire fixed physical planar chart**, with no corner imposed at the edge of the support of $g$. Its supremum on the fixed scaled ball of (R20) is at most $C_r\delta^{5/2}$. To see this in physical coordinates before the division by $\delta^2$, the subtracted half-space Poisson integral there is the frequency-one integral with datum $\delta^2 g(\cdot/\delta)$ by scaling (E20). In a fixed physical half-ball its $L^2$ norm is $O_r(\delta^{9/2})$: in a ball of radius $C_L\delta$ use the $O_r(\delta^3)$ bound and outside twice the support radius use $C_r\delta^5/|X_{\rm model}-P|^2$ from (E20) and the area $O(\delta^2)$. The other term in physical coordinates has $L^2$ norm $O_r(\delta^{7/2})$ by (R23). Odd extension, interior estimates and vanishing on the plane give an extra factor $\delta$ on the scaled ball, proving the assertion. Thus this return is in the input ball for small $\delta$. In particular no analytic extension of an exterior field across the new graph has been posited.

## 3. Return of all finite constraints and passage to the physical problem

For the finite coordinates use the following trial readings. For $z_0$ and the two imaginary first derivatives take the actual normal derivative of $G^b$ on the new wall and its chart derivatives. For the prefix take the complex derivative of $F^b+iG^b$ at the unchanged interior points. For the room matrix use the actual new room, with the same reference contour and projected basis in the same nearby spectral chart as for $z$. Call these outputs minus targets $Z^b$. There are uniform bounds
$$
           |Z^b_0-z_0|\le C_r\delta^2,\qquad
           |Z^b_*-z_*|\le C_r\delta.                              \tag{R25}
$$
For the pressure, in scaled variables subtract the reference imaginary field in the pulled-back equation. The difference divided by $\delta^3$ has bounded local $L^6$ and gradient $L^2$ by (R23), as follows by the $H^1$ Sobolev bound and change of variables. Its scaled source is bounded through the fixed orders needed for two derivatives, since the scaled coefficients differ by $O_r(\delta)$ and $G^0(P+\delta X)=O(\delta^2)$ with all required scaled derivatives. More explicitly (H29) and (E24) give scaled $C^5$ bounds $O_r(\delta)$ on $H$: $C_*$ is controlled through order nine, the field through order seven by lifting the available smooth datum ($b$ in $H^{17}$ suffices by embedding), and (H29) differentiates only up to second order in the field before implicit differentiation. Local scaled estimates with the zero trace now give the stated derivative bounds for the pulled-back difference. Undoing the coordinate differential and differentiating the normal gives the same $O_r(\delta^2)$ and $O_r(\delta)$ physical bounds: in scaled coordinates the induced unit normal and first derivatives differ from the old ones by $O_r(\delta)$ and the old scaled field has size $O(\delta^2)$. The fixed interior point bounds follow directly from (R23) and local estimates. To verify the spectral bound, the two transverse defining heights give a pullback of the room differing by $O_r(\delta)$ in $C^1$, using the chart of the initial pair. This holds in fixed coordinates as well: inverse differentials are uniformly bounded, the changed functions differ by $O_r(\delta^2)$ in value and $O_r(\delta)$ in first derivative and the unchanged reference has bounded second derivatives. Off the rim use the separated graph charts. The form perturbation and the resolvent identity on the fixed contour thus give the bound for the full matrix. These comparisons can all use one fixed transported chart from the finite receiver.

Use the return map
$$
     (x,R_{\rm in},z)\longmapsto
                 (x',R_{\rm out},z-Z^b).                          \tag{R26}
$$
It maps the closed convex product of (H27), the odd solution ball in (R20) and the chosen finite balls into itself by (H26), (R24), (R25). Use the norm on $\mathcal D$, the topology of uniform convergence on compact subsets of the open scaled ball on solutions, and the Euclidean topology on finite parameters. The odd solution ball is compact there by interior estimates. For completeness one can instead take the topology of uniform convergence on a slightly smaller closed ball still containing all the required boxes, with the same bounded extensions to the larger ball. This gives a compact convex subset of a Banach space: by analytic uniqueness a limit determines any extension uniquely, and the normal-family argument supplies the extension with the same bound.

The map is continuous and has relatively compact image. Indeed from any sequence in the input balls take a weakly convergent subsequence of the real Hilbert coordinates, a normally converging subsequence of the analytic coordinates and a convergent finite subsequence. By (H21) the potentials converge smoothly on the closed half-boxes for these fixed scales. The axis solution then converges smoothly as proved in §4 of sharp-axis. The analytic estimates in §3 of sharp-high give norm convergence of $x'$ and the graph constructions give smooth convergence of the embeddings. The coupled inverses, the pressure and interior estimates, the fixed contour projection and the odd extension estimates now give convergence of the other returns. The same argument gives continuity for norm-convergent inputs. Thus the fixed point theorem for a continuous compact self-map of a nonempty closed convex subset applies. One can see the needed version directly by approximating the compact closure of the image by finite nets in it and sending a point to a convex combination of the net points with weights proportional to the positive parts of twice the mesh minus their distances. The approximate map has a fixed point in the finite convex hull by Brouwer. A convergent subsequence of their images has the same limit as the approximate fixed points, giving (R26) exactly.

At that fixed point the scaled **actual** real component equals $F$ of (E24) throughout the reference half-box by (R20),(R24). Its value is zero on (R21) by (H29), and zero elsewhere on the final wall by (R22). The full new exterior is contained in the reference exterior by nonnegativity of $H$. Therefore $F^b+iG^b$ restricted to the whole new exterior, with the exterior continuation supplied by the single sphere operator, solves the original complex problem with zero trace everywhere, incidence $e^{iz_{\rm model}}$ of coefficient one and an outgoing difference. By uniqueness this is precisely its true total. The sources in (H20) have not entered the new exterior. The return did not set a pressure independently of this solution.

The identity $x=x'$ and (H22)–(H23) say that the actual real field has its entire symmetric jet there. The evaluations at the fixed wall point are valid from the fluid side since the real field on the larger reference region is smooth to the plane and the new wall touches it at that point. All mirror-normal rows vanish, by the elementary Cauchy recursion for the difference odd under the exchange. The physical chart after (R21) obeys the required one-point bounds by (H30), with the fixed rescaling absorbed into its constants. The quadratic coefficient of $u_{\rm model}^2$ is $h(0,0)/\delta>0$. The value and slope of the imaginary pressure are the exact prescribed ones by $Z^b=0$. The real pressure value is zero; its $s$ derivative is zero because the axis gradient vanishes, and its $u$ derivative is $F_{au}(0)=1+O_r(\delta)>1/2$ by (H25),(H21) and the scaling. The matrix has zero defect. The separated two-dimensional spectral space remains the entire space at one by continuity on and inside the isolating contour. The prefix is exact. The arc and independent wall test keep their strict margins by (R23) and local regularity on the unchanged cleared regions. The differing fields at the reflected-wall test or the real arc therefore exclude a physical mirror match.

This construction tests the regularity threshold. It is not used as a candidate for equality after the strict independent checks. In particular the auxiliary reference uses a planar disk and the local displacement is cut off; there may be unchanged planar parts outside the calibrated disk. No inference about realizability of a mirror match with that restriction is drawn. The assertion about the Taylor weight is local at the **changed** point on an actual smooth complete body, for which a fixed purely planar Taylor jet would miss this range of weights. The finite starts, analytic radii and the final scales need not remain uniform as $\lambda\downarrow1$. Restoring arbitrary $k,d$ by $X_{\rm phys}=P_* X_{\rm model}/k$ with $P_*e_z=d$ changes the FF4 amplitude to $k^{-1}F_A(P_*^T\omega)$; the incident coefficient remains one, derivatives rescale by the appropriate powers and the chamber level becomes $k^2$.


**Global change of the finite construction.**

Keep the target and arc margins. In the following chapters we also require analyticity of the entire exposed open side. They use the same estimates proved above with the listed changes in input, central pressure and the return map. All necessary antecedents are supplied in this manuscript. References to filenames indicate the corresponding chapters. The optional replacement in the last section is an interface for subsequent work.

**cost9-start**

# 在全体外露开面实现解析性：有限实参考体

本组作者稿沿用同轮 ../mt-20261221 下的 illumination、receiver、sharp-axis、sharp-high、sharp-close，以及 ../mt-spectrum-20261221 下的 sp7-helmholtz。以下只替换 sharp-close 中全局几何与辅助实迹的选择。其余命题以前述各章证明成立为前件。记 \(M(x,y,z)=(-x,y,z)\)，物理模型保持 \(k=1,p=e^{iz}\)，局部直角坐标
\(a=(z-b-x)/\sqrt2,\ u=(z-b+x)/\sqrt2,\ s=y\)；
指向流体的导数记为 \(\partial_\nu\)。

**范围。** 对任意固定的 \(\lambda>1\) 和有限前缀，在 sharp-end 的实物构造上可以附加下列结论：整个连通外露开面 \(\partial A\cap\{x>0\}\) 实解析，无一个平面开片。物理外域的两相仍使用同一入射。这里的“外露”取 receiver 中的开面，不含横截缝。隐藏侧和缝仍只保证完整光滑性。高阶单点权仍是
\[
      M_n=(n!\log^{\lambda n}(e+n))^{1/2}.
\]
该取法本身不适合作为等场候选。中央缝还有独立非零压力，远板镜像处的非零读数也没有消除。固定非零外弧可从目标中删去，不影响机制。并未给出 \(\lambda=1\) 的特殊目标可解性。

分工如下。本文建立有限实参考族，cost9-ring 处理远端零压曲线的无损解析反演，cost9-close 完成真实域、尾迹和闭合。三个文件共用同一有限几何和其小参数族。参考面可以在 \(P\) 附近暂时含一个平面盘。

## 1. 有正号控制的中央体

取 sharp-close 的中央有限参考体和保谱变量，先不接板。把中央平面开片取足够小，保证 \(u=0\) 在该盘上就是缝，\(x=u/\sqrt2\)。取小常数 \(c>0\)，其与轴逆参数的次序见 cost9-close。把实压力二阶目标改为
\[
                    q_{\rm tar}=u+3u^2+c s^2 .                   \tag{A1}
\]
在整块中央壁上给光滑实压力目标，近 \(P\) 等于 (A1)，在中央体的闭正侧除 \(P\) 外严格正。用非负截断插值到常数一即可。接管位置远离缝。虚压力仍在 \(P\) 取原来的零值和线性项 \(u\)，可任意光滑延拓。相应地要求参考实压力满足
\[
 \begin{split}
 q^0(0,s)&\ge (c/2)s^2,\qquad
 \partial_u q^0(u,s)>3/4 \quad\text{在充分小的固定盘内},\\
 q^0&>0 \quad\text{在中央缝其余部分和靠缝正侧}.                 \tag{A2}
 \end{split}
\]
后一个要求只在远离接管的紧区域保留。第一行由保二阶 jet 和有界的三阶余项保证。

这里可同时要求任意固定有限精度的压力逼近。事实上 illumination 首节的对偶证明直接给出代数平面响应在
\(C^m(\partial C;\mathbb C)\times\mathbb C^d\)
中稠密，其中 \(d\) 包含所有互异有限流体读数，取 \(m\ge4\)，\(C\) 是中央体。消去所有列的连续复对偶是一个壁上有限阶分布 \(T\) 和有限点源组合，恰由该节的转置解、Rellich、点奇性和零解蕴含 \(T=0\) 的证明消除。以实空间看，允许复系数也给出同一稠密性。先减去原单平面的列，逼近目标。再以一组固定有限列小校正，使各指定 jet 和有限读数完全准确。这些是有限坐标的独立读数。稠密逼近的误差可先选到足以支付该固定逆矩阵。

若同时指定任意的外弧严格裕量，用 arbitrary 首节的测度论证再加入该弧的连续函数空间。整壁分布不影响弧附近的源奇性，弧与端点又相离。然后应用 illumination 的代数重复、成对抵消补秩、移位、散射传递和 receiver 的真实连管加厚。只在极限的代数模型上使用平面叠加。选足够大但固定的盘距和足够小但固定的正厚度，保留 (A2) 及同一有限方程的正规零点。后一步仅需在远离接管的中央紧壁片上有 \(C^3\) 收敛，已由 receiver 的固定片边界估计给出。

因此所有其余正侧实压力零点，都在远离缝和中央调整区的一个紧集 \(K\) 的内部。以后可在 \(K\) 上用实解析参考嵌入。取初始球面参数化，和由各有限控制运输得到的邻近族。对所需任意高但有限的空间 \(C^j\) 范数连同一次参数导数，以球谐有限和近似，固定光滑截断使其在 \(K\) 的较大邻域等于近似，在整缝和中央片附近等于原嵌入。可同时在远离中央的隐藏壁作这种近似。重新校准有限方程。小扰动保住 (A2)、拓扑、参考压力 jet、有限雅可比和双重谱位，因各域的变分拉回、局部边界估计、横截室的轮廓投影在这些范数下连续。分离区可以留出多层缓冲带，使一切非解析拼合都避开 \(K\)。有限参数小闭盒上 \(K\) 内的解析图有一致的复邻域，因球谐和的次数已经固定。

## 2. 远端实压力的横截化

即使参考体正侧远离缝之处有实压力零，也可使其全都为正则零，且不损失任何有限条件。这里给出细节，以免把复压力无零假设加给真实单向波。

暂时固定刚才校准后的参考体。记 \(U^0\) 为其真实总场，
\(q^0=\partial_\nu\Re U^0\)。在 \(K\) 上，\(q^0\) 实解析。所需解析边界正则性也可由 cost9-ring 第一节的局部切向参数法和 Cauchy 初值递推得到。它不可能在任何开壁片恒零，否则实部以零 Cauchy 数据跨界零延拓，在连通外域恒零，和入射实部加 \(O(|X|^{-1})\) 的远处渐近矛盾。故在任一零点 \(Q\in K\) 取正交切向坐标 \(y\) 且 \(y(Q)=0\)，有有限首项
\[
                q^0(y)=q_l(y)+O(|y|^{l+1}),\qquad q_l\ne0
\]
其中 \(q_l\) 为 \(l\) 次齐次多项式。取 \(h\in C_c^\infty(1<|y|<2;\mathbb R)\) 使次数 \(\le l\) 的多项式矩全零，且
\[
                  \int h(y)\,q_l(y)|y|^{-3}\,dy\ne0 .            \tag{A3}
\]
确有这种 \(h\)，因为 \(q_l(y)|y|^{-3}\) 不是环上的多项式。限制到经过一个非零值的直径两段即可看出，若 \(l\ge3\) 则次数 \(l-3\) 的齐次多项式与其反向奇偶性冲突。

用实法速 \(h_\sigma(y)=h(y/\sigma)\)，其支撑环不动 \(Q\) 本点。其余有限等式的一阶变化均为 \(O(\sigma^{l+3})\)。确实，每个场读数形导等于对边值 \(-h_\sigma \partial_\nu U^0\) 的固定出射解读数。核在 \(Q\) 邻域光滑，因为全部压力读数和流体点读数均分离。三个谱矩阵导数亦为光滑核，使用 receiver 的精确重谱变分式，在反射后移动外壁或直接移动内壁，支撑远离交棱。面元和压力因子都包含在光滑核中。Taylor 展至 \(l\) 次后用消矩即得该界。考虑形导中由纯虚边值 \(-i h_\sigma\Im\partial_\nu U^0\) 产生的解，它在一固定远球上连同一阶导数也按同一消矩为 \(O(\sigma^{l+3})\)。该解的实部在壁上为零，取截断球上的出射算子，其剩余外球强迫同阶小。因此由固定逆与局部零迹估计，实部在 \(Q\) 的法导亦为 \(O(\sigma^{l+3})\)。

实边值 \(-h_\sigma q^0\) 的出射解记 \(W_\sigma\)。在 \(Q\) 平移转正并按 \(\sigma\) 吹起，以 \(\sigma^l\) 除解，得极限为上半空间边值 \(-h q_l\) 的实调和 Poisson 解。为核对极限，原边值有 \(H^1\) 提升范数 \(O(\sigma^{l+1/2})\)，由在厚度 \(\sigma\) 的管内乘截断直接得到。固定截断球的有界逆给出解的同阶 \(H^1\) 和 \(L^6\) 界。吹起后在扩大区域上梯度 \(L^2\) 和函数 \(L^6\) 一致有界。每个固定半球上图和边值光滑收敛，缩放波数趋零，局部椭圆估计给出子列光滑收敛到界。极限在全半空间保持上述能量和 \(L^6\) 界，其唯一性由零迹差的奇延拓和整空间调和 \(L^6\) 唯一性得出。由 Poisson 核
\[
 \partial_\nu\Re W_\sigma(Q)=
 -\frac{\sigma^{l-1}}{2\pi}\int h(y)q_l(y)|y|^{-3}dy
                       +o(\sigma^{l-1}).
\]
在已固定的有限校准变量中，取唯一选定方阵修正以保持所有旧方程，所需速度 \(O(\sigma^{l+3})\)，对 \(Q\) 的导数影响同阶。即使校准还移动 \(Q\)，在固定参数化上跟踪即可。因此校准后的实压力值在 \(Q\) 有独立非零参数导数。

选每个零点一个这样的参数方向，靠连续性、紧性只须有限个。合用隐函数定理保持原有限等式，在所有零点上参数和壁变量联合的实压力映射横截零。外侧紧余集有正离零裕量。在参数与壁变量乘积中的零流形上，向参数空间投影，Sard 定理给出任意近的正则值；在该参数处，壁变量方向的梯度不为零。这是光滑有限参数的应用。此时环速可能破坏解析性，故再对这一个选定小扰动及其余正规有限族在 \(K\) 上做一次上述解析近似和校准。横截性在 \(C^1\) 下开，全部零曲线仍留在原紧集内部。

## 3. 固定零曲线坐标

以校准中心为 \(z=0\)，保实压力二阶 jet (A1) 恒定，\(z\) 用 sharp-close 的其余坐标。在 \(z=0\) 的正侧远区实压力零集为有限条互离的实解析闭曲线（也允许为空）。这是紧的一维正则流形，可由有限个连通流形图覆盖。各曲线有实解析环管坐标 \((t,v)\)，\(t\in\mathbb R/\ell\mathbb Z\)，\(v\) 取沿壁上压力梯度的坐标，使
\[
                      q^0_{z=0}(t,v)=v .                         \tag{A4}
\]
例如取解析弧长参数和 \(\nabla q^0/|\nabla q^0|^2\) 的流。各管互离且缩到仍在解析区内。对邻近参考族用同一抽象坐标，经嵌入运输，保持管和稍大邻域的统一解析界。在 \(|v|\le4d\) 上可要求 \(\partial_v q_z^0>3/4\)，在 \(|v|\ge d\) 的管内符号仍为 \(v\) 的符号。取 \(d>0\) 充分小，固定之。空间法向管和所有使用的小邻域也可一致选择。至此所有有限几何选择、解析常数和非退化裕量固定，再选高阶校准的小尺度。

**cost9-ring**

# 真实参考壁上零压曲线的解析位移

沿用 cost9-start 的实解析壁管 \((t,v)\)，\(t\) 周期为 \(\ell\)，\(|v|<4d\)。固定位于整个管及稍大空间管外侧的截断大球和自由外球算子。记 \(P_A\) 为整个参考外域的复出射 Dirichlet 解算子，
\(\Lambda=\partial_\nu\Re P_A\) 作用在实数据上。只需处理任意有限个互离的上述管。所有常数允许依赖固定族。

## 1. 局部解析性与同时位移下的核

先说明所用正则性。在小解析壁图写空间管
\[
           X(t,v,n)=B(t,v)+n\,\nu(t,v).
\]
对两个壁参数作小常量平移，用支在图内、与平移量无关的光滑截断，使在更小图上恰为真实平移，延伸到空间管并在外球附近等于恒等。位移可在参数内乘只依赖原点位置的固定截断。由于 \(X\) 对变量解析，在有限个固定阶 \(C^j\) 范数下，拉回映射、雅可比及其逆对于平移量在一个小复盘内全纯且一致有界。对每个实际平移这是一张保持参考域的微分同胚。拉回的散射变分式是原可逆式的范数小解析扰动，故逆在该复盘内全纯，主部保持小扰动的强椭圆性。

对零迹壁片上的原齐次 Helmholtz 解，若其它强迫在平移支撑外，则拉回解随平移量在 \(H^1\) 中解析，由局部零迹估计在更小图上有 \(C^j\) 一致界。特别其法导在壁参数中解析。局部解也满足此结论，只需先在更大图中乘一个截断并在变化支撑外产生体源；该截断解就是具有此体源的出射解。若给定壁值解析，直接在更小图的拉回解用解析变化的迹并提升，或先由 Cauchy–Kowalevski 构造解析的局部同迹解相减。最后，有解析值迹及法导迹的齐次解，依 Cauchy–Kowalevski 跨界，和真实解之差具零 Cauchy 数据，由跨界零延拓和唯一延拓为零。此处不从光滑 Dirichlet 数据单独推断一般解的跨界解析性。

取 \(\alpha(v)=1\) 对 \(|v|\le d/4\)，支于 \(|v|<d/2\)。在空间管实现
\[
                 (t,v)\longmapsto(t+\tau,v+p\alpha(v))          \tag{B1}
\]
在 \(|v|\le3d\) 内的平移，外面截断。用 \(K(t,v;t',v')\) 表示 \(\Lambda\) 离对角的核，源端按参数 Lebesgue 测度写，已经含真实壁面积因子。则
\[
 \mathcal K(\tau,p;t,t',v)
 =K(t+\tau,p;t'+\tau,v+p\alpha(v))(1+p\alpha'(v))
\]
对实 \(\tau,p\) 可同时延为一致小复盘上的全纯函数，且
\[
             |\mathcal K(\tau,p;t,t',v)|
         \le C D^{-3},\qquad D=(|t-t'|_\ell^2+v^2)^{1/2}>0 .        \tag{B2}
\]
若 \(\Lambda\) 含取实部运算，先取复出射算子的全纯参数族，再将它与参数共轭反射后的共轭族平均。空间实输入时与所需实核一致。

以下给出核界的验证。两个固定拉回边界点 \(X,Y\) 的距离与 \(D\) 可比，在小 \(D\) 时只需同一图，较大 \(D\) 用固定分离常数。对复参数拉回式，取 \(X\) 附近支在半径 \(\eta D\) 以内的光滑边界近似点源，\(L^1\) 范数有界，\(\eta\) 小且固定。其解在 \(Y\) 附近半球有 \(L^2\) 范数 \(\le C D^{-1/2}\)。事实上，对任意 \(L^2\) 范数至多一且支在该半球的源，以双线性转置零迹式解，源在 \(H^{-1}\) 中的范数由 \(H^1\to L^6\) 及体积界至多 \(CD\)，故反解的 \(H^1\) 范数至多 \(CD\)。在 \(X\) 附近用局部齐次零迹边界估计，转置解法向通量的上确界至多 \(C D^{-3/2}\cdot CD\)。此式由尺度 \(D\) 缩放、零迹 Poincaré 和单位半球上的固定阶椭圆正则性得到。与上述近似点源配对，转置公式就给出了所述 \(L^2\) 界。再在 \(Y\) 取零迹边界导数，其大小至多 \(C D^{-5/2}D^{-1/2}\)。所有局部估计常数对小复参数一致，因为实强椭圆式仅受小复扰动，缩放系数通过任意需要的固定阶有界。法向通量、参数面元及法导之间的换算因子解析有界。对每个实参数让源趋向点源，得到离对角光滑核，其存在亦由上述转置估计对光滑源逐阶微分和分离正则性给出。近似核的局部有界全纯性、正规族和实参数上的唯一极限，给出 (B2) 的全纯性和界。交换两点的记号即可把 \(X\) 取作源端。

还需说明代入三阶消失数据时确实只用离对角核。对 \(C^3\) 数据在评价点消失至二阶，靠近该点乘半径 \(\eta\) 的截断，能量提升为 \(O(\eta^{7/2})\)，在该尺度的边值除以 \(\eta^3\) 后固定 \(C^3\) 有界。缩放和局部估计给出的法导 \(O(\eta^2)\) 趋零。余下数据核公式按 (B2) 绝对收敛，取极限即得无附加局部项的普通积分。

## 2. 环上算子无损

令 \(\beta(v)\) 为光滑截断，\(0\le\beta\le1\)，在 \(|v|\le d\) 等于一，在 \(|v|\ge 2d\) 为零。取实 \(p(t)\) 于 \(H^m(\mathbb R/\ell\mathbb Z)\) 的小球，\(m=20\)。本节 \(p\) 指曲线位移，不是照射。令
\[
     b_p(t,v)=\beta(v)(v-p(t))^3,\qquad
     \mathscr T(p)(t)=(\Lambda b_p)(t,p(t)).
\]
则 \(\mathscr T\) 是小球内 \(H^m\to H^m\) 的实解析映射。且将输入函数和输出同时作周向平移时，对应的共轭算子关于平移量亦为实解析。后一个性质不要求每个试验输入都解析。

事实上用源变量 \(t'=t-z,\ v'=v+p(t)\alpha(v)\)，由 \(\beta(v')=\beta(v)\)，得对应同时平移 \(\tau\) 后的算子
\[
 \mathscr T_\tau(p)(t)
 =\int\!\!\!\int
 \mathcal K(\tau,p(t);t,t-z,v)\,\beta(v)
       [v+p(t)\alpha(v)-p(t-z)]^3\,dv\,dz .                       \tag{B3}
\]
即若 \(S_\tau p(t)=p(t+\tau)\)，则
\(\mathscr T_\tau(S_\tau p)=S_\tau\mathscr T(p)\)。
注意 (B1) 在核中只代入一个标量 \(p(t)\)，没有把整条未知曲线当作解析嵌入。

把 (B2) 在第二参数展开，Cauchy 估计及 \(t,t-z\) 的同时平移给出其 \(j\) 次系数和该系数至多 \(m\) 次 \(t\) 导数的上界 \(C_m^{j+1}D^{-3}\)。在近对角区括号为 \(v+p(t)-p(t-z)\)。对至多 \(m-2\) 阶的 \(t\) 导数，每一这样的因子在上确界中仍为 \(O(D)\)，因为 \(H^m\) 嵌入 \(C^{m-1}\)。对总计至多 \(m\) 次微分，至多一个因子接受 \(m-1\) 或 \(m\) 个导数，把该因子放 \(L^2(dt)\)，无需其保留 \(D\) 的小量。其余低阶因子放上确界，至少两次消失仍在。因而积分的 \(H^m\) 界由可积的 \(D^{-1}dv\,dz\) 支配，系数只损失 \(C_m^{j+1}\) 及可吸收的 Leibniz 多项式。离对角区无奇性。这些估计逐个多线性因子成立，给出小球上幂级数和一切较小球上的导数收敛。关于 \(\tau\) 的解析性来自同一估计在稍小复盘上的一致性。

## 3. 闭零环与真实根

设 \(Q(t,v)\) 为给定解析实函数，在共同复邻域内接近 (A4) 或其充分小的一致解析扰动，取 \(\partial_v Q>2/3\)。用小常数 \(\epsilon>0\) 解
\[
                 Q(t,p(t))-\epsilon\mathscr T(p)(t)=0.           \tag{B4}
\]
当 \(Q\) 充分接近 \(v\) 时左边对于 \(p\) 的导数在小球上接近恒等，减去左端得收缩，唯一小解对 \(Q\) 及核连续。把 \(Q\) 改成 \(Q(t+\tau,v)\) 并用 (B3) 后，映射随 \(\tau\) 在同一 Banach 空间解析。由解析隐函数定理及局部唯一性，解恰为 \(S_\tau p\) 并对 \(\tau\) 解析，故 \(p(t)\) 在整个圆上实解析。实解析半径只需对最终已选解为正。

在实际联合方程中，\(Q\) 为除本环源 \(-\epsilon b_p\) 之外的所有试验项的实法导。其余环的贡献与本环分离，故对前者的未知也有有界连续的导数。若还有与本环分离的非解析尾迹，先在联合小球上用 Lipschitz 收缩解出所有未知，再把其余试验项冻结重用上段论证即可。此时 \(Q\) 在 \(|v|<d/2\) 上解析足够，所需的统一界由第一节的局部解估计给出。

设最后试验实场 \(F\) 在 \(|v|<d\) 的迹为 \(-\epsilon(v-p(t))^3\)，法导 \(q(t,v)\) 满足 \(q(t,p(t))=0\) 且 \(\partial_v q>1/2\)。取指向流体的真实法坐标 \(n\)。迹、壁均解析，故 \(F\) 在近环处跨界解析。令 \(w=v-p(t)\)，以 \(n=w^2 h\) 代入，消去三次得
\[
     -\epsilon+h\int_0^1 \partial_v q(t,p(t)+\sigma w)\,d\sigma
       + w h^2\int_0^1(1-\sigma)F_{nn}(t,v,\sigma w^2h)\,d\sigma=0.
\]
系数均解析，\(h\) 方向导数在小解处有正下界，故有实解析小正解 \(h=O(\epsilon)\)。由固定阶估计，其前五阶导数均为 \(O(\epsilon)\)，只需 \(F\) 的相应固定阶界和 \(p\) 的 \(H^{20}\) 界。该零图在 \(w\ne0\) 时严格位于参考外域。在 \(w=0\) 处虽与参考相切，仍由上述方程得到解析性。环外若另加不解析的光滑尾迹，先令尾迹在 \(|v|\le d\) 恒零，起用它时 \(q\ne0\) 且已有严格正位移，故只须在内点对真实场作解析隐函数。整个环的构造只用了参考实部的一个标量迹，没有增加入射相位。

**cost9-close**

# 实迹尾项、三组小方程及同一真实外域

本文依赖 cost9-start 与 cost9-ring，使用 sharp-axis、sharp-high、sharp-close 的原记号。这里只写替换及其估计。以 \(A=A_z^0\) 表示有限校准参考体，以 \(X=(a,u,s)\) 表示缩放变量，物理模型坐标加下标 \({\rm ph}\)。在平面盘上有 \(Y_{\rm ph}=\delta (u,s)\)。\(X\) 的原点是 \(P\)。参考体的指向流体法向管长度记 \(n\)，平面盘内 \(n=a_{\rm ph}\)。固定的有限参数 \(z\) 如 (R20) 所述，\(P_A\) 为真实出射的边值解算子，\(R_A\) 为零迹出射的 \(\Delta+1\) 体源逆。

## 1. 一个任意光滑的小尾迹

在所有参考体共有的紧抽象壁上选一列非负光滑函数 \(\psi_j\)，使每个点的每个邻域中都有一个支在该邻域且在该点为正的 \(\psi_j\)。例如用一组可数基和嵌套的平滑截断。取 \(c_j>0\) 使各固定阶 \(m\) 的 \(\sum_j c_j\|\psi_j\|_{C^m}\) 均有限。定义
\[
  \phi(t)=\begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
 \quad
 W(q)=\sum_j c_j\psi_j
   \{\phi(\min_{\operatorname{supp}\psi_j}q)
        -\phi(\min_{\operatorname{supp}\psi_j}(-q))\}.
\]
这是连续实函数空间至任意固定 \(C^m\) 的有界 Lipschitz 映射，因为最小值算子 \(1\)-Lipschitz 且 \(\phi'\) 有界。\(q\ne0\) 处 \(W(q)\) 具有同一严格符号。在每个点、每阶空间导数都有
\[
                   |\partial^j W(q)|\le C_j\phi(|q|),            \tag{C1}
\]
因每个出现的最小值不超过该点的相应带号值。若 \(q\) 光滑，则 \(W(q)/q^3\) 以零填补 \(q=0\) 之后非负且光滑。事实上在 \(q\ne0\) 处逐阶求导仅损失 \(|q|^{-1}\) 的固定幂和 \(q\) 的有限阶范数，所有导数趋零；在零集上用 \(|q(Y)|\le C|Y-Y_0|\) 对差商归纳即可。此除法对有界的任意固定光滑范数族有对应的一致界和连续性。它不要求 \(q\) 的零是正则零。

取 \(\epsilon=\delta^{100}\)。取壁上的 \(\mu_\delta\in[0,1]\) 如下。

* 在中央 \(\max(|u|,|s|)\le1/8\) 为零，在 \(\max(|u|,|s|)\ge1/4\) 的中央外圈为一。
* 在各远端实压力管 \(|v|\le d\) 为零，\(|v|\ge3d/2\) 为一。选 \(\beta>0\) 直至 \(|v|<2d\)。
* 其它位置为一。中央用固定缩放截断，故在原坐标每个固定 \(C^j\) 范数至多 \(C_j\delta^{-j}\)。

这里允许在中央核心及各远环各自的过渡带 \(\mu_\delta\) 取零，因为已有核心迹在那里保持严格立方符号。全壁的附加实迹定义为
\[
               g_e=-\epsilon\mu_\delta W(q).
\]
稍后 \(q\) 将是整个试验实场的真实参考壁法导，而非指定目标。

## 2. 一套全局试验实场

取包含所有材料、测点和作图管的固定大球，在截断球内的余隙选一个包围它的自由环带 \(J\)。输入除 (R20)、(H27) 所用的有限 \(z\) 及高阶变量 \(x\) 外，改用
\[
             f\in L^2(J;\mathbb R),\qquad\|f\|_2\le\delta^{13/4}.
\]
该变量代替原局部奇解析返回。把 \(x\) 的输入球改成
\[
             \|x\|_{\mathcal D}\le M r^3(\delta^2+c\delta+r\delta).     \tag{C2}
\]
取 \(V_x\) 如 (H20)，其 \(\|\,\cdot\,\|_\infty\le C\|x\|\)，每固定 \(C^j\) 范数 \(\le C_jr^{-j}\|x\|\)。中央变量 \(y\)、\(w,b\) 由 (E27) 给出，中央缩放迹 \(g\) 用 (E24)，物理参考壁上的 \(g_c=\delta^2g(Y_{\rm ph}/\delta)\) 以零延拓。远环上的 \(p_i\) 为 cost9-ring 的未知，令 \(g_d=-\epsilon\sum_i b_{p_i}\)。取
\[
 \begin{split}
       g_{\rm all}&=g_c+g_d+g_e,\\
       F_{\rm tr}&=F^0+\Re P_A g_{\rm all}+\Re R_A f,\\
             q&=\partial_\nu F_{\rm tr}.
                                                                    \tag{C3}
 \end{split}
\]
这里 \(F^0=\Re U_A\)。实场在全体作图管内齐次。它将在固定点等于真实实部。未对 \(F_{\rm tr}\) 单独施加一个替代出射条件。

对给定的 \(y,p_i\)，先在 \(C^0\) 上用收缩解 (C3) 的最后一式，即将 \(g_e\) 中的 \(q\) 作为迭代变量。固定参考族有 \(\|\partial_\nu P_A g_e\|_{C^0}\le C\|g_e\|_{C^4}\)，差值的 Lipschitz 常数为 \(O(\epsilon\delta^{-4})\)。各个给定项连续，故唯一可解。对于 \(y,p_i\) 的小固定 Sobolev 球，\(q\) 的依赖一致 Lipschitz，例如 \(g_c\) 在物理 \(C^4\) 范数的差至多 \(C_r\delta^{-2}\|\Delta y\|_{H^m}\)，故 \(q\) 的 Lipschitz 界至多 \(C_r\delta^{-2}\)；此处不需小量。实迹 \(g_e\) 的物理 \(C^j\) 范数为 \(O(\epsilon\delta^{-j})\)，差值至多 \(C_{r,j}\epsilon\delta^{-j-2}(\|\Delta y\|+\sum_i\|\Delta p_i\|)\)。以下所需 \(j\) 不超过 32，即使再损失缩放因子 \(\delta^{-2}\) 各估计也远小于 \(\delta^3\)。较高阶只在尺度固定后使用。高阶项对于 \(y\) 的低阶估计可取与 \(r\) 无关的常数，因为 \(w=0\) 在 \(\theta\) 的支撑上。

## 3. 中央方程和远环方程的联合求解

在中央平盘，写
\[
        F(X)=\delta^{-2}F_{\rm tr}(P+\delta X)
              =B(X)+\mathscr P_\delta g(X)+T_e(X),                 \tag{C4}
\]
其中 \(T_e=\delta^{-2}\Re P_A g_e(P+\delta X)\)，其余项归入 \(B\)。

\(B\) 在整个固定物理平面盘上零迹，齐次并可奇延拓。对 \(B-F_\delta^0\) 用下列估计。

1. \(\Re R_A f\) 有物理 \(H^1\) 界 \(C\delta^{13/4}\)。奇延拓、内部估计和零迹使在固定缩放盒内、除 \(\delta^2\) 后的各固定 \(C^j\) 界为 \(C_j\delta^{9/4}\)。远环项在平盘分离并零迹，界为 \(C\epsilon/\delta\)。
2. 对 \(\Re P_Ag_c\) 减掉平面半空间积分，用 (R24) 相同的物理 \(L^2\) 和奇延拓估计。对 \(y\) 在小球上的差，物理提升有 \(H^1\) 范数 \(\le C\delta^{5/2}\|\Delta y\|_{H^m}\)，因为值的差 \(O(\delta^2\|\Delta y\|)\)，一阶导差 \(O(\delta\|\Delta y\|)\)，支撑体积 \(O(\delta^3)\)。相应物理平面积分的 \(L^2\) 范数 \(\le C\delta^{7/2}\|\Delta y\|\)，按 (R24) 的远近分解直接得出。因此缩放后 \(B\) 对 \(y\) 的 Lipschitz 常数为 \(C_j\delta^{3/2}\)。在 \(y=0\) 及最终 \(\|y\|=O(\delta)\) 时，\(g\) 的 \(C^1\) 范数为 \(O(\delta)\)，原 (R24) 的 \(O(\delta^{5/2})\) 缩放估计成立。这里 (C2) 及 (H21) 给 \(V_x\) 的 \(C^1\) 界，\(r\) 先固定。
3. 未扰动场满足
\[
 F^0_\delta=T_2+\delta T_3^o+c\delta(as^2-a^3/3)+O_{\rm ref}(\delta^2)
\]
在全部所需缩放盒和各固定阶成立，由 (A1) 和调和三次递推即得。

中央仍解 (E28)，其中 \(F\) 改用 (C4)，即强制
\(q(P+\delta(0,w(s),s))=0\) 于 \(|s|\le2L\)。同时各环解 (B4)，其中 \(Q\) 为从 (C3) 扣掉该环自己的贡献后的实际法导。远环相互分离，环上中央项及其关于 \(y\) 的差分别有 \(O(\delta^{5/2})\) 和 \(O(\delta^{5/2})\|\Delta y\|\) 的所需固定阶界，直接用分离处零迹估计。半径区 \(|v|\le d/2\) 内尾迹也分离。故所有远环方程减去 \(p_i\) 后在 \(H^m\) 小球上的 Lipschitz 常数可取 \(<1/8\)，包括对中央变量的依赖。它们在 \(y=p_i=0\) 处的缺陷趋零，由 (A4) 及 \(z\to0\) 即得。

按 sharp-axis §§2–4，(E28) 的左端可写成
\[
    y+\mathscr A_L(\gamma y)+\zeta(s)c\delta s^2+\mathscr E_{\rm rem},
        \qquad
      \|\mathscr A_L(\gamma y)\|_{H^m}\le (C/L)\|\gamma y\|_{H^m}.       \tag{C5}
\]
确切地说 \(\mathscr A_L\) 是 (E27) 中 \(b\) 的截断和周期像误差。sharp-axis §2 的交换子界只用输入 \(\gamma y\) 支在 \(|s|\le4\)，故其误差用 \(\|\gamma y\|\) 而非整圈 \(y\) 范数控制。余项在足够小固定球上有小 Lipschitz 常数，包含对所有远环变量的依赖。这来自上述 \(B\) 变化界、尾迹界和 sharp-axis §3，特别是其核估计保持 \(H^{m-3}\to H^m\) 而无导数损失。明确地，在解处
\[
    \|\mathscr E_{\rm rem}\|
       \le C_L\|x\|+O_{{\rm ref},L,r}(\delta^2)
                 +C_L(\delta+\|y\|)\|y\| .                        \tag{C6}
\]
这里 \(V_x\) 的贡献按该章 §4 只要 \(O(\|x\|)\)，不把中心的高导数损失放入 \(C_L\)。\(T_e\) 用小 \(C^{m+2}\) 界即可，毋须在试验 \(w\) 上预先假设其迹消失。

用积空间最大范数或有限等价加权范数，减去各方程左端是收缩，获得唯一小解，
\[
               \|y\|\le C_L(c\delta+\|x\|)+O_{{\rm ref},L,r}(\delta^2).
\]
这一估计也可在所有远环变量的小盒上直接先由 (C5) 得到。解在所有输入上连续。光滑性不需要 \(W\) 对函数可微：在解处冻结已经得到的尾迹 \(g_e\)、返回 \(B\) 和 \(T_e\)，重用 sharp-axis §4 的平移论证即得 \(y\) 光滑。各环则冻结其它实际贡献，用 cost9-ring §3 得 \(p_i\) 解析。固定尺度下对应的光滑收敛也从同样的冻结论证得到。事实上 \(q\) 在 \(C^0\) 收敛已使 \(W(q)\) 在任意固定阶收敛。

## 4. 常数次序、正侧压力与高阶校准

先取 \(L\) 足够大，选 (C2) 的 \(M\)（本章此字母指半径常数），再取 \(c>0\) 小，然后固定有限体，先小 \(r\)，最后小 \(\delta\)。以下给出各次序所需的界。由 (C5) 乘 \(\gamma\) 并吸收 \(C/L\) 项，
\[
      \|\gamma y\|\le C_1 c\delta + C_L\|x\|
                                   +O_{{\rm ref},L,r}(\delta^2).
\]
\(C_1\) 可与 \(L\) 无关，因 \(\gamma\) 的固定支撑。由一维嵌入和 (C5)
\[
   |y(s)+c\delta s^2|\le (C_2/L)c\delta+C_L\|x\|
       +O_{{\rm ref},L,r}(\delta^2)\qquad(3\le |s|\le 2L).
\]
各固定 \(\|x\|/(c\delta)\) 的上界可按 (C2) 用先 \(r\) 后 \(\delta\) 任意缩小。因此 \(w=0\) 于 \(|s|\le3\)，且 \(w\le0\) 于 \(|s|\le2L\)。这一符号是试验解本身的可证性质。

在物理平面小固定盘内有 \(\partial_{u_{\rm ph}}q>1/2\)，因为 (A2) 以及 (C4) 中平面 Poisson 项的物理二阶导数至多 \(O_r(\delta)\)。后者在缩放支撑附近用局部估计，远离两倍缩放支撑直接微分核。其它项用奇延拓或尾迹小界。故 \(|s|\le2L,\ u>0\) 时 \(q>0\)。对 \(|s|\ge2L\) 仍在物理小盘内，再看 \(u=0\)。把平面迹拆成未平移的奇三次项、该项的平移差及其余两项。仅对第一项和后两项在该轴点用 (E21)，对平移差使用一般边界正则性。未平移的奇三次项对 \(u=0\) 的贡献恰为零，\(|w|\le C_L\delta\) 导致的缩放法导误差至多 \(O_L(\delta^2)\)，因平移后的三次项之差在所需固定阶范数即为此量。\(b\) 项支在 \(|s|<L\)，其 \(L^2(ds)\) 范数至多 \(C c\delta\)，由 (E27)、(E26) 和 \(\gamma y\) 的界可取与 \(L\) 无关的 \(C\)。故它在 \(|s|\ge2L\) 的物理法导贡献至多 \(C c\delta^2 L^{-5/2}\)，由距离至少 \(L\)、核界 \(CL^{-3}\)、\(L^1\) 花费 \(O(\sqrt L)\) 和缩放因子 \(\delta\) 得到。此处物理距离有界，(E21) 的余弦因子不增阶。高阶小迹的同一贡献至多 \(C\delta\|x\|L^{-3}\)。剩余物理返回和尾迹为 \(o(\delta^2)\)。这些误差小于 (A2) 给出的 \(c\delta^2s^2/2\)，故 \(q(0,s)>0\)。中央正侧的其余闭区域由原正裕量处理。最终在全部正侧参考壁，除远端的各个解析零环外，\(q\) 不消失。

高阶校准用 \(E=F-V_x\)。中央 \(\max(|u|,|s|)\le1/8\) 内，\(g_e\) 恒零，
\[
               E(0,u,s)=-\delta u^3+u^4 b(s),\qquad
               E_a(0,0,s)=0 .
\]
因此 cost8-axis 仍给出固定小球的解析恢复，并和 sharp-high §3 一样排掉全部低角模。以该章的同一个 \(E_*\) 为比较，在固定缩放小盒内实上确界的误差是
\[
              C_L(c\delta+\|x\|)+O_{{\rm ref},L,r}(\delta^2).
\]
这是由 (C4)、(C6) 和 Poisson 的上确界界得出。差的迹和轴条件满足 cost8-axis，因此同一界在更小固定复球上成立。高阶逆 (H24)–(H26) 遂给
\[
            \|x'\|\le C_L r^3(c\delta+\|x\|+r\delta)
                              +O_{{\rm ref},L,r}(r^3\delta^2).     \tag{C7}
\]
取 \(M>8(C_L+1)\)，可先取 \(c\) 使 \(M c\) 和 \(C_Lc\) 足够小，不依赖后面有限族中的常数。取 \(r\) 使 \(M r\) 和 \(M r^3(c+r)/c\) 足够小，再由 \(\delta\) 吸收具有固定常数的二阶项到 \(c\delta\) 中，故 \(x'\) 落在 (C2)。这也同时实现了前面关于 \(\|x\|/(c\delta)\) 的要求。

## 5. 非负零图在全壁拼合

在中央，设 \(v=u-w(s)\)。由以上小量，sharp-high (H28) 仍成立：\(|v b|\le\delta/4\)，且高阶项在 \(w=0\) 时除以 \(u^3\) 的绝对值至多 \(Cr^{-3}\|x\|\le\delta/4\)。因此 \(g/v^3\le0\)，并在中心盒内 \(\le-\delta/2\)。在 \(|s|\le2L\) 及中央支撑的稍大 \(u\) 区间，\(q/(\delta v)\) 光滑且有正下界，因为轴方程和 \(\partial_{u_{\rm ph}} q>1/2\)。由 (C1)
\[
      \frac{\delta^{-2}g_e}{v^3}
              =-\epsilon\delta^{-2}\mu_\delta
                 \frac{W(q)}{q^3}\left(\frac{q}{v}\right)^3\le0 .
\]
缩放所需 \(C^j,\ j\le9\) 范数远小于 \(\delta\)，用 \(q=\delta F_a\) 及缩放 \(F\) 的有限阶有界性和 (C1) 逐阶微分即可。于是 (H29) 用总迹代替 \(C_*\)，给 \(a=H=v^2 h\)，\(h\ge0\)，\(\|H\|_{C^5}\le C_r\delta\)；这里 \(a,H\) 均为缩放坐标。其法向导数除以 \(v\) 的积分因子仍有正下界。若需在 \(|s|=2L\) 周围写在同一开盒上，可把 (E28) 的 \(\zeta\) 一开始取到 \(|s|\le 2L+1\) 恒一。其支撑仍在 \(|s|<3L\)，所有估计不变。

在各远环的 \(|v|\le d\) 用 cost9-ring §3，\(|v|\ge d\) 的远环过渡带上 \(q\) 非零，主迹与尾迹的符号均与 \(q\) 相反。只要 \(\mu_\delta=0\)，主迹就保持严格符号。在其它仅有尾迹之处用真实物理法坐标 \(n\)，令 \(n=q^2 h\)。方程写成
\[
     -\epsilon\mu_\delta W(q)/q^3+h+
                  qh^2\int_0^1(1-\sigma)
                        \partial_n^2F_{\rm tr}(\sigma q^2h)\,d\sigma=0.
                                                                  \tag{C8}
\]
这在任意零集上也光滑。二阶系数在所需作图管内一致有界：在中央附近由平面 Poisson 物理二阶估计，其它位置由分离正则性。故有唯一小非负解。高阶微分不会影响小解的存在。具体地在固定物理管内，\(F_{\rm tr}\) 至七阶导数按固定 \(r\) 至多 \(C_r\delta^{-8}\)，更精确地用平面核、局部提升和奇延拓可取第 \(j\) 阶 \(\le C_r\delta^{-j}\)（\(j\le 10\)）。\(q\) 的第 \(j\) 阶可取 \(C_r\delta^{-j}\) 因一阶已经有界，在缩放图亦然。把空间尺度缩为 \(\delta\)，所有 (C8) 的系数在该尺度至五阶有界，因 \(\partial_n^2F_{\rm tr}\) 在该尺度同样有界到五阶，且 \(q\) 和 \(W(q)/q^3\) 亦如此。隐函数中若同时对 \(h\) 求导，每次至多再损失 \(\delta^{-1}\)。等价地先置 \(h=\epsilon b\) 后除以 \(\epsilon\)，该损失被 \(\epsilon\) 吸收。因此 \(q^2h\) 的物理 \(C^5\) 范数为 \(O_r(\epsilon\delta^{-5})\)。远环过渡带直接由 \(q\) 有正的绝对值下界得 \(O_r(\epsilon)\)。

这些图在重叠处相同。远管交叠区压力有固定离零界。中央的交叠可选在 \(g_c\) 已为零的开领，在那里 \(q/(\delta v)\) 有正下界；(C8) 的小根转换到中央 \(H=v^2h\) 变量仍为小根，因 \(q/(\delta v)\) 同时有上界。在 \(v=0\) 处由连续性拼合。各处的非负图均在真实参考外域的闭包内，局部非负根方程在 \(h=0\) 若使用光滑延拓作隐函数，评价原场只用 \(h\ge0\)。

新壁的每个 \(x>0\) 点都实解析。中央 \(x_{\rm ph}=\delta(u-H)/\sqrt2>0\) 必有 \(u>0\)，因此 \(q>0\)，\(v>0\)，且主迹或尾迹至少一个严格负，故 \(H>0\)。远环压力零点由解析根处理。其它正侧在 \(q\ne0\) 时也有严格正位移。所有这些严格正位移根均为参考流体内实解析 \(F_{\rm tr}\) 的正则零：中央真实法向导数为 \(\delta v\) 乘 (H29) 的 \(h\) 导数，(C8) 对应 \(q\) 乘其 \(h\) 导数，远环同理。故物理零面作为内点解析子流形，与用于参数化的光滑参考面是否解析无关。需补核对负侧参考点能否因位移变成正侧。离缝固定距离者不能；缝上除中央小盘外 \(q\) 在参考两侧的一个共同邻域严格正，尾迹严格负，故即使跨越也在上述内点论证内。中央使用准确的 \(x_{\rm ph}\) 公式。因而没有漏掉缝附近的新外露点。

近原点 \(F=E+V_x\) 且 \(F_{au}(0)>1/2\)，真根 \(H=u^2h\) 有 \(h(0,0)>0\)。cost8-root 直接给出 (H30)。由于正侧连通而且接近 \(P\) 的正侧上有非零的二次弯曲，解析恒等定理排除该正侧任何平面开片。这里并不声称沿整条接缝解析。

## 6. 返回真实波

将 (R22) 中实迹改为 \(g_{\rm all}\)，虚部分量在上述新壁取零，外球仍为原单一复出射算子及系数一的平面波强迫。由 (C8) 估计，中央核心外的附加位移可用固定物理厚度或厚度 \(\delta\) 拉回，范数损失均远小于 \(\delta^{7/2}\)。在中央用原厚度 \(\delta\) 的拉回，两者用固定缩放分割函数拼合，交叠处仅有超小尾迹位移。真实法向管在平面处就是原竖直拉回。总体 \(C^1\) 小量 \(O_r(\delta)\)，位移 \(O_r(\delta^2)\)。附加实迹有物理 \(C^1\) 界 \(O_r(\epsilon\delta^{-1})\)，故可在固定壁管提升。于是 sharp-close §2 的可逆性和 (R23) 不变，§3 的压力、流体内测点和全谱矩阵估计 (R25) 不变。其关键局部假设仍是 \(G^0(P+\delta X)=O(\delta^2)\) 和缩放 \(H\) 至五阶为 \(O_r(\delta)\)。壳室、拓扑和射线净空均由同一小 \(C^1\) 扰动保持。

记耦合解为 \(F^b,G^b\)，令
\[
       E_0=F^b-F^0-\Re P_A g_{\rm all},\qquad
       f'=[\Delta,\chi]E_0 ,
\]
其中 \(\chi\) 在 \(J\) 内侧为一、外侧为零，过渡紧支于 \(J\)。\(E_0\) 在截断球内解齐次方程并在参考壁上零迹。(R23) 和实迹提升使其 \(H^1\) 范数至多 \(C_r\delta^{7/2}\)，故 \(f'\) 落回输入球，且由环带内点正则性有紧像。以
\[
                     (x,f,z)\longmapsto(x',f',z-Z^b)
\]
替代 (R26)。连续性和紧像仍成立。对有界输入列分别取 \(x,f\) 的弱收敛子列和 \(z\) 的收敛子列。\(V_x\) 在各固定闭半盒上光滑收敛，\(\Re R_A f\) 在所有参考壁管上光滑收敛（体源分离、固定图拉回、弱唯一极限）。联合收缩与冻结论证给所有构造量的光滑收敛，特别参考零迹根在任意零集上的连续性由 (C1) 和 (C8) 保证。中央 \(E\) 在缩小的固定复球有一致解析界，且实 Taylor 系数逐个收敛，从而高阶返回按 sharp-high §2 依范数收敛。此处无需假设整个参考壁上的场都解析。其余各项同 sharp-close。由闭凸球上的紧映射不动点得到真实闭合。

在固定点，由零迹、紧截及出射唯一性
\[
                         R_A f'=\chi E_0 .
\]
因此在所有作图管内有 \(F_{\rm tr}=F^b\)。每个实际零图的法位移都非负，新外域是参考外域子集。于是实部限制到新外域、与 \(G^b\) 合并，正是给定唯一入射的真实总场。虚拟体源和环带坐标均不属于该总场的方程。全部实镜面行、近临界单点权、虚压力有限读数、完整室双重谱、单体合法性和有限前缀按 sharp-close 最后两段得出。

**独立反检验。** 原构造的远板测试在此仍可保留，读数点随壁移动，由分离和局部估计仍有严格模长裕量。另在固定平盘中选择 \(s_{\rm ph}\ne0\) 小且与 \(\delta\) 无关，(A2) 给出横截缝附近严格正实压力。交缝移动趋零，真实实部法导在该区仍有正裕量。若实际镜像同场，则此横截交缝上的真实总场梯度必须为零：从共同外侧两个独立零壁的切平面导数在交缝同为零，切平面之和张成三维空间。故本加强构造没有排除这些独立物理障碍。其严格新增点只在于，保持上述全部校准及 \(\lambda>1\) 同阶代价时，能用同一真实单体去掉外露面上的所有平面开片，并使该开面处处解析。

## 7. 替换高阶返回时的接口

本章可将 (H23) 的特定 Riesz 返回换成另一个返回，条件如下。

* 输入 \(x\) 的势仍满足 (H20)–(H22) 的全部使用性质，包括低角模消去、弱收敛到闭半盒上的光滑收敛、各固定阶界和 cost8-root 所需的负半空间指数矩。若不改变 (H20)，这些性质自动保留。
* 对本章的实际解析输入 \(E\)，返回 \(x'\) 使 \(E+V_{x'}\) 的全镜像奇 jet 为零，并有 (C7) 的量级。影响 \(c\delta\) 首项的常数在选 \(c\) 和有限参考族前须可界定，允许依赖预先固定的高阶方案。允许把另一个 \(o(\delta)\) 误差放进 (C7) 的括号，只要在固定 \(L,M,c,r\) 后对整个输入球一致。高阶返回还须在 §6 的紧化列上依范数收敛。若其只依赖 \(E\)，已有的逐项收敛加一致解析界足够检验相应的连续性。
* 若需附加实流体读数，要求返回同时精确消除这些读数。特别地，若都在中央固定缩放小球内，满足 \(a>0\) 且在最终壁上方，则应直接对场 \(E+V_{x'}\) 的线性读数操作。在不动点该场等于真实缩放实部。在 (C3) 的试验阶段不应将 \(E+V_{x'}\) 和 \(E+V_x\) 混同。
* 较远有限读数仍须按 (R25) 处理，且与变化盘保持独立的物理正距离。靠近 \(P\) 的新增无限读数不由那里的内点估计自动支付。若附加读数涉及真实虚部或其他额外输入，须另核对其对应的实现、代价与紧性。

在这些前件下，§§1–3 只计算当前输入，§4 的最后一步只用上述上界使返回留在 (C2)，§5 只用输入球估计，§6 再用返回紧性和不动点等式。因此该替换保留本组作者稿的外露开面解析性，不要求附加读数的线性逆在全体非解析场上有界。


**New simultaneous endpoint construction.**

We use the physical result just proved with the high-order return replaced as in the cost9 interface. For the final construction the letter $l$ denotes $\lambda$ and $D$ in a differential operator denotes the angular operator, distinct from the fixed scalar schedule shift. In the argument for the arbitrary tails there are no assumptions on the number or separation of sample points additional to the schedule and the stated sums. All constructions of auxiliary functions and corrections are given below.

The following chapters use the variables $Z=X/r$ of (H20), i.e. physical coordinates $P+\delta r Z$. The scaled wave number is $\kappa=\delta r$. Write $M$ for exchange of $a,u$, $t=(a+u)/\sqrt2$, $x=(u-a)/\sqrt2$. Here $\rho$ without a subscript will denote a large pole distance, not the transverse radius in (H1). Put
$$
 \Phi_l(v)=v^2/\log^l(e+v),\qquad l>1.
$$
Use densities $f=x_0 w_l^2$ where $w_l$ is (H1) with $\gamma=1,\lambda=l$ and $x_0$ is in its projected real Hilbert space (the $x$ of H20). Set
$$
 \|f\|_{[l]}=\|f/w_l\|_2,\qquad
 {\cal V}_f(Z)=\int_{\mathcal A}
 \frac{\cos(\kappa |Z-\xi/R^2|)}{R|Z-\xi/R^2|}\,f(\xi)\,d\xi .           \tag{D1}
$$
The five angular moments of $f$ vanish on almost every measured semicircle, using ordinary angular integration. This condition and the norm characterize the density space. Increasing $l$ gives a contraction inclusion, since the angular factor is unchanged and the radial weight increases. Multiplication by a radial factor commutes with $J$.


# Keeping all the old moments and all earlier probes

## 1. Exact normal kernels and their harmonic representatives

Continue the conventions of (D1). Fix $1<l_0\le l\le l_*$, with $l_0,l_*$ fixed, and take $0<\kappa\le1$ sufficiently small for (H4) at $l_0$. All the radii below are at least $100$, with polar directions $e=e_\theta$ on the specified arc. A point is denoted $i=(\rho_i,e_i)$, distinct points having distinct locations. Write
$$
 \begin{split}
 K_i^\kappa(\xi)&=
 \left.\partial_{Z_x}\frac{\cos(\kappa|Z-\xi/R^2|)}
                             {R|Z-\xi/R^2|}\right|_{Z=e_i/\rho_i},\\
 K_{\rho,e}^0(\xi)&=\frac{\rho^3 \xi_x}{|\xi-\rho e|^3},\\
 Q_i(\xi)&=K_i^0(\xi)+\int_0^1 L_{\rho_i}(v)K^0_{\rho_i/v,e_i}(\xi)\,dv,
 \quad
 L_\rho(v)=\sum_{j\ge1}
       \frac{(-\kappa^2/(4\rho^2))^j}{j!(j-1)!}\,
               v^{3/2}(1-v)^{j-1}.                              \tag{D7}
 \end{split}
$$
Here $R=|\xi|$, $\xi_x=(\xi_u-\xi_a)/\sqrt2$. The harmonic kernel follows by direct differentiation at zero frequency and the inversion formula for distance. All kernels change sign under $M$. The harmonic representative $Q_i$ is well defined off the ray from $\rho_i e_i$ to infinity in direction $e_i$, by local uniform convergence with derivatives. On $\mathcal A$, $|Z-\xi/R^2|\ge c(\rho_i^{-1}+R^{-1})$ at the indicated evaluation, by positive angular separation from every measured direction. Hence $|K_i^\kappa|\le C(1+R)$ and its measured norm is bounded independently of the node.

For a finite high-mode antisymmetric harmonic test polynomial $P$ as in (H3), take real $b_i$ on a finite node list. Set
$$
 Q=P+\sum b_iQ_i,\qquad Q^\kappa=\mathcal H_\kappa P+\sum b_i K_i^\kappa,
 \qquad D=\Omega(\Omega^2+1)(\Omega^2+4),\quad
 \Omega=a\partial_u-u\partial_a .
$$
Then, with $Q_n$ the harmonic homogeneous Taylor terms of $Q$ at zero,
$$
         Q^\kappa(\xi)=\sum_n S_n(\kappa/R)Q_n(\xi)
                 \qquad(0<R<20).                                 \tag{D8}
$$
Here are details of this transfer. In the variables $Z,\xi/R^2$ the smaller radius on the stated range is the radius of $Z$. In the expansion of $\cos(\kappa |Z-Y|)/|Z-Y|$ in unit-sphere harmonics of degree $n$, the Newton term is multiplied by
$$
       T_n(\kappa|Z|)S_n(\kappa|Y|),\qquad
       T_n(y)=\sum_{j\ge0}\frac{(-y^2/4)^j}{j!(n+3/2)_j},
$$
where the subscript denotes the rising factorial. Indeed projection in the two angles couples only equal degrees by the spherical harmonic addition formula. The radial equation in the smaller radius has only its regular branch, with the stated factor by coefficient recursion. Its leading coefficient as a function of the larger radius satisfies the other radial equation. Expansion of the cosine in powers of distance shows only powers $-1-n+2j$ there, by taking the homogeneous degree $n$ in the smaller vector. Its leading singular term is the Newton one. The regular branch beginning at $n$ has the opposite parity of powers and cannot enter. The singular series is (H3) by the radial equation. All projections and differentiations here can be done at a strict ratio below $1/4$, by convergent Taylor expansion in the smaller vector or the geometric decay of the Newton angular coefficients with bounded radial multipliers for fixed radii. Differentiation at $Z=e_i/\rho_i$ in $x$ is tangential. For the Newton kernel the result after division by $R$ is $K_i^0$, so its Taylor components in $\xi$ acquire exactly these two factors. The beta integral for $(n+3/2)_j^{-1}$ and $K^0_{\rho,e}(v\xi)=vK^0_{\rho/v,e}(\xi)$ give the $v^{3/2}$ in (D7), proving (D8).

Under $D$, the identity (D8) holds termwise by angular invariance of radial multipliers. Write $U=DQ$, $U_n=DQ_n$ and $U^\kappa=DQ^\kappa$. On each ray in $a<0$ we can continue (D8) for $U^\kappa$ to all $R>0$ in the following form:
$$
 U^\kappa=U+
 \sum_{j\ge1}\frac{(\kappa^2/2)^j R^{-2j}}{j!}
 \left[
 \sum_{n<j}\frac{U_n}{\prod_{h=0}^{j-1}(2n-1-2h)}
 +\frac{2^{-j}}{(j-1)!}\int_0^1
        v^{-j-1/2}(1-v)^{j-1}
          (U(v\xi)-\sum_{n<j}U_n(v\xi))\,dv\right].               \tag{D9}
$$
This is (H15) on the small ball. On any compact radial subinterval take a complex neighborhood small enough for the full dilation segment to avoid all the rays of (D7). The Taylor remainder in the integral is bounded by $C^{j+1}v^j$ there, using convergent Taylor expansion near zero, and elsewhere a geometric bound on the subtracted terms and boundedness of $U$. This gives locally normal convergence, justifying continuation. Evaluation at $u<0$ follows also by exchange. No convergence of the homogeneous expansion at a radius beyond a pole is required.


# A harmonic Green test whose prescribed poles cost only the admissible logarithm

In this chapter $\xi=(a,u,s)=(t,x,s)$ in the two orthonormal frames related by $a=(t-x)/\sqrt2,u=(t+x)/\sqrt2$. Use the wedge
$$
            \mathcal W=\{a,u>-L\},\qquad L=20,
$$
and any target $X=(t_X,x_X,s_X)$ with $|X|\le5$. Reflection $M$ changes the sign of $x$. Keep $D=\Omega(\Omega^2+1)(\Omega^2+4)$ with $\Omega=t\partial_x-x\partial_t$ as in (D7)–(D9). Write
$$
               \Phi_l(r)=r^2/\log^l(e+r).
$$
Fix $0<\mu<l-1$ and $A>0$. We first construct a real even function $W_X$ whose distributional Laplacian in $\mathcal W$ is
$$
                 -2\pi(\delta_X+\delta_{MX}).                     \tag{P20}
$$
Uniformly in the target, the function and all fixed derivatives decay on the closed wedge at least as $C e^{-c\Phi_{1+\mu}(|\xi|)}$ at large radii. In addition, the integral of $|W_X|+|\nabla W_X|$ on both faces against $\exp(C_1\Phi_l(|\xi|))$ is bounded uniformly for every fixed $C_1$. Below we give its additional estimates along complex directions. All constants may depend on the fixed exponents.

## 1. Regular part and the location of the poles

Take a large constant $C_0>1$ to be fixed and use principal logarithms and powers. Define
$$
       H(Z)=Z/[\operatorname{Log}(C_0+Z)]^\mu,\qquad
       c_*=\left(\int_0^\infty e^{-A H(v^2)}\,dv\right)^{-1}>0,
       \qquad
       R_0(Z)=-c_*\int_0^1 e^{-A H(y^2 Z)}\,dy .
$$
This regular part is holomorphic wherever the scaled segments encounter no cut for $H$. In particular it is regular near zero. Put
$$
         Z_X(t,s)=(t-t_X)^2+(s-s_X)^2+x_X^2.
$$
The proposed function is
$$
 W_X(\xi)=\tfrac12\left(\frac1{|\xi-X|}+\frac1{|\xi-MX|}\right)
       +\partial_x\left[x\,\mathrm{avg}_{\omega\in S^2}
             R_0(Z_X(t+i x\omega_1,s+i x\omega_2))\right] .        \tag{P21}
$$
The average here is understood by the contour below. Near $x=0$ the ordinary average suffices. For a holomorphic input $G(t,s)$ the corresponding expression
$\partial_x[x\operatorname{avg}G(t+i x\omega_1,s+i x\omega_2)]$ is harmonic at small $x$, with trace $G$ and zero $x$ derivative. In fact its series is
$$
      \sum_{j\ge0}\frac{(-1)^j x^{2j}}{(2j)!}
                  (\partial_t^2+\partial_s^2)^jG(t,s),
$$
by integration of powers of a linear form against the normalized sphere measure, whose one-coordinate marginal is uniform on $[-1,1]$. The odd powers vanish. The computation applies locally by convergence of the Taylor series and also proves evenness.

For $x\ge0$, parametrize $(\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)$ with $0\le h\le1$; its radial measure is $h\,dh/\sqrt{1-h^2}$ times normalized angular measure. Use the complex contour $\varphi+i\chi(\varphi)$ with $\sinh\chi(\varphi)=\sin\varphi$ and the differential factor $1+i\chi'(\varphi)$. For $x<0$ use evenness. With $b=xh$, the two arguments $t',s'$ on the contour satisfy
$$
 \Re t'=t+b\sin^2\varphi,\qquad
 (\Re t')^2-(\Im t')^2-2(\Im s')^2
                         =t^2-b^2+2b(t-b)\sin^2\varphi .          \tag{P22}
$$
For the limiting wedge $t\ge|x|$ this implies $\Re(t'^2+s'^2)\ge |s'|^2$. Moreover $|t'^2+s'^2|\asymp(t+|s|)^2$ there: on the compact set $t+|s|=1$ a zero forces $s'=t'=0$, hence $t=0$ and $b=0$, a contradiction.

In the actual closed wedge $t\ge |x|-\sqrt2 L$, for large $r=|\xi|$ we therefore have
$$
            |Z_X(t',s')|\asymp r^2,\qquad
                       \Re Z_X(t',s')\ge-C r .                    \tag{P23}
$$
For example shift $t$ by $\sqrt2 L$ before applying the preceding comparison. The shifts and target change the quadratic by $O(r+1)$. These bounds apply also with small fixed complex perturbations of $t,x,s$ near their real values. On the remaining compact set all these arguments have bounded size. Take $C_0$ sufficiently large for this compact part. For large $r$ the rays of (P23) have arguments at most $\pi/2+O(1/r)$ in absolute value, and the entire segments from zero to them avoid both cuts in $H$ (increase $C_0$ if needed). Thus the deformed expression is analytic locally across the whole closed wedge. For small positive $x$ one may deform from the original angular circle by contour integration, since on each compact set of $t,s$ the arguments stay near the real nonnegative axis as $x$ goes to zero. Periodicity cancels the vertical ends. Harmonicity, reality and the even extension of the regular part now hold throughout the wedge by real analytic continuation. Consequently (P20) holds, including for coincident poles. No singular integral over a complex pole needs a boundary prescription.

## 2. The cancellation at infinity

On positive real $Z$ the full trace is
$$
       G_*(Z)=\frac1{\sqrt Z}+R_0(Z)
          =\frac{c_*}{2\sqrt Z}
             \int_0^\infty e^{-A H(Z+y)}(Z+y)^{-1/2}\,dy .       \tag{P24}
$$
This formula with a **horizontal** integral continues to the large arguments of (P23) by the identity theorem, using the open slit plane. In fact in this region
$$
    \Re H(Z)\ge \frac{c|Z|}{\log^{1+\mu}|Z|},\qquad
    \Re H'(Z+y)\ge\frac{c}{\log^\mu(e+|Z|+y)}\quad(y\ge0).
$$
For the first bound use the argument of $Z$ diminished in absolute value by $\mu|\arg\operatorname{Log}(C_0+Z)|$ near either imaginary ray. If $|\arg Z|\ge\pi/4$ this diminution is at least $c_\mu/\log |Z|$, exceeding the $O(|Z|^{-1/2})$ possible excess. On the remaining angles the cosine is bounded below. For the second bound differentiate $H$; the multiplier after removing the inverse logarithmic power is $1-\mu (Z+y)/[(C_0+Z+y)\operatorname{Log}(C_0+Z+y)]$, tending uniformly to one. Also $|Z+y|\asymp |Z|+y$. Equation (P24) thus gives
$$
              |G_*(Z)|\le C(1+|Z|)^C\exp[-A\Re H(Z)].            \tag{P25}
$$
Indeed the portion $0\le y\le |Z|$ costs at most a polynomial, and on $y\ge |Z|$ the additional decay in the exponent is at least $cy/\log^\mu(e+y)$.

For $|t|+|s|$ large in the shifted wedge, one may evaluate the **whole** expression (P21) using the same deformed average with $G_*(Z_X(t',s'))$ alone. At $x=0$ this gives the Newton trace plus its regular correction. The average of the first term $Z_X^{-1/2}$ gives the Newton pair for small $x$ by its Cauchy series, and the identity continues along the entire segment from $0$ to $x$ because (P23) holds there with large radius, and the poles are avoided. The large-radius estimate now follows from (P23)–(P25) by Cauchy on the fixed small complex neighborhoods, with polynomial losses absorbed into the indicated decay. On bounded portions of the faces the poles have distance at least $L-5$, so uniform bounds there follow directly from (P21). This proves the weighted face bound because $\mu+1<l$.

## 3. Input on each oblique ray

Take $c_m=\cos\lambda_m,\ d_m=\sin\lambda_m$ for $\lambda_m=\pi/[12(m+1)]$, $e_m=(c_m,0,d_m)$ and $\psi_m=\arcsin(c_m/\sqrt2)$. Then $\cos(2\psi_m)=d_m^2>0$. For any fixed translation $T_m>0$, along the complex parameter $\sigma$ with $|\arg\sigma|\le\psi_m$ and $|\sigma|$ sufficiently large,
$$
 \begin{split}
    F_X(\sigma-T_m,e_m)
       &=(\partial_x D W_X)((\sigma-T_m)e_m),\\
    |(\sigma\partial_\sigma)^j F_X(\sigma-T_m,e_m)|
       &\le C_{m,j,A'}\exp[-A'\Re H(\sigma^2)]\qquad(0<A'<A).
                                                                  \tag{P26}
 \end{split}
$$
This is a holomorphic continuation from positive real parameters. Indeed (P24) supplies the trace there with $Z_X=\sigma^2+O_m(|\sigma|+1)$, with the same error on fixed complex neighborhoods of the two tangential arguments. All derivatives in $x$ at zero are obtained by harmonic recursion, the odd ones vanishing. Thus every displayed derivative uses just finitely many tangential derivatives and polynomial factors. For large $\sigma$ we have $\Re H(\sigma^2)\ge c_m'\Phi_\mu(|\sigma|)$ and $|H(Z_X)-H(\sigma^2)|\le C_m(|\sigma|+1)$ by the formula for $H'$. This absorbs all these losses by (P25) and Cauchy. The constants are uniform over the target ball. The angular strictness used here is particular to each oblique direction. A uniform strictly positive lower bound for $d_m$ is not assumed.


# Exact cancellation on arbitrary separately summable tails in the shifted wedge

We now correct the Green test of (P20)–(P26), using the exact radial correction of (P28). The proof supplies the tube extension and the half-plane interpolation in full, with their shifted domains, the fifth angular derivative and the two radial variables in the Volterra operator. The choices of the retained tails are uniform over the target ball.

## 1. Uniform assertion and input hypothesis

Use
\[
 t=(a+u)/\sqrt2,\quad x=(u-a)/\sqrt2,\quad
 \Omega=t\partial_x-x\partial_t,\quad D=\Omega(\Omega^2+1)(\Omega^2+4).
\]
Fix \(L>0\), in particular \(L=20\), and put
\(\mathcal C_L=\{a,u\ge-L\}=\{t\ge |x|-\sqrt2 L\}\).
Write \(R=(t^2+x^2+s^2)^{1/2}\),
\(\Phi_h(R)=R^2/\log^h(e+R)\).
Let \(l>1,\ 0<\mu<l-1\), and fix any \(C_{\rm face}>0\). Define
\[
       \mathcal L_l(W)=\int_{\partial\mathcal C_L}
         (|W|+|\nabla W|)e^{C_{\rm face}\Phi_l(R)}\,dS .
\]
For \(m=0,1,\ldots\), write
\[
  \theta_m=\frac{\pi}{12(m+1)},\quad c_m=\cos\theta_m,\quad
  \gamma_m=\sin\theta_m,\quad h_m=\gamma_m/c_m,\quad
  \psi_m=\arcsin(c_m/\sqrt2),\quad
  \alpha_m=\frac{\pi}{2\psi_m},\quad
  e_m=(c_m,0,\gamma_m)_{t,x,s}.
\]
Then \(\cos(2\psi_m)=\gamma_m^2>0,\ 2<\alpha_m<3\). Set
\[
 B>\sqrt2 L+10,\qquad T_m=B/c_m,\qquad
 \mathfrak h(Z)=\frac{Z}{[\operatorname{Log}(C_0+Z)]^\mu},
             \qquad \mathfrak H(\zeta)=\mathfrak h(\zeta^2) .     \tag{P27}
\]
Use principal branches and a fixed sufficiently large \(C_0\) depending only on \(\mu\). The shift \(T_m e_m\) has the **same \(t\)-coordinate \(B\) for every direction**. This will prevent the extension to a later closed sector from missing its required domain.

For a function \(W\) harmonic where its readings are taken let
\[
 \begin{split}
   F_m[W](\rho)&=(\partial_x D W)(\rho e_m),\\
   q_m[W](\rho)&=\rho^3\mathcal R F_m[W](\rho),\\
   \mathcal R F(\rho)&=F(\rho)+\int_0^1 L_\rho(v)v^{-3}F(\rho/v)\,dv,\\
   L_\rho(v)&=\sum_{j\ge1}
          \frac{(-\kappa^2/(4\rho^2))^j}{j!(j-1)!}
                              v^{3/2}(1-v)^{j-1}.                \tag{P28}
 \end{split}
\]
Here \(0<\kappa\le\kappa_*\) with \(\kappa_*<\infty\) fixed. This is (P28), including its radial correction.

Fix numbers
\[
                 A_{-1}>A_0>A_1>\cdots>A_\infty>0,\qquad
                       \inf_{m\ge0} A_m\ge A_\infty .
\]
The initial real input \(W_*\) may have singularities in a fixed bounded region away from the faces, as long as the readings at large radii are defined. Suppose on each direction \(m\), for sufficiently large \(|\zeta|\), the function \(F_m[W_*](\zeta-T_m)\) extends holomorphically to the interior of \(|\arg\zeta|\le\psi_m\), with six continuous logarithmic derivatives up to the sides and the uniform bounds
\[
 \left|(\zeta\partial_\zeta)^j F_m[W_*](\zeta-T_m)\right|
       \le C_{m,\epsilon}(1+|\zeta|)^{C_{m,\epsilon}}
         e^{-(A_{-1}-\epsilon)\Re\mathfrak H(\zeta)}
                      \qquad(0\le j\le6) .                        \tag{P29}
\]
One fixed \(\epsilon\in(0,(A_{-1}-A_0)/2)\) suffices. The bounds are required uniformly over the input family and \(\kappa\); there is no requirement of uniformity as \(m\to\infty\). In the notation of (P26), \(\theta_m=\lambda_m,\ \gamma_m=d_m,\ \mathfrak h=H,\ \zeta=\sigma\). Thus (P26) with \(A=A_{-1}\) gives precisely the required input for \(W_*=W_X\), uniformly for \(|X|\le5\).

For each \(m\) let \(\mathcal J_m\) be any prescribed subset of its original progression with
\[
                 \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty .
\]
For each fixed \(\kappa>0\) use both given nodes
\[
           \rho_j^v=\kappa\big(D_{\rm off}+(2j+v)^{1/3}\big),
                   \qquad v=0,1 .                               \tag{P30}
\]
Only a finite prefix of each \(\mathcal J_m\) will be removed. The prefix may depend on \(\kappa\), the family bounds and the lists. It is fixed **before** choosing an individual input or a finite set of nodes on which to test.

**Conclusion.** For any prescribed \(\varepsilon_*>0\), these prefixes can be chosen so that, for every finite collection of retained nodes and every input, there is a real, even-in-\(x\) harmonic correction \(W_{\rm cor}\) on a neighborhood of \(\mathcal C_L\) with
\[
  q_m[W_*+W_{\rm cor}](\rho_j^v)=0
                \quad\text{at the selected nodes},\qquad
  \mathcal L_l(W_{\rm cor})\le\varepsilon_* .                     \tag{P31}
\]
The correction is a finite sum, with no limit across infinitely many directions required. All fixed derivative norms on the wedge with a factor \(e^{c\Phi_{\mu+1}(R)}\) for some fixed \(c>0\) are bounded uniformly over the finite collections and inputs, with an additional interior estimate using \(e^{c'\Phi_\mu(R)}\) on \(|x|\le t/2,\ t\ge0\). One can require any fixed finite number of these derivative norms to be at most \(\varepsilon_*\) as well. All bounds are uniform for \(0<\kappa\le\kappa_*\) with the above convention on the starting indices. The correction adds no new singularities and no source in the open wedge.


## 2. A holomorphic function with prescribed values on one shifted sector

Fix a direction \(m\) for now. The following tube is in the **translated** variables
\[
       \tau=t+B,\qquad \sigma=s+B h_m,\qquad
       \mathcal T=\{\Re\tau>0,\quad
                  (\Re\tau)^2>(\Im\tau)^2+2(\Im\sigma)^2\}.
\]
Put \(Z=\tau^2+\sigma^2\), \(v=\sigma/\sqrt Z\). Then
\(\Re Z>|\sigma|^2,\ |v|^2<\cos(\arg Z)\).
On the new line \((t,s)=(c_m\rho,\gamma_m\rho)\), the variables become
\[
    (\tau,\sigma)=(c_m\zeta,\gamma_m\zeta),\quad
       \zeta=\rho+T_m,\qquad Z=\zeta^2,\quad v=\gamma_m ,
\]
and the open sector is exactly \(|\arg\zeta|<\psi_m\). On another direction \(l'\) (the index is denoted by \(l'\) to distinguish it from the weight exponent), use its own \(\zeta=\rho+T_{l'}\). The same translated coordinates of step \(m\) then read
\[
          \tau=c_{l'}\zeta,\qquad
          \sigma=\gamma_{l'}\zeta+B(h_m-h_{l'}).                 \tag{P32}
\]
The difference in the second coordinate is purely real, so the defining inequality of the tube is unchanged. In particular **the full closed sector** \(|\arg\zeta|\le\psi_{l'}\) lies in the closed tube. This property need not hold if all directions use the same radial translation length.

Suppose a scalar function \(f(\zeta)\) is holomorphic on the new open sector, with six continuous logarithmic derivatives on the two sides away from zero. Let \(F(w)=f(e^{w/2})\). Assume that on the closed strip \(|\Im w|\le\vartheta_m=2\psi_m\) the integrals in \(\Re w\) of the moduli of \(F\) and its derivatives through order six are at most \(M_f\), and these functions tend uniformly to zero at both ends. With Fourier convention \(\widehat F(\nu)=\int_\mathbb R F(y)e^{-i\nu y}dy\) one has
\[
             |\widehat F(\nu)|\le C M_f
                        e^{-\vartheta_m|\nu|}(1+|\nu|)^{-6}.
\]
Indeed shift the integral to the lower side for \(\nu>0\) and the upper side for \(\nu<0\), using the uniform end decay and then the continuous traces (the shift can equivalently be performed on each finite rectangle by continuity). Integrate by parts on the side six times for \(|\nu|\ge1\).

Use the following extension:
\[
 \begin{split}
       n_m(\nu)&=\lceil 2|\nu|\cot\vartheta_m\rceil,\\
       \mathcal E_m f(Z,v)&=
          \frac1{2\pi}\int_\mathbb R \widehat F(\nu)
                  e^{i\nu\operatorname{Log}Z}
                           (v/\gamma_m)^{n_m(\nu)}\,d\nu .         \tag{P33}
 \end{split}
\]
For \(\omega=|\arg Z|<\pi/2\) the bound \(|v|^2\le\cos\omega\) gives the exponent per unit \(|\nu|\)
\[
                 \omega+\cot\vartheta_m
                                  \log(\cos\omega/\gamma_m^2).
\]
Its derivative is \(1-\cot\vartheta_m\tan\omega\), so the maximum equals \(\vartheta_m\) at \(\omega=\vartheta_m\), using \(\cos\vartheta_m=\gamma_m^2\). The ceiling costs at most \(\max(1,1/\gamma_m)\). The integral is absolutely and locally normally convergent with size at most \(C_m M_f\) on the tube, and is continuous on its boundary wherever \(\Re Z>0\). It is holomorphic inside. On the new ray Fourier inversion gives \(f(\zeta)\), first for positive \(\zeta\), then on the sector by holomorphy and continuity. When \(f\) is real on the positive ray, (P33) is invariant under simultaneous conjugation of its inputs and output because the exponent \(n_m\) is even as a function of \(\nu\).

For every other fixed direction \(l'\), (P32) gives \(Z=\zeta^2+O_{m,l'}(|\zeta|+1)\) and \(v=\gamma_{l'}+O_{m,l'}(1/|\zeta|)\) uniformly throughout its closed sector at large \(|\zeta|\). The argument of \(Z\) differs from \(2\arg\zeta\) by \(O_{m,l'}(1/|\zeta|)\). The strict inequality
\[
          \vartheta_{l'}+\cot\vartheta_m
                        \log(\gamma_{l'}^2/\gamma_m^2)
                                     <\vartheta_m               \tag{P34}
\]
follows from the unique maximum just computed. Since \(\gamma_{l'}>0\), the integrand in (P33) retains an exponentially decreasing bound in \(|\nu|\) on slightly enlarged relative complex disks about the tangential coordinates of those ray points, including the sector sides. Explicitly take the disk radii \(\delta_{m,l'}|\zeta|\) small so \(Z\) avoids the logarithmic cut, \(v\) stays near \(\gamma_{l'}\), and the strict gap in (P34) loses at most half its size. This defines a continuation even where those disks leave the original tube. Cauchy's estimates give every fixed number of derivatives there, with constants depending on \(m,l'\), and with a factor \(|\zeta|^{-1}\) per ordinary derivative. No uniform positive gap between infinitely many directions has been used.

## 3. A harmonic correction with exact vanishing on all earlier directions

Define the nonzero real constant and the polynomial
\[
 \begin{split}
       C_m^*&=6!\,c_m^5(1+h_m^2)^3
                               \prod_{j<m}(\gamma_m-c_m h_j)^7,\\
       P_m(t,s)&=(s-h_m t)^6 \prod_{j<m}(s-h_j t)^7 .
 \end{split}
\]
An empty product is one. Put
\[
   G(t,s)=(C_m^*)^{-1}P_m(t,s)\,e^{-A_m\mathfrak h(Z)}
                                           \mathcal E_m f(Z,v),
  \qquad
   W(t,x,s)=-\partial_x\!\left[
                  x\,\operatorname{avg}_{\nu\in S^2}
                             G(t+i x\nu_1,s+i x\nu_2)\right].     \tag{P35}
\]
The average uses normalized area. The formula for \(W\) initially makes sense at small \(x\) and will be continued by a deformed contour throughout the shifted wedge. For real inputs it is real by the conjugation property, and even in \(x\). The expansion of the bracket at \(x=0\) is
\[
            \sum_{k\ge0}
               \frac{(-1)^k x^{2k+1}}{(2k+1)!}
                           (\partial_t^2+\partial_s^2)^k G .
\]
Indeed odd moments vanish, and the average of the \(2k\)-th power of a linear form on the sphere is the \(k\)-th power of the squared coefficient length divided by \(2k+1\), by rotation and the uniform one-coordinate distribution. Apply this polynomial identity to commuting derivatives. The expansion shows harmonicity and
\[
            \partial_x^{2k} W|_{x=0}
                     =(-1)^{k+1}(\partial_t^2+\partial_s^2)^kG,
                   \qquad \partial_x^{2k+1}W|_{x=0}=0 .
\]
In \(\partial_x D\) the top derivative at \(x=0\) is \(t^5\partial_x^6\), with all remaining terms of order at most five and polynomial coefficients. Consequently the trace \((\partial_x D W)|_{x=0}\) consists of
\(t^5(\partial_t^2+\partial_s^2)^3G\) plus derivatives of \(G\) of order at most five with polynomial coefficients. Along each earlier ray \(j<m\) every term is zero, because of the seventh power in \(P_m\), so even the full radial integrals in (P28) vanish there. Along ray \(m\) all six derivatives must fall on \((s-h_m t)^6\). The surviving multiplier is exactly \(C_m^*\rho^{5+7m}\). We obtain
\[
     F_j[W](\rho)=0\quad(j<m),\qquad
     F_m[W](\rho)=\rho^{5+7m}e^{-A_m\mathfrak H(\rho+T_m)}
                                                    f(\rho+T_m). \tag{P36}
\]
This holds on real positive radii and hence wherever the right side is continued. In particular no lower trace terms are being estimated by a high-frequency approximation.

### Continuation and estimates up to and beyond the shifted faces

For \(0\le x\le t+\sqrt2 L\) parameterize the first two spherical coordinates in (P35) as \(r(\cos\varphi,\sin\varphi)\), \(0\le r\le1\). The remaining scalar weight for \(r\) is \(r/\sqrt{1-r^2}\,dr\), integrable of mass one, and the angular measure is \(d\varphi/(2\pi)\). For each \(r\) move \(\varphi\) to \(\varphi+i\chi(\varphi)\) with \(\sinh\chi(\varphi)=\sin\varphi\), including \(1+i\chi'(\varphi)\) in the differential. This factor is bounded. With \(X=xr\) write
\[
   \tau'=\tau+i X\cos(\varphi+i\chi),\qquad
   \sigma'=\sigma+i X\sin(\varphi+i\chi).
\]
For real initial coordinates one computes
\[
 \begin{split}
   \Re\tau'&=\tau+X\sin^2\varphi,\\
   (\Re\tau')^2-(\Im\tau')^2-2(\Im\sigma')^2
        &=\tau^2-X^2+2X(\tau-X)\sin^2\varphi .                  \tag{P37}
 \end{split}
\]
Thus the deformed contour is strictly inside the tube since \(\tau-X\ge B-\sqrt2 L>10\). The same is true on complex disks about the real variables of sufficiently small **fixed** radii: the change in the second expression is at most \(C\epsilon(1+\tau)\) for radius \(\epsilon\), since it depends only on the real and imaginary parts of \(\tau'\) and the imaginary part of \(\sigma'\). The possibly large real part of \(\sigma'\) does not enter. The inequality at the initial real point has lower bound \((B-\sqrt2 L)\tau\).

For small \(x\) the contour deformation agrees with the initial formula by homotopy inside the tube, using periodicity. The deformed integral thereafter defines the analytic continuation, including the outside \(x\) derivative by holomorphic differentiation on smaller disks. For negative \(x\) use evenness, with agreement near \(x=0\). Harmonicity and reality continue by analytic identity. Throughout the deformed contours, uniformly also in \(m\),
\[
                  |(\tau')^2+(\sigma')^2|\asymp
                     (\tau+|\sigma|)^2\asymp (1+R)^2 .
\]
To check the first lower bound at real initial coordinates, normalize \(\tau+|\sigma|=1\), \(0\le X\le\tau\). On this compact parameter range a zero would give \(\sigma'=0\) by \(\Re Z'\ge|\sigma'|^2\), then \(\tau'=0\), contradicting \(\Re\tau'\ge\tau\) and the normalization. The constants persist on smaller fixed complex disks by continuity and the quadratic formula for \(Z'\). The last comparison uses the bounded translations, \(\tau\ge10\) and \(|x|\le\tau\).

For \(\Re Z'\ge0,\ |Z'|\) large,
\[
    \Re\mathfrak h(Z')\ge c\left(
           \frac{\Re Z'}{\log^\mu(e+|Z'|)}
             +\frac{|Z'|}{\log^{1+\mu}(e+|Z'|)}\right).
\]
Indeed if \(\omega=|\arg Z'|\), the absolute angle of \(\mathfrak h\) equals
\(\omega-\mu|\arg\operatorname{Log}(C_0+Z')|\) for large \(|Z'|\); the subtracted quantity is nonnegative and at most \(\omega\), and is at least \(c_\mu/\log(e+|Z'|)\) when \(\omega\ge\pi/4\). The remaining angles have positive cosine bounded away from zero. On \(|x|\le t/2,\ t\ge0\), (P37) yields the stronger \(\Re Z'\ge c(1+R)^2\), because its margin controls \(\tau^2\) and \(\Re Z'\) additionally contains \(|\sigma'|^2\), with \(|\sigma-\sigma'|\le C\tau\). These bounds and the uniform tube bound in (P33), followed by fixed-disk Cauchy estimates, yield for any multi-index \(\beta\)
\[
 \begin{split}
    |\partial^\beta W|&\le C_{m,\beta} M_f
                             e^{-c_1\Phi_{1+\mu}(R)}
                                       &&\text{on }\mathcal C_L,\\
    |\partial^\beta W|&\le C_{m,\beta}M_f e^{-c_1\Phi_\mu(R)}
                                  &&(|x|\le t/2,\ t\ge0),\\
    \mathcal L_l(W)&\le C_m M_f .
 \end{split}                                                       \tag{P38}
\]
The rate \(c_1>0\) can be fixed for all \(m\) by \(A_m\ge A_\infty\); the polynomial degree may increase with \(m\) but is finite at each step. The face estimate uses \(1+\mu<l\). The constants in (P38) may depend on the fixed weight and face parameters.

### Later-direction bounds

For \(l'>m\) and \(|\arg\zeta|\le\psi_{l'}\), \(\rho=\zeta-T_{l'}\), (P32) and (P34) give analytic extensions of the factors in (P35) about the large ray points. In (P32), \(\Re\mathfrak H(\zeta)\ge c_{l'}\Phi_\mu(|\zeta|)\) for large \(|\zeta|\), because \(\cos(2\psi_{l'})=\gamma_{l'}^2>0\). Moreover
\[
    |\mathfrak h(Z)-\mathfrak H(\zeta)|\le C_{m,l'}(1+|\zeta|)
\]
including on fixed small disks in the two tangential variables about these points. In fact \(Z=\zeta^2+O_{m,l'}(|\zeta|+1)\), and the derivative of \(\mathfrak h\) is bounded on the indicated segments at large radius. The trace formula used in (P36) involves only finitely many tangential derivatives. Applying fixed-disk Cauchy bounds to \(G\), and absorbing polynomial and linear-exponential losses into any stated fixed gap, gives
\[
  |(\zeta\partial_\zeta)^j F_{l'}[W](\zeta-T_{l'})|
       \le C_{m,l',j,\epsilon}M_f
                 e^{-(A_m-\epsilon)\Re\mathfrak H(\zeta)}
                     \qquad(0<\epsilon<A_m) .                    \tag{P39}
\]
This holds for any fixed \(j\), in particular \(0\le j\le6\), on the full later closed sector at large radius. The constants need not be uniform in \(m,l'\). The strict inequality (P34) is used before differentiating the extension, so iteration need not increase the number of input derivatives on the original sector.

## 4. Exterior data and exact half-plane interpolation

Use \(\zeta=\rho+T_m,\ w=\zeta^{\alpha_m}\); the shifted critical sector of \(\zeta\) maps to \(\Re w>0\). Let \(\mathcal N(b)\) be the norm
\[
       \max_{0\le j\le6}
          \sup_{\Re w\ge0,\ w\ne0}
                (1+|w|)^{-j}|(w\partial_w)^j b(w)| .             \tag{P40}
\]
The space consists of holomorphic functions with the indicated continuous derivatives on the two sides off zero. On an exterior part \(|w|\ge L_1\) use the same norm \(\mathcal N_{\rm ext}\) for holomorphic data on its interior with continuous derivatives on the indicated closure. These are complete by uniform convergence of derivatives on compact subsets of the stated regions, the holomorphic limit theorem and preservation of the weighted bounds. In this notation choose
\[
 \begin{split}
     f(\zeta)&=\zeta^6(1+\zeta)^{-50} b(\zeta^{\alpha_m}),\\
     H_m(\zeta)&=(\zeta-T_m)^{5+7m}\zeta^6(1+\zeta)^{-50}
                                            e^{-A_m\mathfrak H(\zeta)} .
 \end{split}                                                       \tag{P41}
\]
Then \(f\) satisfies §2 with \(M_f\le C_m\mathcal N(b)\). Indeed each of the six derivatives in \(\log\zeta\) costs at most a factor \(C_m(1+|\zeta|^{\alpha_m})\) in the bound from (P40), and \(6-50+6\alpha_m<0\). The power six gives integrable decay in \(\log|\zeta|\) at zero. By (P36) the new-direction static reading is
\[
                       F_m[W](\rho)=H_m(\zeta)b(w).              \tag{P42}
\]

Fix a sufficiently large \(L_0\), chosen before a particular input, and let \(L_1=L_0^{\alpha_m}\). Among both positive nodes (P30) of every pair of this direction retain a common tail for which the numbers
\[
            w_d=(\rho_j^v+T_m)^{\alpha_m},\quad d=(j,v),
         \qquad w_d>10L_1,\quad L_1\sum_d w_d^{-1}<1/100         \tag{P43}
\]
have the indicated bounds. This is possible after finitely many deletions since for fixed \(\kappa>0\) the sum over either endpoint is finite by the given hypothesis. If this leaves an empty list there is no constraint in that direction.

There is a real-structure-preserving linear interpolation operator \(\mathcal P\) from the exterior space to the full half-plane space with
\[
           (\mathcal P a)(w_d)=a(w_d),\qquad
                  \mathcal N(\mathcal P a)\le C\mathcal N_{\rm ext}(a)
                                                                    \tag{P44}
\]
uniformly over \(L_1\ge1\) and lists with (P43). To prove it, use
\[
              B_*(w)=\prod_d\frac{w_d-w}{w_d+w}.
\]
The product converges normally on compact sets away from its poles since \(\sum_d 1/w_d<\infty\). It has modulus at most one on the closed right half-plane. Its derivatives of each fixed order through six are uniformly bounded there. In fact the \(j\)-th derivative of one factor for \(j\ge1\) has magnitude at most \(2j!/w_d^j\); use the product rule and the bounded reciprocal sum. On \(|w|\le4L_1\) each denominator is nonzero and the product and its reciprocal are bounded by absolute constants using the sum in (P43), for instance by bounding the logarithms of its factors. Cauchy's estimates therefore bound the derivatives of \(1/B_*\) scaled by \(L_1^j\) on \(|w|\le3L_1\).

Take a real smooth radial cutoff \(\chi\) equal to zero up to \(L_1\), equal to one from \(2L_1\) onwards, obtained from a fixed scaled cutoff. Put
\[
   g=(\bar\partial\chi)a/B_*,\qquad
   \mathcal Cg(w)=\frac1\pi\int_{\mathbb C}
                                  \frac{g(z)}{w-z}\,dA(z),
           \qquad \mathcal P a=\chi a-B_*\,\mathcal Cg .          \tag{P45}
\]
Extend \(g\) by zero off the supporting right half-annulus. In the missing interior disk \(\chi a\) means zero. Since \(\bar\partial(1/(\pi w))=\delta_0\) distributionally, the expression is holomorphic in the open right half-plane. The kernel identity follows by integrating by parts outside a small disk and taking its boundary mean as the radius tends to zero. Local integrability of the Cauchy kernel gives continuity of \(\mathcal Cg\), and (P43) gives the claimed equality at every node.

Here are derivative estimates at the boundary, including across the ends of the supporting half-annulus. Write \(\mathcal D=w\partial_w+\bar w\partial_{\bar w}\), the real dilation generator. By changing variables under dilation,
\(\mathcal D^j\mathcal Cg=\mathcal C((1+\mathcal D)^j g)\) for \(0\le j\le6\). There is no transverse boundary derivative of the zero extension since dilations preserve the half-plane. The identity follows by differentiating the rescaled integrand, which on bounded changes of scale has common compact support and bounded radial derivatives, against the locally integrable kernel. The new densities have supremum at most \(C L_1^{j-1}\mathcal N_{\rm ext}(a)\), by the scaled cutoff, (P40) and the reciprocal estimates. The absolute kernel integrates on the supporting annulus to at most \(C L_1\) uniformly in \(w\), by scaling and the integrable point singularity. Thus the dilation derivatives of \(\mathcal Cg\) cost \(C L_1^j\mathcal N_{\rm ext}(a)\), with continuous boundary values. On \(|w|\ge L_1/2\) this suffices after the weights in (P40), including products with \(B_*\) whose \(k\)-th dilation derivative costs \(C(1+|w|)^k\). On \(|w|<L_1/2\) differentiate the separated kernel instead: each fixed dilation derivative is at most \(C/L_1\) on the support, so all these costs are at most \(C\mathcal N_{\rm ext}(a)\). The term \(\chi a\) satisfies the same weighted estimates immediately. On holomorphic functions \(\mathcal D=w\partial_w\), including its iterates. This proves (P44). The construction commutes with conjugation \(a(w)\mapsto\overline{a(\bar w)}\) by the symmetry of the cutoff, product and area integral. One could also enforce this by averaging the two conjugate operators.

## 5. The radial correction in the shifted sector

It would in general be invalid to evaluate \(b((\rho/v+T_m)^{\alpha_m})\) with \(v\) real as \(\zeta=\rho+T_m\) approaches a complex sector boundary. The variable \(\rho/v+T_m\) can leave the sector. We first change variables on the **real positive ray**. Put
\[
 u=\frac{\zeta}{\rho/v+T_m},\qquad
 v=v(\zeta,u)=\frac{u(\zeta-T_m)}{\zeta-uT_m},\qquad
       \frac{\partial v}{\partial u}
                =\frac{\zeta(\zeta-T_m)}{(\zeta-uT_m)^2}.         \tag{P46}
\]
Here \(u\) is only an integration variable. The interval \([0,1]\) is preserved in increasing order and the displaced argument is now \(\zeta/u\). For \(|\zeta|\ge L_0>4T_m\) in the closed sector, define
\[
 \begin{split}
     K_m(\zeta,u)&=L_{\zeta-T_m}(v(\zeta,u))\,v(\zeta,u)^{-3}
                                      \frac{\partial v}{\partial u},\\
    (\mathcal K_m b)(w)
         &=\int_0^1 K_m(\zeta,u)
                    \frac{H_m(\zeta/u)}{H_m(\zeta)}
                            b(w/u^{\alpha_m})\,du.               \tag{P47}
 \end{split}
\]
This gives the analytic continuation of the normalized integral in (P28) for input (P42). No continuation of the original integrand through a forbidden ray has been assumed. The ratio \(v/u\) stays in a fixed disk about one avoiding zero and the cut if \(L_0\) is sufficiently large. Use this branch for the fractional powers of \(v\). From (P46) and the absolute series of \(L\),
\[
     |(\zeta\partial_\zeta)^j K_m(\zeta,u)|
                      \le C_{m,j}\kappa^2|\zeta|^{-2}u^{-3/2}
                                   \qquad(0<u\le1,\ 0\le j\le6). \tag{P48}
\]
For detail, \(v/u,\ \partial_u v\), their fixed logarithmic \(\zeta\)-derivatives and the indicated inverse powers of \(v/u\) are bounded by the displayed rational formulas. The factor \(1-v=(1-u)\zeta/(\zeta-uT_m)\) has a uniform bound with each fixed derivative. In each differentiated \(L\)-term, powers of the summation index cost at most a fixed polynomial times a constant to that index, still summable against the two factorials and \(|\zeta-T_m|^{-2j}\) in the term of order \(j\). Factoring out \(\kappa^2|\zeta|^{-2}\) is valid uniformly up to \(\kappa_*\).

We give the growth estimates justifying division by \(H_m\) and differentiation. On this fixed closed sector, for large \(|\zeta|\),
\[
 \begin{split}
   \Re\mathfrak H(\zeta)&\ge c_m'\Phi_\mu(|\zeta|),\qquad
   \Re(\zeta\partial_\zeta)\mathfrak H(\zeta)
                                      \ge c_m'\Phi_\mu(|\zeta|),\\
   |(\zeta\partial_\zeta)^j\mathfrak H(\zeta)|
                                      &\le C_{m,j}\Phi_\mu(|\zeta|)
                                                      \quad(j\ge0).
 \end{split}
\]
The first two follow directly from \(\cos(2\psi_m)=\gamma_m^2>0\) and the derivative formula
\[
     (\zeta\partial_\zeta)\mathfrak H(\zeta)
       =2\mathfrak H(\zeta)
          \left(1-\frac{\mu\zeta^2}
              {(C_0+\zeta^2)\operatorname{Log}(C_0+\zeta^2)}\right).
\]
The remaining estimates follow by Cauchy on relative disks inside a slightly larger sector. Therefore, with
\[
        \Delta(\zeta,u)=\mathfrak H(\zeta/u)-\mathfrak H(\zeta),
           \qquad I(\zeta,u)=
                   \int_1^{1/u}\Phi_\mu(v'|\zeta|)\,\frac{dv'}{v'},
\]
we have \(\Re\Delta\ge c_m'I\) and every fixed logarithmic \(\zeta\)-derivative of \(\Delta\) is bounded by \(C_{m,j} I\), by radial integration. For large \(|\zeta|\),
\(I\ge \Phi_\mu(|\zeta|)(1/u-1)\), since \(\Phi_\mu(r)/r\) is eventually increasing. Polynomial factors in \(I\) from differentiating the exponential can thus be absorbed into half its decay rate. The elementary factors in \(H_m(\zeta/u)/H_m(\zeta)\) and their logarithmic derivatives cost only a fixed power of \(1/u\) depending on \(m\), since all denominators are separated from zero there. In particular, through six such derivatives the bound is
\[
        C_m u^{-C_m}
           \exp[-c_m''\Phi_\mu(|\zeta|)(1/u-1)] .                 \tag{P49}
\]
At \(u=1\) this is just a bounded estimate and the integral near one causes no singularity.

On \(b(w/u^{\alpha_m})\) the \(j\)-th logarithmic derivative costs at most
\(C_j(1+|w|)^j u^{-j\alpha_m}\mathcal N(b)\), since
\(\zeta\partial_\zeta=\alpha_m w\partial_w\).
Combined with (P48)–(P49), these inequalities provide local and boundary domination of the integrand through the required derivatives and prove
\[
              \mathcal N_{\rm ext}(\mathcal K_m b)
                    \le C_m\kappa^2 L_0^{-2}\mathcal N(b).         \tag{P50}
\]
The constants need not be uniform in \(m\), but do not depend on the selected nodes or on \(L_0\) once \(L_0\) exceeds the fixed thresholds. Every fixed inverse power of \(u\) is integrable after multiplication by \(\exp(-c_m''(1/u-1))\). This also proves holomorphy by local dominated convergence.

### The same radial correction on previously given data

Suppose \(F\) on the new ray has the holomorphic exterior bounds
\[
       |(\zeta\partial_\zeta)^j F(\zeta-T_m)|
                      \le C(1+|\zeta|)^C
                                    e^{-A'\Re\mathfrak H(\zeta)}
               \quad (0\le j\le6),\qquad A'>A_m.                \tag{P51}
\]
Use the same substitution (P46) in (P28). The normalized data for this input are
\[
        a(w)=\frac{F(\zeta-T_m)+\int_0^1 K_m(\zeta,u)
                                   F(\zeta/u-T_m)\,du}
                              {H_m(\zeta)} .                      \tag{P52}
\]
This expression is holomorphic on the exterior half-plane part, with
\[
                 \mathcal N_{\rm ext}(a)\longrightarrow0
                         \quad\text{as }L_0\to\infty             \tag{P53}
\]
uniformly for a common family bound in (P51). Indeed the inverse \(H_m(\zeta)^{-1}\) costs a fixed polynomial times \(e^{A_m\Re\mathfrak H(\zeta)}\) through its six logarithmic derivatives. The product in the integral has exponential bound
\[
      e^{-(A'-A_m)\Re\mathfrak H(\zeta)}
                  e^{-A'\Re\Delta(\zeta,u)}.
\]
The first factor absorbs all powers of \(|\zeta|\), uniformly tending to zero even on the sides of this fixed sector. The second absorbs all fixed powers of \(1/u\) as in (P49). The direct term is easier. These estimates prove (P53), without any uniform gap in \(m\) or loss of the shifted angular sector.


## 6. Exact solution and uniform choice of the retained tails

First fix one direction and an exterior input satisfying (P51). By (P44) and (P50) increase \(L_0\) so that \(\|\mathcal K_m\mathcal P\|\le 1/2\) in the exterior norm, uniformly for (P43) and \(0<\kappa\le\kappa_*\). For the normalized input (P52) solve
\[
      d_*=-\big(I+\mathcal K_m\mathcal P\big)^{-1}a,\qquad
      b=\mathcal P d_*,\qquad
               \mathcal N(b)\le 2C\mathcal N_{\rm ext}(a).        \tag{P54}
\]
The inverse is given by the norm convergent Neumann series. Real inputs retain the conjugation symmetry by (P45) and the real branches on the positive axis in (P46)–(P47). At every retained \(w_d\) we have
\[
     b(w_d)+(\mathcal K_m b)(w_d)
        =d_*(w_d)+(\mathcal K_m\mathcal P d_*)(w_d)
        =-a(w_d).
\]
Together with (P42), (P47) and (P52), this says exactly
\(\mathcal R(F+F_m[W_m])(\rho_j^v)=0\), where \(W_m\) is (P35) with the choice (P41), (P54). All terms were normalized by the same nonzero \(H_m(\rho_j^v+T_m)\). Thus both actual readings in (P28) for each retained pair are cancelled, with the Volterra term included.

We specify the order of choices. Fix a desired highest derivative order \(p\ge0\). For each \(m\), independently of the input and lists, choose a number \(\eta_m\in(0,1]\) so small that \(\mathcal N(b)\le\eta_m\) implies, by (P38) and (P41), a bound \(\varepsilon_*2^{-m-1}\) for the face integral and for each weighted derivative norm there through order \(p+m\), using the displayed rate \(c_1\) in both regions. These choices involve only the extension constants. For each fixed order above \(p\), the finitely many earlier directions still have uniform bounds at that order by (P38).

Now take the input on ray \(m\) to be
\[
              F=F_m[W_*]+\sum_{0\le i<m} F_m[W_i].
\]
For setting its thresholds one may allow every previous \(W_i\) of the form (P35), (P41) with \(\mathcal N(b_i)\le\eta_i\), including zero. The resulting family satisfies (P51) with an exponent \(A'_m>A_m\). For \(m=0\) use (P29) alone. For \(m\ge1\) choose \(A'_m\) strictly between \(A_m\) and \(A_{m-1}\), then take the losses in (P39) small enough for each of the finitely many \(i<m\). The constants, polynomial powers and exterior radius can be chosen uniformly over this whole family, by (P29), (P39) and the control of \(M_f\) in (P41). This procedure needs no uniform angular separation as \(m\) grows.

Consequently (P53) allows \(L_{0,m}\) to be fixed so large that both the contraction condition and \(2C\mathcal N_{\rm ext}(a)\le\eta_m\) hold. This choice precedes the node selection and is independent of \(\kappa\) in the specified range. For the given \(\kappa>0\) and lists, delete a finite prefix in each direction to obtain (P43) for these \(L_{0,m}\). Any additional prescribed finite lower radius in each direction may be enforced at the same time. No threshold depends on an individual input or on which finite collection will be tested.

Finally, for a finite collection run (P54) through its last direction, using the whole retained list at each selected direction and using zero for any skipped direction. The induction above ensures the required small bounds at every step. By (P36), subsequent corrections have zero static trace on every previous positive ray. Their Volterra contributions there vanish as well since \(\rho/v>0\) for \(0<v\le1,\ \rho>0\). The finite sum \(W_{\rm cor}=\sum_m W_m\) therefore satisfies (P31) and the stated derivative bounds by summation of (P38). In the empty case take the zero sum.

For \(W_*=W_X\) the corrected Green test has precisely the original distributional Laplacian of (P20), because every correction is smooth and harmonic on a neighborhood of the closed wedge. The constants are uniform for \(|X|\le5\). This is a cancellation theorem for the linear tests (P28), with the finite systems controlled independently of their size.


# A uniform bound for every finite combination on the retained tails

Use the polynomial and node kernels in (D7)–(D9) with $l=\lambda>1$, and the uniform tests of (P20)–(P26) with their prescribed tail corrections. The measured region and projection are (H1)–(H2) with $\gamma=1$. All constants may depend on $l$ and auxiliary fixed weights. They do not depend on the finite combination, its number of directions or nodes, the target $|X|\le5$, or sufficiently small $\kappa>0$. We will choose starts depending on $\kappa$ and on the lists, **before** taking any combination or applying the physical return map. The frequency smallness bound must be independent of the starts.

Write $U=DQ$ for the auxiliary symmetric harmonic function and $U^\kappa=DQ^\kappa$ (neither denotes the physical total here). Put
$$
       d=\|w_l JQ^\kappa\|_2,\qquad
       S=\sup_{|\xi|\le5}|U(\xi)|.
$$
We prove directly
$$
                            S\le C d .                            \tag{D20}
$$

## 1. From measured data to the two shifted faces

The homogeneous terms at zero satisfy
$$
                   |U_n(\xi)|\le C S (R/3)^n.                     \tag{D21}
$$
Indeed $U$ is harmonic on the ball up to radius five since all poles have radius at least $100$. Orthogonality on its boundary gives a bound by $\sqrt{2n+1} S(R/5)^n$ by the spherical harmonic addition formula.

In a neighborhood of the face $a=-L$, $L=20$, choose a point $\xi$ with $|a+L|\le1$, $R=|\xi|$. On the radial segment $X=y\xi/R$, $2\le y\le R$, the measured norm gives
$$
           |U^\kappa(X)|\le C d e^{C\Phi_l(R)}.                    \tag{D22}
$$
To see this, $X_a\le-19y/R$. A ball of radius $1/(4R)$ about it stays in the measured set, with transverse radius and $-\cos\phi$ both bounded below by $c/R$. Its inverse weight is at most $\exp(C\Phi_l(R)+C\sqrt R)$ by (H1). On the open measured region $U^\kappa=D(JQ^\kappa)$ in distributions, since $D$ differentiates only in azimuth and kills exactly the five discarded modes there. To convert this distribution bound to a value, take the Kelvin transform $|Y|^{-1}Q^\kappa(Y/|Y|^2)$, which solves the constant coefficient Helmholtz equation away from the poles and zero by (D7), (H3) and radial recursion. Rotation derivatives commute with the transform. In the transformed neighborhood, test its $D$ derivative with a smooth radial averaging kernel of mass one supported in a ball of radius $c'/R^3$ about the transformed center. This average is the value times the average of $\sin(\kappa r)/(\kappa r)$ by the spherical mean equation, hence its factor is bounded away from zero for $0<\kappa\le1$ and small $c'$. Move $D$ onto the test kernel and undo inversion. Only fixed powers of $R$ are lost by derivatives, Jacobians and multipliers: the two radii of the centers are in $[2,R]$ and $[1/R,1/2]$. The discarded angular modes pair to zero. Cauchy–Schwarz with the measured norm gives (D22), absorbing the polynomial and $e^{C\sqrt R}$ costs. This argument needs no bound on the individual coefficients in the finite combination.

Set $S_1=\sup_{2\le y\le R}|U(y\xi/R)|$. Apply (D9) at the point $X$ with radial variable $y$. For $n<j$ the finite sum multiplied by $y^{-2j}$ is at most $C S$ by (D21). In the integral, when $vy\le2$, the Taylor remainder is bounded by $C S(vy)^j$ by summing (D21). When $vy\ge2$, the bound is $S_1+C S(vy)^j$, using the full value and the subtracted polynomial. Multiplication by $y^{-2j}$ gives at most $C(S+S_1)v^j$ on both parts. The remaining $v^{-1/2}$ is integrable. Thus (D22) and absolute summation give
$$
       S_1\le C d e^{C\Phi_l(R)} + C\kappa^2(S+S_1).
$$
Choose a fixed upper bound for $\kappa$ sufficiently small to absorb the last $S_1$ term. We have the estimate for $U$ in this strip, and by harmonic interior estimates also for its gradient on the middle face. Exchange gives the other face. In particular
$$
  |U|+|\nabla U|\le C(d+\kappa^2 S)\exp(C_1\Phi_l(R))
                     \qquad(a=-L\text{ or }u=-L).                \tag{D23}
$$
The constants are fixed prior to choosing the tail thresholds.

## 2. The singular Green formula

Use the corrected test $W$ for the target $X$ in the ball, keeping as many directions as needed for the finite combination. It has the poles (P20), is even, and obeys
$$
  q_i(W)=\rho_i^3\left[(\partial_x D W)(\rho_i e_i)
       +\int_0^1 L_{\rho_i}(v)v^{-3}
                         (\partial_x D W)((\rho_i/v)e_i)\,dv\right]=0
$$
for every included point. Its weighted face integral of $|W|+|\nabla W|$ with exponent $C_1\Phi_l$ is bounded uniformly. We need rapid decay of individual tests at infinity only for each finite sum.

Apply Green's formula for $U=DQ$ and $W$ in $\mathcal W$. The polynomial contributes no source. For each static kernel, $\Delta K^0_{\rho,e}=4\pi\rho^3\partial_x\delta_{\rho e}$, and $D$ commutes with the Laplacian and is formally skew for Lebesgue integration. Thus the source paired with $W$ for $D K^0$ is $4\pi\rho^3(\partial_x D W)(\rho e)$. These formulas may be applied by distributional differentiation near the point and ordinary integration by parts elsewhere. The pole sets are disjoint, so near each pole the other function is smooth. There is no additional term at the wedge edge, where all functions are smooth, or at infinity by rapid decay against each fixed polynomial or static kernel. The same calculation applies separately to all dilated kernels in (D7) before averaging. On the faces the distance to $\rho_i e_i/v$ is at least $c(R+\rho_i/v)$ since both normal components of $e_i$ are bounded below and the face coordinate is negative. Values and fixed derivatives of $D K^0_{\rho_i/v,e_i}$ there grow at most polynomially in $R$ uniformly in $v$. Thus the boundary integrals converge absolutely against $L_{\rho_i}(v)=O(v^{3/2})$. The source integrals converge by decay on the rays, and the evaluations on the target ball are uniformly bounded before multiplication by the fixed coefficients. This justifies integration in $v$ without Green's formula across a line singularity.

All node terms therefore cancel. The contribution from (P20) is $-4\pi U(X)$ by symmetry. Taking absolute values in the face integrals gives
$$
                   4\pi |U(X)|\le C'(d+\kappa^2 S).
$$
By the uniform choice of starts and weighted face bound, $C'$ does not depend on $\kappa$ or on the finite combination. Reducing the fixed upper bound on $\kappa$ and taking the supremum proves (D20). In particular no estimate growing with the number of earlier rows has been iterated here.

# One bounded linear return for the sharp jet and the entire prescribed tails

## 1. The functional including all endpoints

Retain (H20) with the Hilbert space of sharp-high, $l=\lambda>1$, $Z=X/r$, $\kappa=\delta r$. Thus (H20) at $X=rZ$ is (D1), the potential integral with kernel $\cos(\kappa|Z-\xi/R^2|)/(R|Z-\xi/R^2|)$ and density $x_0 w_l^2$ for a Hilbert coordinate $x_0$. This chapter uses $x_0$ rather than the spatial variable $x$ for that coordinate. Its $Z_x$ derivative at $e_i/\rho_i$ is the pairing with $J K_i^\kappa$ from (D7).

Let $E$ be the analytic input of sharp-high §2 at frequency $\delta$. Suppose as there that its antisymmetric part under $M$ has no transverse modes of orders $0,\pm1,\pm2$. Denote that part by $E^-$, with normalization $(E-E\circ M)/2$. We replace the test space for (H23) by the linear span of **all** $JQ^\kappa$ of (D7) for the retained lists, each vector a finite sum. Define on the combinations
$$
  \mathscr L_E^*(Q)
       =-\sum_{n\ge3}\frac{r^n Q_n(\partial)E^-(0)}{(2n-1)!!}.      \tag{D24}
$$
For clarity, (D1) in this chapter refers only to the displayed potential after rescaling. There is no norm assumption on $E$ besides its fixed analytic radius and bound.

This is the desired functional. For the polynomial part it is (H23). For the single kernel $K_i^\kappa$ the value is
$$
              -\left.\partial_{Z_x} E(rZ)\right|_{Z=e_i/\rho_i}.
                                                                    \tag{D25}
$$
To verify it, decompose the analytic solution $E^-(rZ)$ into its regular spherical expansion $\sum_n A_n(Z)T_n(\kappa|Z|)$, with homogeneous harmonics $A_n$. The coefficients are the harmonic parts of its degree $n$ Taylor terms. This follows by angular projection and the regular radial ODE, or successive subtraction of harmonic leading terms continued by $T_n$ in (D8). For any homogeneous harmonic $P_n$, the contraction $P_n(\partial)$ at zero kills terms divisible by $|Z|^2$ in degree $n$ by trace-freeness. Thus $P_n(\partial)A_n=P_n(\partial_Z)E^-(rZ)|_{Z=0}$. The expansion converges with derivatives on fixed balls $|Z|\le1$ for sufficiently small $r$: for instance on a sphere of radius two the projection bounds are uniform, $T_n(2\kappa)$ is bounded away from zero by its series for small $\kappa$, and the ratio of radii suppresses all polynomial derivative factors.

The homogeneous term in $\xi$ of degree $n$ in the expansion of $|\widehat{\xi}-R Z|^{-1}$ is
$$
           C_n(\xi,Z)=R^n|Z|^n\mathrm P_n(\widehat\xi\cdot\widehat Z)
$$
with $\mathrm P_n$ the Legendre polynomial (by the generating series). Its contraction against $A_n$ is $(2n-1)!! A_n(Z)$: the highest term in $\mathrm P_n$ has coefficient $(2n-1)!!/n!$ and all other terms have traces. The derivative $\partial_{Z_x} C_n$ at the node is precisely the homogeneous term of $K_i^0$, since the undifferentiated Newton kernel after division by $R$ is the displayed generating function. As proved in (D8), the harmonic representative $Q_i$ multiplies this term by $T_n(\kappa/\rho_i)$. The derivative is tangent and gives no derivative on $T_n$. This proves (D25), since the symmetric analytic part has zero mirror derivative.

## 2. Uniform cost and the retained physical constraints

Let $\widehat Q_n$ denote the full-circle part with modes $|m|\ge3$. Only this part contributes to (D24), by angular orthogonality of the coefficient contraction. Inverting $D$ on the full circle costs an absolute constant in supremum norm by the summable Fourier coefficients $[im(1-m^2)(4-m^2)]^{-1}$ for $|m|\ge3$. Thus (D20)–(D21) bound $\widehat Q_n$ on the unit ball by $C d\,3^{-n}$. It is a harmonic polynomial, so its monomial coefficients are bounded by $C^{n+1}d$ using the ball Poisson formula on a fixed complex polydisk and Cauchy. For a fixed analytic bound $C_E$ on $E^-$ its derivatives have size $\le C^{n+1}n!C_E$, and $n!\le (2n-1)!!$. Writing $D_3$ for a bound on the cubic coefficients of $E^-$, we have for sufficiently small $r$
$$
      |\mathscr L_E^*(Q)|\le C d(r^3 D_3+r^4 C_E).                 \tag{D26}
$$
The constants depend on the analytic neighborhood and the fixed exponents. In particular they are independent of all the finite row counts, of the choice of sufficiently small $\kappa$, and of the prior schedules after the indicated starts. The series converges absolutely, and $d=0$ forces its value to be zero, so it gives a functional on the measured projected vectors.

Use the real Riesz representative on the closed span of these vectors. This **single** linear return $x_0'$ has the same bound (H24) with a new constant, and the norm continuity under uniform analytic bounds and coefficientwise convergence used in (H26)–(H27), by the geometric tail of (D24). Equations (H22), (D24) and (D25) give
$$
 \begin{split}
      &E+V_{x_0'}\text{ has a mirror-symmetric jet at zero},\\
      &\partial_x(E+V_{x_0'})(r e_i/\rho_i)=0
                                    \qquad\text{for all retained nodes}.
 \end{split}                                                       \tag{D27}
$$
The derivative in the second line is in the scaled physical coordinates $X$; multiplication by $r$ gives the $Z$ derivative. These are simultaneous identities, including all earlier rows, with no smallness deduced from a common Blaschke factor in the response and the gain. The norm bound is for auxiliary controls and the real graph and physical response will be returned by the nonlinear construction. It is not a uniform bound for arbitrary endpoint values in a normal-velocity norm.

## 3. Fixed choice of the physical sequence

We specify the quantifiers in the use of (D27). First fix $b,D$ as in sharp-close. Prescribe the finite prefix length, $\lambda>1$ and arbitrary sets $\mathcal J_m$ on their respective progressions with
$$
               \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty,
                   \qquad \alpha_m=\pi/(2\psi_m),                 \tag{D28}
$$
separately for every $m$. Take the controls and geometry of the exposed-side modification in cost9-start, cost9-ring, cost9-close, replacing the high-order return according to its §7. For this purpose the constants of (D26) on the fixed small analytic neighborhood are chosen in advance. The choice of the $\kappa$ bound and those constants can precede the small central cubic parameter $c$, by (P26), the uniform weighted correction bounds and (P31) in the shifted-tail calculation, and (D20)–(D26). In this sentence only the weighted test bounds of that calculation are used. The old angular projection, input space, potential, its compactness and all low-mode identities are **unchanged**. Apply (D26) to the analytic input verified in cost9-close, using its cubic and higher coefficient bounds. This is (C7) with at most different fixed constants. Thus its order of choice of $c$, the finite family, $M$, $r$, then $\delta$ is allowed. Require also $\kappa=\delta r$ sufficiently small as above.

At these fixed scales take the retained nodes
$$
    \rho_{j,v}=\delta r(D+(2j+v)^{1/3}),\qquad
                  e_i=e_m,\qquad j\in\mathcal J_m,\quad v=0,1.
$$
Remove the indices up to a finite threshold separately for each $m$ in the shifted-tail construction, taking the threshold past the finite prefix and large enough for every remaining node to be in the unchanged central formula for $E+V_{x_0}$ with $\rho_{j,v}\ge100$. The condition (D28) is unchanged under the translation by the fixed $T_m$ in that proof since $T_m+\rho_{j,v}\asymp_{m,\kappa} j^{1/3}$ for large $j$. Thus both nodes are retained in every selected pair. The positive margins in the cone keep them in the actual exterior. The lists and starts are fixed on the whole return ball, not selected by individual evaluations of the map.

Now all hypotheses of cost9-close §7 hold by (D26)–(D27). The other finite coordinates and the two real exterior equations are retained verbatim. At the fixed point $x_0'=x_0$ and the scaled trial field is the actual real part of the physical field on the central half-box lying above the new graph. Rescaling (D27) therefore gives $\Re\partial_x U(X_j^v)=0$ on both retained endpoints of every direction, including the infinitely many simultaneous rows. The complex prefix is returned by the finite coordinates, and the full real jet, the exact isolated physical room level and the independent strict readings by the same fixed point as in cost9-close. This gives one body with fixed physical sizes, smooth complete boundary and positive volume margin. No passage between different materials for different numbers of directions or endpoint rows occurs. If a compact class is desired for the achieved schedule, the body and its constant sequence already suffice; alternatively use the smooth compactness of the returned graphs in that fixed construction. The bound makes no claim of uniformity in the prefix length or as $\lambda\downarrow1$.


## Necessity of the separate sums

Conversely for a smooth wall with the indicated tangent and a visible radial segment to that arc, nonvanishing at its point on the $m$th ray precludes even the weak pair condition on a list violating the summability in (D28). For precision we give the sharp angular argument, distinct from the uniform narrower sector of sector.md. For the projection of the true derivative use the holomorphic half-sum of the continued derivative and the conjugate of its value at the conjugate argument and a parameter
$$
 z=(D_1+w^{1/\alpha_m})^{-1},\quad \Re w>0
$$
with $D_1$ sufficiently large for this one wall. If $z=x+i y$, then
$$
       |y|<\tan\psi_m(x-D_1|z|^2),\qquad x\asymp |z|.
$$
For a real wall point $Y$ write $Y-P=l e_m+V$ with $V\perp e_m$ and $e_m=(a_m,a_m,\gamma_m)$, $a_m=\cos\lambda_m/\sqrt2$, $\gamma_m=\sin\lambda_m$ in the orthonormal frame. When $|Y-P|\le C |z|$ the graph and $e_m\cdot e_a=a_m$ give
$$
         |V|\ge \tan\psi_m\, l-C'|z|^2.
$$
Indeed the tangential-to-$e_m$ component of $e_a$ has length $\cos\psi_m$. The two linear factors of $(z-l)^2+|V|^2$ are bounded below by $c|z|^2$: use $|x-l|\ge |z|^2$ or the displayed margin with $D_1$ large. At $l=x$ the squared distance avoids the negative real cut. Farther sources satisfy the elementary distance bound by the triangle inequality for the two factors when $C$ is large. Hence the genuine layer potential and its derivative have a holomorphic branch of at most fixed power growth in $1/|z|$, by using the same factor estimate. Division by a sufficiently high power of $1+w$ gives a bounded holomorphic function. On the real tail each successful disjoint pair gives a distinct zero with
$$
        w=(1/z-D_1)^{\alpha_m}\asymp j^{\alpha_m/3}.
$$
Blaschke requires the directional sum of (D28) to be finite, since identity on the small radial interval would continue to the nonzero arc reading. This is necessity under the nonzero arc test only.

**Uniform cost of all the orders.** 
The preceding construction supplies the auxiliary physical family and all lemmas used in the following chapters. The first alternative uses its separately summable tails. We first supply the joint-list linear construction at fixed weight for the second alternative, then the finite-cap estimate through (R8), then the full budget theorem and its extension to that joint list. The references to sharp-end and direct-return concern the sharp physical threshold and the above construction with arbitrary lists. The common schedule shift $D$ is distinct from the angular operator in the auxiliary variables.

**direct-joint**

# Positive limiting angular weight without moving the starts after choosing the nodes

We replace the shifted-tail correction by a simultaneous one. This matters because the freedom to discard infinitely many initial finite segments, one on each direction, can remove the entire nonzero limit of the critical weights. The proof retains the weight of the material at exponent $\lambda>1$ in (H30). It uses the differentiated tests of (D20), not the undifferentiated face data of a planar-wall calibration.

## 1. The exact schedule and its weight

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
In fact $j_{(n,m)}\sim n^{3/2}/(2(\kappa\gamma_m)^3)$ uniformly as $n\to\infty$. For every $m$, $\alpha_m>2$. As $m\to\infty$, $p_m=\alpha_m/2-1\sim 2\gamma_m^2/\pi$ and $p_m\log n_m\to0$. The integral test gives $\sum_{n\ge n_m} n^{-1-p_m}\sim1/p_m$, yielding (Z2). In particular the sum of squared physical sampling distances diverges in each direction, but this is below the necessary Blaschke exponent.

## 2. A weighted interpolator of the differentiated trace

Take $B>\sqrt2 L+10$ fixed. For an analytic function $G(t,s)$ define
$$
           W_G=-\partial_x[x\,\mathrm{avg}_{S^2}
                               G(t+i x\omega_1,s+i x\omega_2)] .
$$
Here we will use the ordinary contour on the entire shifted wedge. The expansion at $x=0$ from (P21), with the opposite sign, proves evenness and harmonicity where this integral is analytic by continuation. Put
$$
       \mathcal B G=(\partial_x D W_G)(t,0,s).
$$
Then
$$
       \mathcal B=t^5(\partial_t^2+\partial_s^2)^3
                      +\sum_{j=1}^5 t^{j-1} B_j(\partial_t,\partial_s),
                                                                    \tag{Z3}
$$
with homogeneous constant coefficient $B_j$ of degree $j$ or zero. In $\partial_xD$ the coefficients of derivatives of order $j$ are homogeneous of degree $j-1$ in $(t,x)$. At $x=0$ the order-six term is just $t^5\partial_x^6$, which gives the stated sign after the harmonic recursion. Odd normal derivatives vanish.

Use
$$
   T=t+B,\quad Z=T^2,\quad w=s^2,\quad
   E(t,s)=\exp[-A Z-b w-H(Z)],\qquad H(Z)=Z/\operatorname{Log}^{\mu}(C_0+Z)
$$
as in (P24) with large $C_0$. Fix $b>0$, and $A$ sufficiently large depending on $b$ and the integer $p=16$ used below. We use the interpolation variables
$$
  z_{nm}=(a_m\sqrt n+B)^2,\qquad
  P_{nm}(Z)=\prod_{l\in I_n,\ l\ne m}
        \frac{Z-z_{nl}}{Z+z_{nl}}
        \frac{z_{nm}+z_{nl}}{z_{nm}-z_{nl}} .
$$
They have $P_{nm}(z_{nl})=\delta_{ml}$ and, for $\Re Z\ge-1$,
$$
                    \sum_{m\in I_n}|P_{nm}(Z)|
                           \le C_\epsilon n^\epsilon              \tag{Z4}
$$
for any fixed $\epsilon>0$. Indeed $a_m\asymp m+1$ with derivative comparable to one as a real function of $m\ge0$. The real node ratios satisfy
$|z_{nm}-z_{nl}|/(z_{nm}+z_{nl})\ge c|m-l|/(m+l+2)$.
With $K=\lfloor(\log n)^{4/5}\rfloor$, the constant product is bounded by $(C K)^K/(m!(K-m)!)\le e^{C'K}$. The other factors cost at most $1+2/(z_{nl}-1)$ each, with bounded product by $z_{nl}\gtrsim n(l+1)^2$. This proves (Z4).

Choose $p=16$. Define the entire functions
$$
  \chi(z)=\left(\frac{\sin\pi z}{\pi z}\right)^p,\qquad
  b_0(z)=\chi(z)T_7(1/\chi)(z),\qquad b_1(z)=z\, b_0(z)
$$
where the Taylor polynomial is at zero. Through order seven their jets at zero are those of $1,z$ respectively, and at every other integer they vanish to at least order $p$. For data $(\mu_i,\nu_i)$ use the real Banach norm $N_*=\sup_{i=(n,m)} n(|\mu_i|+|\nu_i|)$. Set
$$
  H_*(Z,w)=\sum_{n\ge e^{M_0^2}}\sum_{m\in I_n}
       P_{nm}(Z)[\mu_{nm} b_0(w-n)+\nu_{nm} b_1(w-n)],
         \qquad G(t,s)=E(t,s) H_*((t+B)^2,s^2).
$$
For $\epsilon=1/8$ and $\Re Z\ge-1$,
$$
 |H_*(Z,w)|\le C N_* e^{p\pi|\Im w|}
       \sum_n\frac{n^{-1+\epsilon}}{(1+|w-n|)^8}
            \le C' N_* e^{p\pi|\Im w|}.                         \tag{Z5}
$$
These follow from (Z4) and the degree at most eight in the entire factors. The series converges locally normally. On $|w-n|\le 2$ the sum is bounded by $C n^{-1+\epsilon}$ by splitting at $n/2$.

In the real shifted wedge use $t+i x\omega_1$, $s+i x\omega_2$. Then $\Re Z=T^2-x^2\omega_1^2\ge x^2\omega_2^2$ and
$$
      -A\Re Z-b\Re w+p\pi|\Im w|
       \ \le -(A-b-2p^2\pi^2/b)\Re Z-b s^2/2 .
$$
Take $A>b+2p^2\pi^2/b+1$. The additional $-\Re H(Z)$ supplies a negative multiple of $\Phi_{1+\mu}(T)$ by the argument bound of (P25), since $|Z|\asymp T^2$ at these points and $\Re Z\ge0$. The same estimates with bounded additive losses hold on complex disks of radius $c/(1+|\xi|)$ in the three coordinates for sufficiently small $c$, because $Z,w$ change by bounded small amounts. Fixed-order derivatives cost only fixed powers. The analytic even harmonic function $W_G$ and each of its fixed derivatives on the wedge thus have bound
$$
               C N_*\exp[-c\Phi_{1+\mu}(|\xi|)].                 \tag{Z6}
$$
This gives the weighted face bound required for (D23). The construction is linear over the reals.

## 3. The six derivatives and the true pair difference quotients

Use $E_0=\mathcal B E$, $R_i=\sqrt n/\gamma_m$. On the complex disk $|w-n|\le1$ of each node write
$$
       s=\sqrt w,\quad t=a_m\sqrt w,\quad
           Z=(t+B)^2,\quad \rho=\sqrt w/\gamma_m
$$
with the positive-real square root on the center. Uniformly there for large $M_0$,
$$
  E_0/E=t^5\big[4A^2(t+B)^2+4b^2 s^2\big]^3(1+o(1)),
                 \qquad |E_0/E|\asymp R_i^{11}.                 \tag{Z7}
$$
Indeed the logarithmic derivative of $E$ in $t$ is $-2(t+B)(A+H'(Z))$ with $H'(Z)=O(\log^{-\mu}|Z|)$, and the $s$ derivative is $-2bs$ in logarithmic form. All derivatives of $\log E$ of orders two through six are bounded there by direct differentiation or Cauchy for $H$ on disks of radius comparable to $|Z|$. In (Z3) only the terms with six first logarithmic derivatives can have size $R_i^{11}$ after division by $E$. The two squared quantities in (Z7) have arguments $O(1/n)$ so do not cancel. The same proof is uniform in the larger disk $|w-n|\le c_1 n$ for fixed small $c_1$, with arguments $O(c_1)$ instead, and at every point $(t/v,s/v)$, $0<v\le1$, with scale $R_i/v$.

By the product rule write
$$
 \frac{\mathcal B G}{E_0}=
     H_*+\sum_{1\le a+b'\le6} C_{ab'}(t,s)\,
                              \partial_Z^a\partial_w^{b'} H_* . \tag{Z8}
$$
The coefficients are bounded uniformly on the larger disks just specified, so their derivatives with respect to the ray variable $w$ at $w=n$ cost $O(1/n)$. Indeed each of the $j$ derivatives in a term of (Z3) costs at most $C R_i$ after factoring $E$, counting a derivative landing on $Z$ or $w$ at its chain rule cost. The prefactor $t^{j-1}$ gives at most $C R_i^{11}$, and (Z7) applies. The same uniform coefficient bound holds on the dilated disks with $R_i/v$.

At $w=n$ the value and first derivative with respect to **the ray parameter** of (Z8) are
$$
             \mu_i+C_{01}(a_m\sqrt n,\sqrt n)\nu_i,\qquad \nu_i
                                                                        \tag{Z9}
$$
up to errors $\le C n^{-2+\epsilon} N_*$ in each component. Here is the detailed derivative check. On the disk $|w-n|\le1$, Cauchy in $Z$ on a disk of radius $cR_i^2$ gives bounds $C_a R_i^{-2a}n^{-1+\epsilon}N_*$ for the needed derivatives of $H_*$ including any fixed number of $w$ derivatives, by (Z5). Terms with $a\ge1$ therefore have the required error size, also after one total differentiation because $|dZ/dw|\le C R_i^2/n$. For terms with $a=0$ the same derivative of $Z$ gives an $O(n^{-2+\epsilon}N_*)$ error, and the coefficient derivative costs $O(1/n)$. The pure $w$ derivatives of orders through seven at fixed $Z=z_{nm}$ give exactly the jet of $\mu_i+\nu_i(w-n)$ by the chosen cardinal functions and (Z4). This proves (Z9). On $|w-n|\le1/2$ the second total derivative of (Z8) is bounded by $C n^{-1+\epsilon}N_*$ by Cauchy. Thus at $w_{i0}$ and in the forward difference divided by $w_{i1}-w_{i0}$ the error in (Z9) is at most
$$
       C N_* n^{-1+\epsilon}(n^{-1}+\kappa^3 n^{-1/4}).
$$
The block triangular maps in (Z9) and their inverses have uniformly bounded norm. This step retains the cost of the six derivatives even though the pair spacings tend to zero.

Use now the actual measurement
$$
 \mathcal V_G(\rho,e_m)=
    \mathcal B G(t,s)+\int_0^1 L_\rho(v)v^{-3}
                               \mathcal B G(t/v,s/v)\,dv .
$$
We divide both terms by $E_0(t,s)$ before taking the ray differences. The preceding estimate was for the first term. For $|w-n|\le1/2$, (Z5)–(Z8) and Cauchy on fixed small $Z,w$ disks at the dilated arguments give
$$
     \left|\frac{\mathcal B G(t/v,s/v)}{E_0(t,s)}\right|
       \le C N_* v^{-11}
               \exp[-cR_i^2(v^{-2}-1)+p\pi|\Im w|/v^2].
$$
To verify the sign of the radial decay, the real parts of $(t/v+B)^2-(t+B)^2$ and of $w/v^2-w$ are at least $c|t|^2(v^{-2}-1)$ and $c n(v^{-2}-1)$ respectively. The difference in $H$ is bounded in modulus by $C(\log R_i)^{-\mu}R_i^2(v^{-2}-1)$ by the derivative estimate along the segment in $Z$. This verifies the asserted bound. The term in $|\Im w|$ is absorbed by halving the decay constant and inserting a fixed factor. As $|L_\rho(v)|\le C\kappa^2 R_i^{-2}v^{3/2}$, the normalized integral is holomorphic on this disk and has bound $C\kappa^2 R_i^{-4}N_*$ there. Indeed integrating any fixed power of $v^{-1}$ against $\exp[-c R_i^2(v^{-2}-1)]$ costs at most $C R_i^{-2}$ by the substitution $1/v^2-1$. Cauchy gives the same bound for the first derivative on the smaller disk of radius $1/4$.

It follows that the operator sending the data to the negative-endpoint value and the pair difference quotient of $\mathcal V_G/E_0$ is boundedly invertible on the sequence space with norm $N_*$. Its distance to (Z9) is at most
$$
          C\sup_{n\ge e^{M_0^2}}
           ( n^{-1+\epsilon}+\kappa^3 n^{-1/4+\epsilon}
                                         +\kappa^2 n^{-1}).
$$
Choose $M_0$ large, with $0<\kappa\le1$. Compose with the uniformly bounded triangular inverse and use the norm-convergent Neumann series. The inverse norm is bounded independently of all larger starts and smaller $\kappa$. This is an operator on the full infinite list. Real data give real functions.

## 4. The prescribed poles and the true material

In (P21) replace $A H(Z)$ everywhere in the regularization, including the normalizing constant, by
$$
                         A_* Z+ H(Z),
$$
where $A_*$ is fixed and larger than $10(A+b+1)$. Call the resulting pole test $\widetilde W_X$. The argument of (P20)–(P25) is unchanged: on the deformed contour $\Re Z_X\ge-C|\xi|$ and the extra possible growth is absorbed by $\Phi_{1+\mu}$. The real part of the derivative of the new exponent on the horizontal tail has the additional positive constant $A_*$. Thus the decay, weighted face bound and singular normalization hold. In the complex disks $|w-n|\le1/2$ used above we have
$$
                  Z_X(t/v,s/v)=\rho^2/v^2+O(R_i/v+1)
$$
uniformly, and $\Re(\rho^2)\ge (1-1/n)R_i^2$. The trace in (P24) and harmonic recursion give
$$
 \left|
  (\partial_xD\widetilde W_X)((\rho/v)e_m)
 \right|\le C\exp[-A_* R_i^2/(2v^2)].
$$
For the fixed derivatives use Cauchy on unit tangential disks at the indicated arguments and absorb the polynomial factors. Hence dividing the Volterra-corrected reading by $E_0(t,s)$ gives a function bounded by $C e^{-c R_i^2}$ on the disk by (Z7) and the choice of $A_*$. The same holds for its first derivative on a smaller disk. The negative of its values and normalized forward differences therefore have bounded $N_*$ norm uniformly in the target and all the fixed small parameters. Invert the preceding operator on these data. Then
$$
               W=\widetilde W_X+W_G
$$
has (P20), the uniform weighted face bound for (D23), and exactly zero corrected readings on every scheduled point in (Z1), since the two tests have the same normalization at each point. The omitted $\rho^3$ factor multiplies a vanishing sum. No direction-dependent deletions have occurred.

Therefore (D20)–(D27) apply directly to this list, with the same uniformity in $\kappa$. In the physical parameter choices of cost9-close §7, fix the modified constants in (D26) in advance, then $c$, the finite family, $M$, $r$ and $\delta$, as for the general tails. Take $M_0$ large enough throughout and the list beyond the finite prefix, using the fixed $\kappa=\delta r$. Every selected point lies over the changed wall in the central half-box by the cone margin. The resulting single physical body has the near-critical wall estimate, the entire analytic exposed open side, all real mirror rows, the finite complex prefix on both endpoints, the isolated doublet and the two independent strict checks, and also **both real endpoint zeros** of every pair in (Z1), with the limit in (Z2). This is not a proof of the desired divergent weights. The nonzero arc precludes such divergence in every fixed direction.

**cost7-rate through (R8)**

# 只到有限阶的临界正则性代价

本稿允许真实壁的**全部 Taylor 系数自由变化**。不要求平面、抛物面或任何预选形式图，不假设有统一的全部阶导数界。核心是单点近似只到第 \(N\) 阶时的临界估计。它限制任何产生真实解的近似方案。至于匹配本身，结论有明确的非匹配数据前件，不能用于断言排除所有材料。

## 1. 局部输入与结论

在正交几何中令 \(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2,\ Y=(u,s)\)，取 \(P=0\)。真实单体 \(A\) 的自身流体局部为 \(a>H(Y)\)，其中 \(H(0)=0,\ \nabla H(0)=0\)，\(\|H\|_{C^2}\le B\)，在一个固定图盒内无其他墙。固定 \(K>0\) 和相位 \(|\eta|=1\)。取真实投影 \(V=\Re(\eta U_A)\)，在同一盒的流体侧有统一 \(C^3\) 界 \(B\)，整体光滑到界。可等价地在这里给固定的 \(C^3\) 实延拓界。若用反射于图边的有限外推给延拓而要求统一控制其到三阶导数，亦可把壁界加到 \(C^3\)。下文只需一个实延拓，使 Laplace 残差在真壁附近至多常数乘至壁距离。没有图的更高阶统一界进入常数。

设以下两项只要求到整数 \(N\ge2\)：
\[
 \begin{split}
 \partial_t^i\partial_s^j \partial_x V(P)&=0
                                  &&(i+j\le N),\\
 |H(Y)-T_{n-1}H(Y)|
   &\le C_N^{n+1}[n!(\log(e+n))^n]^{1/2}|Y|^n
                                  &&(1\le n\le N).
 \end{split}                                                          \tag{R1}
\]
第二式在一个固定实盘成立，\(T_{n-1}\) 在 \(P\) 取，设 \(C_N\ge2\)。\(C_N\) 可以随 \(N\)、随材料变化。选固定足够大的 \(D_0\)，在 \(\Re w>0\) 写
\[
  \tau(w)=(D_0+\sqrt w)^{-1},\qquad
   F_j(w)=\partial_s^j\partial_x V(P+\tau(w)e_t).
\]
使用实导数的全纯延拓。任给固定 \(J_0\) 及 \(0<d_0<d_1<\infty\)，有统一常数 \(C,c>0\)，使
\[
 \max_{\substack{0\le j\le J_0\\ d_0\le w\le d_1}}
       |F_j(w)|\le
 C\exp\left[-\frac{c}{C_N^2}
                   \log\log(e^e+N)\right].                            \tag{R2}
\]
若左侧在整个族上至少 \(\delta>0\)，那么
\[
                C_N\ \ge\
        c'\sqrt{\frac{\log\log(e^e+N)}{\log(C/\delta)}} .               \tag{R3}
\]
这是无量纲图常数的一种归一化，\(C\) 可增大保证分母正。

此处只需导出 (R8)，其它分别讨论的应用不作为本章前件。


## 2. 帽的选择，特别是截断阶后的无限缩放

以下使用上文 edge-critical §§2–3 的解析帽和相邻差估计，写明本稿的新尺度和有限阶接口。实延拓可在 \(a<H\) 取
\[
       \widetilde V(a,Y)=\sum_{i=1}^3 b_i
               V(H(Y)+i(H(Y)-a),Y),\qquad
              \sum_{i=1}^3 b_i(-i)^j=1,\quad 0\le j\le2 .
\]
这里 \(i\) 是整数索引。按法向图变量 \(a-H\) 取二阶匹配，故延拓 \(C^2\)。其 Laplace 残差沿 \(a\) 的一阶导数分侧有界，因为只涉及 \(H\) 到二阶、\(V\) 到三阶，故残差有第 1 节所需的距离界。

取固定充分大的 \(B_0\)，置 \(n_0=\lceil B_0 C_N^8\rceil\)。若 \(N<2n_0\)，则 \(\log\log(e^e+N)/C_N^2\) 本来有统一上界，(R2) 由局部有界性给出。以下 \(n_l=2^l n_0,\ 0\le l\le L\)，其中 \(L\) 为使 \(n_L\le N\) 的最大整数。取
\[
 \begin{array}{ll}
   r_l=\delta_0/[C_N\sqrt{n_l\log(e+n_l)}],&
            H_l=T_{n_l-1} H,\quad A_l=n_l\qquad(0\le l\le L),\\
   r_{L+b}=2^{-b}r_L,&
           H_{L+b}=H_L,\quad A_{L+b}=(1+b)n_L\qquad(b\ge1).
 \end{array}                                                         \tag{R4}
\]
\(\delta_0>0\) 固定足够小。相邻半径比有统一正下界。所有 \(l\) 均有
\[
   \sup_{|Y|\le r_l,\ {\rm real}}|H-H_l|\le C e^{-cA_l},\qquad
   |H_l(Y)|\le C |Y|^2
             \quad(|Y|\le 4r_l,\ Y\in\mathbb C^2) .                     \tag{R5}
\]
第一项是 (R1) 与 \(n!\le n^n\)，在末阶之后还得 \(2^{-bn_L}\)。第二项将二次齐次式用实际 \(C^2\) 界控制。从 (R1) 沿实射线取极限，并由极化把 \(k\) 次齐次式扩到复单位球，得其模至多
\(C_*^k C_N^{k+1}(k\log(e+k))^{k/2}\)。
所以 \(3\le k<n_l\) 的和除以 \(|Y|^2\) 后至多
\[
   C C_N^3\sum_{k=3}^{n_l-1} k\log(e+k)
       \left(C_*\!'\delta_0
                \sqrt{\frac{k\log(e+k)}{n_l\log(e+n_l)}}\right)^{k-2}
                      \le C C_N^3 n_l^{-1/2}.
\]
提取一份 \(n_l^{-1/2}\) 后的多项式损失由几何级数吸收，最后用 \(n_l\ge B_0 C_N^8\)。\(l>L\) 的盘更小。由此常数确实与 \(C_N,N\) 无关。


在 \(D_l=B_{r_l}\cap\{a>H_l(Y)\}\) 解 Helmholtz，边值为
\(\widetilde V(a,Y)-\widetilde V(H_l(Y),Y)\)，记为 \(V_l\)。帽底为零迹。由 (R5)、小域强制性与二次障碍函数，
\[
                   \|V_l-\widetilde V\|_{L^\infty(D_l)}
                              \le C e^{-c A_l}.
\]
由 edge-critical 的 (A4)–(A6) 估计有固定 \(\rho>0\)，在以原点为心、半径 \(\rho r_l\) 的三维复球中
\[
                   |V_l|\le C,\qquad
                   |V_{l+1}-V_l|\le C e^{-c A_l}.                    \tag{R6}
\]
其中实箱外推只须相邻半径可比，以及相邻两次实误差在正侧实小箱中均为 \(O(e^{-cA_l})\)。这两项在截断阶后仍成立。复域解析估计用 (R5) 的统一解析图界，不用真实图在邻点解析。

## 3. 用有限阶信息压低每一层

对 \(k\) 次 Taylor 齐次系数，由 (R6) 在单位方向上的相邻差至多 \(C e^{-c A_l}(C'/r_l)^k\)。因 \(l=L+b\) 后 \(A_l=(1+b)n_L\) 而 \(r_l=2^{-b}r_L\)，对 \(k\le c_1 n_L\) 可取 \(c_1\) 小使这些差可和。并且极限为真实射流。事实上对每个给定的 \(N\)，先再减小 \(c_1\) 给下一阶导数留余量，在 \(\rho r_l/2\) 的复球上直至 \(k+1\) 阶导数由初值和各相邻差求和有有限上界，此时允许依赖 \(N\)。在实正侧固定开箱把 \(X=r_l X_*\) 代入 \(V_l\) 与 \(V\) 的 Taylor 式。实差 \(O(e^{-c A_l})=o(r_l^k)\)；各阶系数差与其极限之差乘 \(r_l^j,\ 0\le j\le k\) 也为 \(o(r_l^k)\)，由末层的几何级数直接可见。依次比较齐次式，在开箱上的相等即多项式相等。

对 \(j\le J_0\)，令
\(G_l(\tau)=\partial_s^j\partial_x V_l(P+\tau e_t)\)。
其 \(k\) 次系数的极限在 \(0\le k\le c_2 n_L\) 均为零，由 (R1) 及上段，取 \(c_2<c_1\) 并把 \(n_0\) 下限选得足够大。在 \(|\tau|<\rho r_l/2\) 用 Cauchy 把 (R6) 第二式换成 \(G_{l+1}-G_l\) 时，仅损失固定次幂 \(r_l^{-1-J_0}\)，减小 \(c\) 后仍为统一的 \(Ce^{-cA_l}\)。由固定起始尺度估计或只对该阶的原式用 Cauchy，另有 \(|G_l|\le C r_l^{-1-J_0}\)。


对每个 \(l\le L\)、\(|\tau|\le \rho r_l/8\)，把 \(G_l\) 的低于 \(\epsilon n_l\) 次项分别用相邻差望远镜到无穷。第 \(k\) 次项的模至多
\[
                C\sum_{b\ge0} e^{-c A_{l+b}}
                          (r_l/(2r_{l+b}))^k .
\]
这里 \(\log(r_l/r_{l+b})\le C b\)，并且
\(A_{l+b}\ge n_l(1+b)\)，即使跨过末层也成立。故取固定 \(\epsilon\le c_2\) 足够小，和至多 \(C e^{-c' n_l}\)。高于此界的项直接用 \(G_l\) 的上界及几何级数。于是
\[
                 |G_l(\tau)|\le C e^{-c' n_l}
                            \quad(|\tau|\le \rho r_l/8,\ l\le L).     \tag{R7}
\]
在这一估计中，识别真实射流时允许出现的依赖 \(N\) 的导数常数不进入最终界。

## 4. 压到临界半平面边线并积分

对 \(\Re w\ge0,\ w\ne0\)，写 \(\tau(w)=a_1+i b_1\)，则
\(a_1-|b_1|\ge D_0|\tau|^2\)。
在中心 \(P+a_1 e_t\)、垂直 \(e_t\) 的实盘上，半径 \(|b_1|\) 加 \(c|\tau|^2\) 的领仍在真实流体内。只需用流体法向投影至少
\((a_1-|b_1|)/\sqrt2\)，压过固定二次图界。取 \(D_0\) 足够大，(R5) 也保证当 \(|\tau|\le c' r_l\) 时同样的盘带领位于 \(D_l\)。

据下面直接写出的波盘论证，实解的每个固定导数可全纯评价至 \(P+\tau e_t\)，并在 \(\Re w=0,\ w\ne0\) 处局部全纯。基于上述领宽的内部导数估计只损失固定次幂 \(|\tau|^{-C_{J_0}}\)。具体地对导数取沿 \(e_t\) 的纯虚位移，相应 \(x,s\) 截面传播为 \(\partial_{b_1}^2 T=(\Delta_{x,s}+K^2)T\)，初速度为 \(i\) 乘真 \(t\) 导数。乘额外变量的 \(e^{K v}\) 用三维波球面平均，只需实盘上初值及一阶导数和初速度。用实盘内部解析性给局部复参数，或检验 \(T_{b_1}-iT_{a_1}\) 的两个数据为零，即得全纯性。故 \(F_j\) 有固定幂次增长，除以固定 \(C_3(1+w)^{p_*}\) 后得模至多一的全纯 \(B_j\)。对两个解之差应用同一估计，在 \(|\tau|\asymp r_l,\ |\tau|\le c'r_l\) 时，实域误差给的指数小量仍保留。结合 (R7)，有
\[
  -\log |B_j(i v)|\ge c n_l,\qquad
        A_* C_N^2 n_l\log(e+n_l)\le v
                      \le 2 A_* C_N^2 n_l\log(e+n_l).                  \tag{R8}
\]
这里 \(A_*\) 是充分大的固定常数，使上述所有 \(\tau\) 都在 (R7) 的盘中和所需可比尺度。各区间互不重叠。

**sp11-budget**

# The complete sequence of one-point Taylor costs at a right-angle crossing

This chapter gives a sequence criterion for the same physical problem as **sharp-end**. Its necessary part uses the last analytic cap in **cost7-rate**. Its sufficient part replaces the radial weight, the holomorphic damping function and the root estimates in the return via **direct-pole**, **sp10-shifted-tail**, **direct-face**, **direct-return**, **cost8-root** and **cost9-close**. We use no norm-equivalence inference from (H5) of **sp7-helmholtz**.

## 1. Statements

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

## 2. One top interval per dyadic order

First consider a fixed material satisfying (BG2) and having unequal far fields. Some finite transverse derivative \(j_0\) has a nonzero reading at some point of the small axial subsegment
\[
      P+(D_0+\sqrt w)^{-1}e_t,\qquad 1<w<2 ,
\]
for \(D_0\) fixed as in §4 of **cost7-rate**. Indeed, if every such derivative vanished throughout, all mixed tangential derivatives of the real mirror-normal derivative would vanish at an interior point. By real analyticity this derivative would be zero on a mirror open piece. The real part of
\(\eta(U_A-U_A\circ M)\) would have zero Cauchy data there and thus vanish in the unbounded common exterior by the equation and continuation. This difference is outgoing, with the incident waves cancelling exactly. A purely imaginary outgoing field in the exterior has zero far field, by taking radii with phase \(1\) and \(i\) in each direction in its far-field expansion. This contradicts the assumption. Conversely, equality of the far fields gives equality of the fields on the unbounded common exterior by Rellich and continuation, hence (BG2) by interior symmetry and smooth one-sided limits in the exposed cone.

The holomorphic function \(B_{j_0}\) of §4 of **cost7-rate** is the fixed reading normalized by a fixed \(C_3(1+w)^{p_*}\), with modulus at most one in the right half-plane. Its normalization is independent of the Taylor budget and order. Fix \(w_*\in[1,2]\) where \(B_{j_0}\ne0\). For each \(N=2^j\) use (R1) at this \(N\) with \(C_N=C_N(A)\). If \(N\ge2\lceil B_0 C_N^8\rceil\), keep just the last of the intervals from (R8). With \(n_*\in(N/2,N]\) the last cap order, it gives
\[
   -\log |B_{j_0}(iv)|\ge c n_* ,
       \quad V_N\le v\le 2V_N,\qquad
       V_N=A_* C_N^2 n_*\log(e+n_*).                            \tag{BG8}
\]
All constants are the same for every such \(N\). The two parities of \(j\) give two separate collections of disjoint intervals. Indeed on increasing \(N\) by a factor at least four, the new last cap order exceeds twice the previous one, and \(C_N\) cannot decrease. The Jensen bound in §4 of that proof, applied to each collection, yields
\[
   \sum_{\text{these }j}\frac{1}{j C_{2^j}(A)^2}
                 \le C\big(-\log |B_{j_0}(w_*)|\big).
\]
Here the Poisson weight \(w_* /(w_*^2+v^2)\) integrates over the interval in (BG8) to at least \(c/V_N\). At the omitted \(N\), one has \(C_N^{-2}\le C N^{-1/4}\), a summable error on dyadic indices. This proves (BG3). The argument never asserts disjointness across two consecutive top intervals whose last cap orders may be closer than a factor two.

On the uniform family in the statement one may use \(j_0=0\) and choose \(w_*\) separately for each member with a uniform positive lower bound for \(|B_0(w_*)|\), where the subscript here refers to the reading. Otherwise take a sequence tending uniformly to zero on this axial subsegment. Interior estimates and subsequences on the common interior neighborhoods of compact axial subsegments give a real analytic limit of the real reading all the way to the arc. It is zero by one-variable continuation, contradicting the fixed arc margin. This uses the whole positive axial segment in the common visible chart, with the near end supplied by the uniform crossing graph bounds. Thus the sum in (BG3) is uniformly bounded there.

For any such member, if \(T=\sup_{2\le n\le N}C_n(A)/B_n<\infty\), monotonicity gives \(C_n(A)\le T\beta_n\). Therefore \(I_N\le C T^2\) on a uniform family. For a single material the same reasoning with its own constant proves condition 2 implies condition 1. To see (BG7), write \(c_j=C_{2^j}(A)\). In the convergent series (BG3), the sum over \(\lfloor\sqrt J\rfloor\le j\le J\) is at least \(c(\log J)/c_J^2\) and tends to zero. Taking \(2^J\le N<2^{J+1}\) proves (BG7).

## 3. Uniform majorants for the budgets

We first prove the upper bound of (BG6), assuming \(I_N<\infty\). Let \(b_n=\sqrt{I_N}\,\beta_n\) on the given range. It is nondecreasing and \(b_n\ge1\) by the \(j=1\) term. For \(r\ge0\) set
\[
    \ell(r)=\log(e^e+r),\qquad y(r)=\log\ell(r).
\]
Define a nonincreasing step function \(f\) for \(y\ge1\) by
\[
     k(y)=\max(2,\lfloor\exp(\exp y)-e^e\rfloor),\qquad
     f(y)=b_{k(y)}^{-2}
\]
when \(k(y)\le N\), with \(f(y)=0\) thereafter. Extend constantly to \(y<1\). Then \(0\le f\le1\), and
\[
              \int_1^\infty f(y)\,dy\le C
                  + C\sum_{2^j\le N,\ j\ge1}
                                       \frac1{j b_{2^j}^2}\le C'. \tag{BG9}
\]
Indeed \(y(2^{j+1})-y(2^j)\le C/j\). The constants are absolute.

For the single-material little-\(o\) result at \(N=\infty\), enlarge \(f\) before continuing. Since \(f\) is integrable and nonincreasing, \(v f(v)\to0\), by integrating on \([v/2,v]\). Choose \(v_i\uparrow\infty\) with
\[
        v_i f(v_i)+\int_{v_i}^\infty f(v)\,dv\le 2^{-i},
                                             \qquad i\ge1.
\]
Use \(f_1(y)=f(y)+\sum_{i\ge1} f(\max(y,v_i))\). This is nonincreasing, with supremum at most two and integral over \([1,\infty)\) at most \(C'+1\). It satisfies \(f_1(y)/f(y)\to\infty\) since all summands with \(v_i\le y\) equal \(f(y)\). For (BG6) simply use \(f_1=f\).

Now define
\[
 \begin{split}
    g_0(y)&=f_1(y)+(1+\max(1,y))^{-2},\\
    g(y)&=\int_0^\infty e^{-v}g_0(y-v)\,dv,\qquad
    W(r)=\frac{g(y(r))}{\ell(r)},\qquad
    \Phi(R)=R^2 W(R^2).
 \end{split}                                                      \tag{BG10}
\]
Here \(W\) is a scalar radial coefficient. The Green tests will carry subscripts. The function \(g\) is nonincreasing with \(g\ge g_0\). It is absolutely continuous on compact intervals, with \(g'=g_0-g\) almost everywhere, so \(-1\le(\log g)'\le0\). Its supremum and its integral over \([1,\infty)\) are uniformly bounded, the latter by integration of (BG10) and the constant extension to the left. In particular, for \(0\le r\le t\),
\[
   1\le\frac{W(r)}{W(t)}
       \le\left(\frac{\ell(t)}{\ell(r)}\right)^2,\qquad
   \frac1{\ell(t)(1+y(t))^2}\le W(t)\le\frac{C}{\ell(t)} .
                                                                    \tag{BG11}
\]
The logarithmic derivative of \(W(t)\) with respect to \(\log t\) lies between \(-2/\ell(t)\) and zero almost everywhere. Thus \(\Phi\) is increasing, with \(\Phi(R)/R\) increasing beyond an absolute radius. It dominates \(\sqrt R+\log(e+R)\) at infinity uniformly. Fixed changes of scale preserve \(\Phi\) up to uniform factors depending on the change. In particular \(\Phi(r R)\ge r^2\Phi(R)\) for \(0<r\le1\).

## 4. A holomorphic damping function for the same profile

The profile in (BG10) need not have a complex extension. Instead use a positive superposition of rational functions. Fix \(C_0>1\) large enough for the bounded part of the geometry in (P23). For \(z\in\mathbb C\setminus(-\infty,-C_0]\), let
\[
     H_{\rm an}(z)=\int_{C_0}^\infty
                         \frac{z}{t+z}W(t)\,dt,\qquad
     E(r)=\int_{\max(r,C_0)}^\infty W(t)\,\frac{dt}{t},
                    \qquad \Psi(R)=R^2 E(R^2).                    \tag{BG12}
\]
These definitions are unrelated to the wall \(H\) or the real analytic field input called \(E\) in (D24). All constants below can be fixed uniformly for the profiles in (BG10). Indeed
\[
     E(r)\le C,\qquad E(r)\ge c\,\ell(r) W(r)
                           \ge \frac{c}{(1+y(r))^2}
                                   \quad(r\text{ large}).         \tag{BG13}
\]
For the first inequality use \(dy=dt/[(e^e+t)\ell(t)]\) and the uniform integral bound on \(g\). For the second integrate from \(r\) to \(r^2\), applying (BG11). We have \(rE'(r)=-W(r)\) above \(C_0\). Consequently \(\Psi(R)/R\) is increasing for all sufficiently large \(R\), and \(\Psi\) is comparable at fixed multiples of its argument. The integral in (BG12) converges locally normally by (BG13), with uniform bounds on compact subsets of its domain. It is real on the positive axis, with \(H_{\rm an}(0)=0\).

We record estimates up to and past the imaginary axis. Uniformly for \(|\arg z|\le3\pi/4,\ r=|z|\) large,
\[
 \begin{split}
    H_{\rm an}(z)&=z E(r)+O(rW(r)),\\
    H_{\rm an}'(z)&=E(r)+O(W(r)),\\
    |(z\partial_z)^j H_{\rm an}(z)|&\le C_j r E(r)
                                               \quad(j\ge0).
 \end{split}                                                       \tag{BG14}
\]
For the first two expressions split the integral at \(t=r\), using
\(|t+z|\ge c(t+r)\) and the derivative \(t/(t+z)^2\). On \([C_0,r]\) the first expression costs at most \(C\int_{C_0}^r W(t)\,dt\le C'rW(r)\). This last estimate follows by splitting at \(\sqrt r\), applying the upper bound on \(W\) on the lower part, and (BG11) on the upper part. The derivative costs at most \(C W(r)\) there. On \([r,\infty)\) subtract the respective kernels \(z/t\) and \(1/t\). The errors are bounded by \(Cr^2/t^2\) and \(Cr/t^2\) before multiplication by \(W(t)\le W(r)\). The derivative estimates of any fixed order follow by Cauchy on relative disks, using the same proof on a slightly wider fixed sector avoiding the cut and the comparability of \(E\) there.

For each fixed \(C_b>0\), in the range \(r\) large and \(\Re z\ge-C_b\sqrt r\), we have
\[
 \begin{split}
     \Re H_{\rm an}(z)&\ge c\, r W(r),\\
     \Re H_{\rm an}'(z+y)&\ge c E(r+y)
                                                   \quad(y\ge0).
 \end{split}                                                       \tag{BG15}
\]
For \(\Re z\ge0\), the real part of \(z/(t+z)\) is
\((r^2+t\Re z)/|t+z|^2\), nonnegative and bounded below by \(1/9\) when \(r\le t\le2r\). Apply (BG11). A negative real part of the specified size costs at most \(C\sqrt r\) by (BG14) on the segment to the imaginary axis, absorbed by the lower bound in (BG11). The second line follows from (BG13)–(BG14) since \(|z+y|\asymp r+y\) and \(W(r+y)/E(r+y)=O(1/\ell(r+y))\). In any fixed closed sector \(|\arg z|\le\pi/2-\epsilon\) the stronger bounds
\[
        \Re H_{\rm an}(z),\quad \Re(z H_{\rm an}'(z))
                                   \ \ge c_\epsilon r E(r)       \tag{BG16}
\]
hold for sufficiently large radius by (BG14). All sector constants may depend on \(\epsilon\).

## 5. Uniformity of the direct linear return

We check each use of the growth profiles in (P20)–(P54), (D20)–(D27). Keep the region and the angular projection \(J\) of (H1)–(H2) of **sp7-helmholtz**. In its weight take
\[
    w(\xi)=\exp[-\Phi(R)-\rho^{-1/2}-(-\cos\phi)^{-1/2}],
             \qquad \xi\in\mathcal A=\{\xi_a<0,\ R=|\xi|\ge1\},
 \quad \rho=(\xi_a^2+\xi_u^2)^{1/2},\quad \xi_a=\rho\cos\phi.
                                                                    \tag{BG17}
\]
Thus the projection still discards precisely angular orders \(0,\pm1,\pm2\) with its original angular measure. The kernels and identities (D7)–(D9) are independent of the weight.

### 5.1. Faces before choosing the multiplier

In **direct-face** use \(d_{\rm obs}=\|w JQ^\kappa\|_2\). In the small balls of (D22) the inverse weight is at most \(\exp(C\Phi(R)+C\sqrt R)\), with a uniform constant by (BG11) and fixed-scale comparability. The powers from averaging the Helmholtz solution after Kelvin inversion are absorbed by (BG11) as well. The radial absorption with (D9), (D21) does not use any other property of the weight. Hence (D23) holds with \(\Phi\) and an exponent coefficient \(C_{\rm face}\) fixed independently of the profile. This is the only value of that coefficient needed in the Green estimate.

### 5.2. Green pole and all tail tests

Replace \(H\) in (P21)–(P26) and \(\mathfrak h\) in (P27)–(P54) by \(H_{\rm an}\), keeping the scalar multipliers
\[
              A_m=A_\infty+2^{-m},\qquad m=-1,0,1,\ldots,
\]
where \(A_\infty\) will be fixed sufficiently large. Use \(\mathfrak H(\zeta)=H_{\rm an}(\zeta^2)\). We specify the altered estimates so that the small-frequency bound and all starts can be chosen before individual profiles.

* In (P21)–(P23) the segments from zero to the contour arguments avoid the new cut by the same geometric choice of \(C_0\). The normalizing \(c_*\) in **direct-pole** and its reciprocal are uniformly bounded for the fixed multiplier \(A_{-1}\). This follows from (BG15) on the positive axis and a uniform bound on compact positive intervals. The primitive identity (P24) continues to hold by the same integration on the positive axis followed by holomorphy in the slit domain. To see the uniform bound (P25), for \(z\) in (P23) integrate (BG15) horizontally. For horizontal displacement \(v\ge r=|z|\) the additional real part is at least \(c v E(r+v)\ge c' v/(1+y(r+v))^2\) by (BG13). This is at least \(c''\sqrt v\) for all large \(v\). The portion \(0\le v\le r\) costs at most a polynomial. Thus the bound of (P25) holds with the same coefficient \(A_{-1}\) on \(\Re H_{\rm an}(z)\). Fixed-disk Cauchy estimates and (BG15) give decay \(C_j e^{-c A_{-1}\Phi(R)}\) for all fixed derivatives at large radius on the wedge. The constant \(c>0\) can be fixed independently of the profile and multiplier by absorbing polynomial factors into half the decay exponent. The distributional poles (P20) are unchanged.

* In the shifted tube and deformed circle of (P32)–(P38) the inequalities \(\Re Z'\ge0,\ |Z'|\asymp(1+R)^2\) apply on the same fixed complex disks, and in the interior cone \(\Re Z'\ge c(1+R)^2\). Equations (BG15)–(BG16) give the two bounds of (P38) with rates \(c A_\infty\Phi(R)\) on the full wedge and \(c A_\infty\Psi(R)\) on its interior cone. Polynomial degrees may increase with the direction but the rate \(c\) stays positive and fixed. Choose \(A_\infty\) once so large that the full-wedge rates in this and the previous paragraph exceed \((C_{\rm face}+2)\Phi(R)\). Hence all the needed weighted face constants are uniform for each direction, including the pole bound uniform in targets \(|X|\le5\). This use of a large fixed multiplier replaces the strict inequality between two logarithmic powers.

* The oblique sector of each fixed \(m\) has \(\cos(2\psi_m)=\gamma_m^2>0\) as in (P27). Equations (BG14)–(BG16) yield there
\[
  \Re\mathfrak H,\quad \Re(\zeta\partial_\zeta\mathfrak H)
      \ge c_m\Psi(|\zeta|),\qquad
    |(\zeta\partial_\zeta)^j\mathfrak H|\le C_{m,j}\Psi(|\zeta|).
                                                                    \tag{BG18}
\]
The \(O_m(|\zeta|+1)\) tangential changes of the quadratic argument on fixed disks cost at most that order in the exponent, by the uniform bound on \(H_{\rm an}'\). This and all polynomial losses are absorbed into every fixed exponent gap using (BG13). Thus (P26), (P29) and (P39) hold uniformly in the profile for the specified direction indices. The Mellin extension, the strict gap for every other fixed ray, the powers that kill earlier rays and the exact trace (P36) are unchanged.

* The operator (P44) and its bound use only the reciprocal sums of the translated nodes. In (P46)–(P50) use (BG18) in the radial integral for the difference of \(\mathfrak H\) at \(\zeta/u\) and \(\zeta\). Specifically, the integral \(\int_1^{1/u}\Psi(v|\zeta|)\,dv/v\) dominates \(\Psi(|\zeta|)(1/u-1)\) beyond a uniform fixed radius, because \(\Psi(R)/R\) is then increasing. Its positive multiple bounds the real part of the difference from below, and fixed multiples bound the absolute values of its first six logarithmic derivatives from above. This gives (P49) with \(\Psi\), so the same \(O_m(\kappa^2 L_0^{-2})\) operator estimate (P50) and the uniform smallness (P53) follow. The corrected integral in (P28) was retained throughout.

Consequently the induction (P54) and the choice of starts in **sp10-shifted-tail** §6 work simultaneously over the present family of profiles. The constants used for each fixed pair of directions are uniform in the profile. At each step the earlier bounds involve only finitely many such pairs. The \(L_{0,m}\) can be fixed before \(\kappa\) and the actual input. At the eventual fixed \(\kappa\), (BG4) permits a single finite deletion per direction to meet (P43). The total correction face bound can be taken to be one. The test function for any finite combination has the original Green poles, zero corrected readings at the selected nodes and uniform face cost.

### 5.3. Coefficient return and actual potential

The singular Green identity and absorption of **direct-face** now prove (D20) uniformly for all the profiles and sufficiently small \(\kappa\), with the starts just specified. The summability of the full-circle inverse of \(D\) and the ordinary harmonic coefficient estimates give (D24)–(D27) with the same uniform bounds on the indicated analytic input ball. The contraction with harmonic polynomials and the tangent derivative at the selected nodes are the identical ones in (D25). Nothing in these identities depends on a logarithmic power. The radial kernel in the test remains the exact \(S_n(\kappa/R)\), and the potential remains (H20) with (BG17).

For clarity, the Hilbert spaces may differ with the profile. For **each** profile the input and output use its own single Hilbert space. The Riesz return for all jets and retained endpoints is bounded by (D26) with a common constant and has the norm continuity there by the geometric tail. The potential has (H21) with uniform constants for each derivative by the floor in (BG11) and the two unchanged angular factors. The Cauchy–Schwarz proof of (H21) also gives the negative-side density bound of **cost8-root** (H1) with the present \(\Phi\). Indeed \(|Y|=r/R\) under that inversion, and \(\Phi(1/|Y|)\le r^{-2}\Phi(R)\) for \(r\le1\), so one may use a fixed positive exponent \(<r^2/2\) after \(r\) is fixed. The remaining exponential absorbs every required fixed power of \(R\), and the angular factors absorb every fixed inverse power of \(\rho\) and \(-\cos\phi\). The angular gap, all axis identities, weak-to-smooth compactness for the potential at a fixed profile and (H22) are therefore unchanged. Compactness between two different Hilbert spaces is never required.

## 6. The one-point estimate on the true graph

For all integers \(n\ge1\) define
\[
     L_n=\sqrt{n/W(n)},\qquad M_n=(n!)^{1/2} W(n)^{-n/2},
                         \qquad M_0=1 .                           \tag{BG19}
\]
We need a uniform form of **cost8-root**. For every fixed \(\gamma>0\),
\[
       \sup_{t>0}t^n e^{-\gamma\Phi(t)}
                                    \le C_\gamma^{n+1}M_n .      \tag{BG20}
\]
Indeed \(L_n^n\le e^{n/2}M_n\) and \(L_n\) is increasing. By (BG11),
\(\ell(L_n^2)\le C\ell(n)\), so \(W(L_n^2)\ge cW(n)\) and \(\Phi(L_n)\ge cn\). Thus for \(t=L_n v,\ v\ge1\), we have \(\Phi(t)\ge c'nv\) using the eventual monotonicity of \(\Phi(t)/t\). The same lower bound up to a smaller uniform constant covers the initial range, since \(L_n\) has a uniform positive lower bound and \(W\) has a uniform positive lower bound on each compact interval. Now \(v e^{-\gamma c' v}\) is bounded, proving (BG20) for \(t\ge L_n\). The range below \(L_n\) is immediate.

In the kernel proof of (H2) of **cost8-root** the real remainder for each fixed derivative of order \(p\) costs
\(C_p^{n+1}d_Y^{-p-1}(|X|/|Y|)^n\) at a source \(Y\), with \(d_Y=|Y_a|\). The complex homogeneous bounds have the same form. Use the uniform negative-side density bound in §5.3 and (BG20) for the sum of the potential and the analytic input. The two estimates of that lemma follow with \(M_n\) in (BG19), uniformly for \(p\le3\) and the fixed scales of the construction.

We detail the implicit-root transfer to prevent constants depending on an uncontrolled later order from entering this estimate. The scaled physical real field used to draw the graph has
\[
        F(u^2 h,u,s)=u^3 J_{\rm root}(Y,h),\quad Y=(u,s),\qquad
        J_{\rm root}(0,h)=A_0+B_0h,\qquad |B_0|\ge c>0 .
\]
Here \(J_{\rm root}\) is exactly the three-integral formula (H5) in **cost8-root**, via the axis identities and nonnegative root in **cost9-close**. Write \(h_0=-A_0/B_0>0\) and \(h=h(Y)\ge0\) for the actual smooth root. Use \(J_n\) formed with the Taylor polynomials through order \(n-1\) of the three indicated field derivatives in the integrals. At the true root, the preceding estimates give
\[
        |J_n(Y,h(Y))|\le C^{n+1}M_n|Y|^n .                       \tag{BG21}
\]
For \(|h-h_0|\le2,\ |Y|\le c'/L_n\) in the complex variables, one has
\[
                  |J_n(Y,h)-A_0-B_0h|\le C |Y| .                 \tag{BG22}
\]
In fact \(M_j\le L_j^j\le L_j L_n^{j-1}\) for \(1\le j<n\), and \(L_j\) grows at most polynomially with a uniform bound by (BG11). Each positive-degree sum of the three differentiated Taylor polynomials is thus bounded by
\(C|Y|\sum_{j\ge1}L_j(Cc')^{j-1}\) when \(Cc'<1/2\), as the substitution points are of size \(O(|Y|)\) on these disks. The last constant term also carries a factor \(u\). This proves (BG22), uniformly for bounded \(h_0\).

By Cauchy in \(h\) the iteration \(h\mapsto h-J_n(Y,h)/B_0\) on \(|h-h_0|\le1\) is a self-map with contraction factor at most \(1/2\) after decreasing \(c'\). Its bounded holomorphic root \(h_n\) has
\[
     |h_n(Y)-h(Y)|\le C^{n+1}M_n |Y|^n
                             \quad(|Y|\le c'/L_n,\ Y\ \text{real})
\]
by (BG21) and contraction. The true root lies in the unit disk about \(h_0\) on a common small graph neighborhood by the uniform low-order bounds of the fixed construction. Only the true nonnegative root is used for evaluation of the actual field in (BG21). The Taylor polynomials of \(h_n,h\) agree through order \(n-1\). On \(|Y|\le c'/(2L_n)\) the Cauchy remainder for \(h_n\) is bounded by \(C^{n+1}(L_n |Y|)^n\). Elsewhere on the common small disk use the bound on \(h\) and the finite sum of Cauchy coefficient bounds for this same polynomial, again costing at most \(C^{n+1}(L_n |Y|)^n\). Multiplying by \(u^2\) and using \(M_{n-2}\le C M_n\) for \(n\ge2\) proves
\[
      |H(Y)-T_{n-1}H(Y)|\le C^{n+1}M_n |Y|^n
                               \qquad(n\ge1).                    \tag{BG23}
\]
The comparison of \(M_{n-2}\) with \(M_n\) follows from the monotonicity and uniform upper bound of \(W\). The first two orders also follow from boundedness of \(h\). Rescaling to the physical chart as in (R21) of **sharp-close** changes \(C\) and the disk radius by fixed factors.

## 7. Fixed scales, family and budget conversion

We make explicit which uniformity the scalar estimates buy in the nonlinear physical construction. Use **cost9-start**, **cost9-ring**, **cost9-close** with the replacement in its §7. The only high-order inputs used there are the potential, estimates (H20)–(H22), axis gap and compactness, the analytic return with estimate (C7), and the graph estimate checked here. These have been supplied in §§5–6. The exact real observations are imposed by (D27) on the unchanged central ball. The estimate (C7) follows from (D26) for the same analytic input and cubic comparison as in §4 of **cost9-close**. All constants needed before selecting the finite reference family are common, by (BG11), (BG13)–(BG18) and the fixed analytic recovery of **cost8-axis**. The small bound for \(\kappa\) in (D20) is independent of all profiles and starts.

In particular select the central axis length, return-ball constant and small cubic pressure coefficient as in **cost9-close** §4, then the finite reference family for the specified prefix. Select the common scales \(r,\delta\) as there, with \(\kappa=\delta r\) sufficiently small. The common direction thresholds can now be fixed by §5.2 and **direct-return** §3, including the conditions on cone location and on separation from the prefix. These choices precede the selection of a profile, target point and individual fixed point. Precise thresholds may depend on the prescribed lists, with no uniformity requirement across different directions.

For each fixed profile use the compact return on its own closed convex input set, exactly as in **cost9-close** §6 and **direct-return** §3. The compactness of the potential and norm convergence of the analytic return were checked in §5.3. The volume source in the free annulus and the negative-side potential have the same role as in those proofs. At the fixed point the scaled field \(E+V_{x_0'}=E+V_{x_0}\) is the true real component in the common central fluid, with the new graph lying on or above the reference plane. The restrictions of the coupled components have the same coefficient-one incident plane and the original single outgoing condition. Hence (BG2), both endpoint equations for every retained pair, the finite complex prefix, and all the geometry, spectrum and strict readings stated in §1 hold for this **one** material. Neither the incident field nor a chamber eigenfunction is adjusted after extracting the fixed point.

Take \(\mathcal F\) to be the collection of these returned materials, allowing all the profiles of §3 with the fixed choices just made. Its uniform bounds follow from the finite chart, the common (H21) and (C7) estimates, and the fixed scales. More explicitly, the central real field is the sum of an input with common analytic bounds and a potential with uniform fixed-order bounds on the reference half-box. The graph at the marked point is a uniformly bounded nonnegative root as in §6, with its low derivative bounds and derivative in the root variable separated from zero as in (H29) and **cost9-close** §5. In particular a common disk and a common \(C^2\) wall and \(C^3\) real-field bound are available. Away from the origin on the segment to the arc, the common chart cone and the fixed clearances on the other pieces supply uniformly interior neighborhoods on every compact subsegment. The local bounds there follow also from the fixed coupled energy bounds and interior estimates of **sharp-close** and **cost9-close**. The strict arc and reflected-wall margins are preserved by the same smallness choices. This establishes exactly the hypotheses used for the uniform Jensen estimate in §2. No compactness assertion about a varying prefix or about the limit of a sequence of Hilbert inverses is needed.

Finally, (BG19), (BG23) and (BG10) give on this common disk
\[
     C_N(A)\le C\big[1+g(y(N))^{-1/2}\big]\qquad (N\ge2).          \tag{BG24}
\]
Indeed \(\ell(n)/\log(e+n)\) is uniformly bounded, and \(g\) is nonincreasing. Take the \((n+1)\)-st root of the normalized estimate at \(n\) and then the maximum up to \(N\). This also proves the simultaneous assertions \(\mathcal R_\lambda\) for every \(\lambda>1\), since \(g(y)\ge(1+y)^{-2}\) and \(1+\log\log(e^e+n)\) grows more slowly than every positive power of \(\log(e+n)\).

For the profile associated to (BG5), \(g(y(n))\ge b_n^{-2}\) for each index in the budget. Since \(b_n\ge1\),
\[
              C_n(A)\le C b_n\le C \sqrt{I_N}\,B_n
                         \qquad (2\le n\le N).
\]
This proves the upper bound of (BG6). For \(N=\infty,\ I_\infty<\infty\), use the enlarged \(f_1\) in §3. Then \(b_n\to\infty\) and \(g(y(n))b_n^2\to\infty\), so (BG24) gives \(C_n(A)=o(b_n)=o(B_n)\). This completes the three-way equivalence.

## 8. How much divergence remains

For nondecreasing budgets the series test is equivalently
\[
       \int_{y(2)}^\infty
              \frac{dy}{B_{\max(2,\lfloor\exp(\exp y)-e^e\rfloor)}^2}
                            <\infty .                            \tag{BG25}
\]
Indeed the lengths of the dyadic \(y\)-intervals are comparable to \(1/j\) and monotonicity bounds the integrand by its two endpoint levels. For arbitrary budgets use their tail infima. In particular, with \(y=y(N)\) and estimates understood at large \(N\),

* \(C_N=O(\sqrt{y\log y})\) is impossible on a single unequal material satisfying (BG2).
* For each \(\epsilon>0\), \(C_N=o(\sqrt{y\log y\,(\log\log y)^{1+\epsilon}})\) is attainable on one material, with every extra constraint of §1. Replacing \(1+\epsilon\) by \(1\) makes even the corresponding big-\(O\) bound impossible.

These follow by elementary successive logarithmic substitutions in (BG25). Thus there is no last distinguished iterated logarithm.

There is also no specified extra factor tending to infinity that can be inserted as a universal eventual lower bound in (BG7). Given any \(\omega_N\to\infty\), choose increasing \(N_i\) with \(y_i=y(N_i)\to\infty\) and \(\omega_{N_i}\ge i^2\). On \(N_{i-1}<n\le N_i\) prescribe \(B_n=i\sqrt{y_i}\), starting with \(N_0=1\). This is nondecreasing, and the integral contribution of each interval is at most \(C/i^2\). The single material obtained from condition 3 has
\[
           C_{N_i}(A)=o\big(\sqrt{y_i}\,\omega_{N_i}\big).
\]
The material here may depend on the chosen sequence \(\omega\).

For a check on the distinction between (BG7) and the full criterion, \(B_N=\sqrt{y(N)\log(e+y(N))}\) already grows strictly faster than \(\sqrt{y(N)}\) in ratio, yet it fails (BG25). For a check on nonmonotone data, arbitrarily large isolated budgets do not release the lower-order constraints in all subsequent maxima. The tail infimum in (BG5) is forced by the definition (BG1).

The implication under divergence in (BG3) uses the actual unbounded exterior and its outgoing difference. The constructions on the convergent side keep strict nonmatching readings. These results test the one-point regularity cost of imposing the real mirror jet. They do not produce equal far fields for two different legal materials or exclude a match with all its independent obstructions absent.

**sp11-joint**

# Simultaneous positive angular mass at the full sequence of Taylor budgets

This is an alternative schedule in the result (BG6) of **sp11-budget**. Replace the arbitrary lists of (BG4) with the common rounded lists (Z1) of **direct-joint**, using the length scales and the single global start chosen below. Then (BG3)–(BG7), including the one-material little-\(o\) assertion, hold with the new family. Every pair of (Z1) has both real endpoints exactly zero. **No subsequent finite deletions in individual directions are needed for this schedule.** In particular the limiting angular weight is the strictly positive number in (Z2). The assertion does not impose an additional arbitrary list on top of (Z1).

The issue is that from the uniform profile estimates (BG12)–(BG14) one cannot infer \(\sup_{\rm profiles}|H_{\rm an}'(Z)|=o(1)\) at large \(Z\). We keep the full term through the sixth derivative in the leading coefficient and dominate its bounded radial contribution by a fixed linear exponent. The norm of the Green tests and the threshold for the Helmholtz absorption must be uniform before the small physical length scales are chosen.

## 1. The uniform profile input and order of constants

Use §§2–4 of **sp11-budget**, its measured region and weight (BG17), and the strip estimate (D23) as established in §5.1 there. The coefficient \(C_{\rm face}\) in the exponent \(C_{\rm face}\Phi(R)\) is fixed. In the notation of that proof write \(H_{\rm an}\) for (BG12). It has the following estimates, all uniform as the finite horizon, budgets and their normalized profiles vary.
\[
 \begin{gathered}
   |H_{\rm an}(Z)|\le C(1+|Z|),\qquad
   |H_{\rm an}^{(j)}(Z)|\le C_j |Z|^{1-j}\quad (1\le j\le 7)
      \qquad (|\arg Z|\le3\pi/4,\ |Z|\text{ large}),\\
    \Re H_{\rm an}(Z)\ge c\,\Phi(\sqrt{|Z|}),\qquad
     \Re H_{\rm an}'(Z+v)\ge0\quad (v\ge0)
              \qquad(\Re Z\ge-C_b\sqrt{|Z|},\ |Z|\text{ large}).
                                                                    \tag{BJ1}
 \end{gathered}
\]
Here \(C_b\) is any fixed constant needed for the pole geometry (P23) and the bounded contour perturbations. The first line follows from (BG13)–(BG14) and the second from (BG15). On every fixed compact subset of the cut domain there are uniform bounds by the locally normally convergent integral and its derivatives. Take \(C_0\) in (BG12) large enough for the bounded part of (P23). The profiles have \(\Phi(R)\ge R^2/(\ell(R^2)(1+y(R^2))^2)\) and \(\Phi(R)=O(R^2/\ell(R^2))\) from (BG11). These lower and upper bounds both hold uniformly. In particular \(\Phi(R)\) absorbs every fixed multiple of \(R\) at large radius and \(\Phi(R)=o(R^2)\) uniformly.

Keep \(p=16\), the shift \(B>\sqrt2 L+10\) and a fixed \(b_1>0\) in place of the Gaussian \(s\) coefficient called \(b\) in **direct-joint**. For clarity write
\[
     T=t+B,\qquad Z=T^2,\qquad w=s^2,\qquad
     E=\exp[-A Z-b_1 w-K H_{\rm an}(Z)] .                         \tag{BJ2}
\]
Here \(K>0\) is a damping multiplier unrelated to the wave number. First take \(K\) sufficiently large for the two face estimates below. Next choose \(A\) larger than \(b_1+2p^2\pi^2/b_1+1\) and sufficiently large compared with \(K C\) from (BJ1). Finally choose a fixed \(A_*\) sufficiently large compared with \(A,b_1,K C\). No member of this list of constants depends on an individual profile, \(\kappa\), a selected target or a later horizon. We can therefore enlarge the lower bound for the global start \(M_0\) in (Z1) to absorb all subsequent uniform large-radius requirements.

## 2. Weighted face cost in the entire shifted wedge

Keep (Z3), (Z4), (Z5), their functions \(H_*(Z,w)\) and norm \(N_*\), and use \(G=E H_*(Z,w)\). In the ordinary angular average defining \(W_G\), write
\[
   Z=(T+i x\omega_1)^2,\qquad w=(s+i x\omega_2)^2 .
\]
On the real shifted wedge \(T\ge |x|+10\), we have \(\Re Z\ge x^2\omega_2^2\) and \(T^2\le |Z|\le 2T^2\). By the estimate preceding (Z6),
\[
          -A\Re Z-b_1\Re w+p\pi|\Im w|
                           \le -\Re Z-b_1s^2/2 .
\]
Therefore (BJ1) gives, at sufficiently large \(T\), the additional exponent \(-cK\Phi(T)\), and on bounded \(T\) we have a uniform bound. Write \(R=|(t,x,s)|\). There is a uniform \(C_2\) with
\[
               \Phi(R)\le C_2(1+\Phi(T)+\Phi(|s|)).
\]
Indeed \(R\le C(1+T+|s|)\) and (BG11) gives fixed-scale comparisons. Make \(cK>2 C_2(C_{\rm face}+3)\). The exponent \(-b_1s^2/2\) absorbs \(2 C_2(C_{\rm face}+3)\Phi(|s|)\) up to a uniform additive constant by (BG11), without varying \(b_1\).

On complex coordinate disks of radius \(c'/(1+R)\) the changes of \(Z,w\) are bounded and can be made smaller than \(1/2\). This keeps \(\Re Z\ge-1\) as required by (Z5), and changes the exponent involving \(H_{\rm an}\) by a bounded amount using (BJ1) and compact-set bounds. The angular integrand is holomorphic there. The even harmonic continuation and Cauchy estimates of §2 of **direct-joint**, including the outside \(-\partial_x\), therefore give
\[
        |\partial^\beta W_G|
               \le C_\beta N_*\,e^{-(C_{\rm face}+2)\Phi(R)}
                  \quad\text{on the whole shifted wedge}.        \tag{BJ3}
\]
The fixed powers of \(1+R\) in differentiation are absorbed by one unit of \(\Phi(R)\). Thus the weighted integral on the two faces of \(|W_G|+|\nabla W_G|\) is at most \(C N_*\), uniformly. This proof covers bounded \(T\) with unbounded \(|s|\) and unbounded \(T\) with \(|x|\) close to \(T-\text{constant}\).

For the pole test \(\widetilde W_X\) in §4 of **direct-joint** use in (P21)–(P25), including the normalization, the function
\[
                      A_* Z+K H_{\rm an}(Z).                     \tag{BJ4}
\]
On the deformed contours of (P23), \(|Z|\asymp R^2\) and \(\Re Z\ge-C_b\sqrt{|Z|}\) at large radius, also on the fixed complex neighborhoods there. Thus (BJ1) supplies \(c'K\Phi(R)\) of decay, against a possible \(O(A_*R)\) loss. Take \(K\) at its specified first step large enough also that \(c'K>2(C_{\rm face}+3)\). For every later fixed \(A_*\) the linear loss is absorbed for large radius, uniformly by (BG11). The normalizing integral and its reciprocal have uniform bounds at the chosen constants, by the positive-real estimates of (BJ1) and compact convergence. The horizontal integral (P24) and (BJ1) give the bound of (P25) with the full real part of (BJ4), since the horizontal derivative gains at least \(A_*\) for large initial \(Z\) of (P23). The deformed average gives the decay of (BJ3) at large radius, with a constant independent of \(X,\ |X|\le5\), and with no \(N_*\). Near the bounded part of both faces, the regular term has uniform bounds on the common compact contour domains, and the Newton poles stay a fixed positive distance away. Hence the pole test keeps (P20) with uniform weighted face cost. It is smooth across the wedge edge. This also explains why one can choose \(K\) before \(A_*\), although the radius beyond which these estimates hold may depend on \(A_*\).

## 3. Leading part and radial correction for the joint interpolator

In the notation of (Z7) keep \(E_0=\mathcal B E,\ t=a_m\sqrt w,\ s=\sqrt w,\ R_i=\sqrt n/\gamma_m\). Use \(|w-n|\le c_0 n\) for sufficiently small fixed \(c_0>0\), and all dilated arguments \(t_v=t/v,\ s_v=s/v,\ T_v=t_v+B,\ Z_v=T_v^2\), \(0<v\le1\). The angles of \(T_v^2,s_v^2\) are \(O(c_0)\) and \(|t_v|\asymp R_i/v\), uniformly, since \(c_m\) stays bounded below. Put
\[
           A_{\rm eff}(Z)=A+K H_{\rm an}'(Z).
\]
Choose \(A\) in §1 so that \(|A_{\rm eff}-A|\le A/100\) on these arguments. Through each fixed order \(\ge2\) up to six the derivatives of \(\log E\) are uniformly bounded there. To verify this for the \(H_{\rm an}\) term, the chain rule for derivative order \(j\) has products bounded by \(C_j |Z_v|^{1-h}|T_v|^{2h-j}\) for \(\lceil j/2\rceil\le h\le j\), hence \(O_j(|T_v|^{2-j})\). The two first logarithmic derivatives are \(-2T_v A_{\rm eff}(Z_v)\) and \(-2b_1s_v\). Therefore the expansion in (Z3) gives
\[
 \begin{split}
    (E_0/E)(t_v,s_v)
       &= t_v^5\big(4T_v^2 A_{\rm eff}(Z_v)^2+4 b_1^2 s_v^2\big)^3
                           +O\big((R_i/v)^9\big),\\
     |(E_0/E)(t_v,s_v)|&\asymp(R_i/v)^{11}.                     \tag{BJ5}
 \end{split}
\]
Indeed any term where a second or higher derivative hits \(\log E\) loses at least two powers. In the lower-order terms of (Z3) one has at most \(j-1+j\le9\) powers. The two summands inside the cube have arguments of magnitude less than \(\pi/4\) by the choice of \(A,c_0\), so their real parts add with a uniform lower bound, already of size \(c(R_i/v)^2\) from the first one alone.

Use (BJ5) in (Z8), keeping its actual coefficients for the new \(E\). Their uniform bounds follow by the same power count and their derivatives in the ray variable at \(w=n\) are \(O(1/n)\) by Cauchy on the larger disks. Thus the jet calculation of (Z9) applies without any change in its errors. More explicitly, derivatives hitting \(H_*\) through \(Z\) gain \(R_i^{-2}\) each by Cauchy in \(Z\) on proportional disks and (Z5). Even if a total ray derivative hits \(Z\), it costs at most \(C R_i^2/n\), with one additional \(Z\) derivative. Pure \(w\) derivatives through order seven at the center with \(Z\) held fixed reduce to the interpolated linear polynomial. The undifferentiated term in (Z8) still has coefficient exactly one. Hence the diagonal map again has block \((\mu_i,\nu_i)\mapsto(\mu_i+C_{01}\nu_i,\nu_i)\) with a uniformly bounded inverse. The center errors, the second derivative bound and the errors in passing to the actual negative endpoint and the pair quotient are those of §3 of **direct-joint**, with common constants.

On \(|w-n|\le1/2\) we need the radial estimate in that section. For \(0<v\le1\), the straight segment from \(Z=T^2\) to \(Z_v\) lies in a fixed small sector about the positive real axis, and each point has large modulus. Thus (BJ1) gives
\[
    K|H_{\rm an}(Z_v)-H_{\rm an}(Z)|
          \le CK |Z_v-Z|
          \le C' K R_i^2(v^{-2}-1).
\]
Since \(\Re(Z_v-Z)\ge c R_i^2(v^{-2}-1)\) by \(\Re(t^2)\asymp R_i^2\) and \(B\Re t>0\), it is enough to take \(A>2C'K/c\) in §1 as well. The \(b_1\) term helps. Therefore
\[
 \left|\frac{\mathcal B G(t_v,s_v)}{E_0(t,s)}\right|
       \le C N_* v^{-11}
       \exp[-c'R_i^2(v^{-2}-1)+p\pi|\Im w|/v^2] .                \tag{BJ6}
\]
This only needs the upper bound of (Z5) and its fixed derivatives at the dilated arguments. The last exponent term costs a bounded factor after absorbing half the first decay for large \(M_0\).

The radial integral for the exact frequency thus has norm pointwise at most \(C\kappa^2 R_i^{-4}N_*\) after normalization by \(E_0\), as two powers come from \(L_\rho\) and two from integrating in \(v\). The first ray derivative has the same estimate on the smaller disk by Cauchy. With \(\epsilon=1/8\) the operator errors in the norm of (Z5) are bounded by
\[
    C\sup_{n\ge e^{M_0^2}}
          (n^{-1+\epsilon}+\kappa^3 n^{-1/4+\epsilon}
                                      +\kappa^2 n^{-1}).
\]
For sufficiently large fixed \(M_0\) this is small compared to the common reciprocal bound of the triangular inverse, uniformly for \(0<\kappa\le1\) in (Z1). The full infinite inverse by the Neumann series is bounded uniformly in the profile and these parameters.

## 4. Pole data, thresholds and single physical material

In (P24) with (BJ4), at the dilated sampling points and on unit tangential disks there,
\[
               Z_X=\rho^2/v^2+O(R_i/v+1),\qquad
               \Re(\rho^2)\ge (1-1/n)R_i^2
                                \quad(|w-n|\le1/2).
\]
In particular \(\Re Z_X>0\) and \(\Re H_{\rm an}(Z_X)\ge0\) by the integral (BG12). The trace and the fixed derivatives needed for the pole reading therefore give the bound \(C\exp[-A_*R_i^2/(2v^2)]\) by (P24) and harmonic recursion, absorbing the fixed polynomial costs. On the undilated disk (BJ1), (BJ2), (BJ5) give
\[
                   |E_0(t,s)|^{-1}\le C e^{C_3 R_i^2},
\]
where \(C_3\) is fixed after \(A,b_1,K\) and independent of \(A_*\). Require \(A_*>4(C_3+1)\). Dividing the exact pole value plus its radial integral by \(E_0\) now yields the bound \(Ce^{-cR_i^2}\) on the disk, also for the first ray derivative on the smaller disk. Thus the pole data and normalized pair differences are uniformly bounded in the sequence norm of (Z5). The inverse in §3 produces \(N_*\le C\) and cancels every pole reading at both of the actual endpoints in (Z1). The common Green test \(\widetilde W_X+W_G\) has the same poles and the uniform weighted face bound required for (D23), by §2 above.

Consequently the rest of the proof of **sp11-budget** from §5.3 through §8 applies with this replacement of §5.2. In particular the absorption giving (D20) uses a common constant independent of the later scales, of the budgets, and of any larger global start \(M_0\). The coefficient inverse, moment estimate and true-root bound are unchanged. Choose the common physical parameters as in §7 of **sp11-budget**, with this new bound, and \(\kappa=\delta r\) small enough for (D20) and (Z1). Increase the single \(M_0\) if necessary to place all pairs beyond the prefix and in the fixed central visible cone. This completes the schedule before any individual Hilbert return is solved. All profiles then use the same \(\kappa\), the same \(M_0\) and the same list. Neither the cut-domain radius \(C_0\) nor the large damping multipliers are chosen after learning any individual profile.

With \(n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil\), (Z2) gives
\[
        \lim_{m\to\infty}\sum_{n\ge n_m}
                          j_{(n,m)}^{-\alpha_m/3}
                            =2^{-1/3}\pi\kappa^2>0.
\]
Each separately summed weight is finite. Every one of the true readings above vanishes at the specified two endpoints, while all materials in this family retain the same strict physical arc obstruction. The result is a joint schedule realizing the full budget criterion with positive limiting angular weight. It makes no claim of a divergence of any single-direction sum.


**Exact angular contribution at infinity.** These chapters use the preceding lemmas and replace the high-order joint interpolator in the last existence conclusion. Formula labels are local to chapters.

**sp12-center-v2**

# Exact allocation of the central half-plane atom

Keep the local right-angle geometry and the Taylor costs of **sp11-budget**. Throughout this chapter the physical full real jet (BG2) is zero, and the complete complex far fields differ. The incidence is invariant under \(M\), with coefficient one, and the unbounded common exterior contains the small positive axial cone. We derive the boundary and zero contributions that accompany the atomic inequality proved below in (AC10). The center-value estimate is strict at each fixed finite center. The atom alone can be saturated on an actual material, as proved in **sp12-critical-v2**.

## 1. A bounded normalization with rapid decay up to the two boundary rays

Let \(V=\Re(\eta U_A)\) with the fixed projection, \(e(\theta)=\cos\theta\,e_t+\sin\theta\,e_s\), and write
\[
          f(\theta,\tau)=\partial_x V(P+\tau e(\theta)),\qquad
          \psi(\theta)=\arcsin(\cos\theta/\sqrt2),\qquad
          \alpha(\theta)=\pi/(2\psi(\theta)).
\]
Complex evaluation always means analytic continuation of this real projection. Take \(D_1\) sufficiently large for the local crossing chart. Some finite transverse derivative
\(\partial_s^p\partial_x V(P+\tau e_t)\) is nonzero as a function of small positive \(\tau\), by the Cauchy and outgoing argument of **sp11-budget** §2. Fix the least such \(p\). Near that segment the Taylor expansion in the \(s\) coordinate shows that the angular coefficients below order \(p\) are identically zero, and
\[
      h(z)=\left.\frac{1}{p!}\partial_\theta^p f(\theta,\tau)
                         \right|_{\theta=0,\ \tau=(D_1+\sqrt z)^{-1}}
           =\frac{\tau^p}{p!}\partial_s^p\partial_x V(P+\tau e_t).
                                                                    \tag{AC1}
\]
These equalities hold by continuation as well. In the presence of the strict real outer arc and visibility of the whole positive axial segment, \(p=0\) by real analyticity. We may choose \(D_1\) arbitrarily large so that \(h(0)\ne0\), since the underlying real analytic function on the positive segment is nonzero. Use such a choice. Write \(\lambda_m=\pi/[12(m+1)]\), \(\alpha_m=\alpha(\lambda_m)\) and
\[
    h_m(z)=\lambda_m^{-p} f\left(\lambda_m,
                                    (D_1+z^{1/\alpha_m})^{-1}\right)
                      \qquad (\Re z\ge0).
                                                                    \tag{AC2}
\]
All powers use the principal branch. Then, after dropping finitely many initial \(m\),
\[
 \begin{gathered}
     h_m\longrightarrow h
         \quad\text{locally uniformly on the closed right half-plane},\\
     |h_m(z)|+|h(z)|\le C_q(1+|z|)^{-q}
                      \qquad (\Re z\ge0,\quad q=0,1,2,\ldots).
                                                                    \tag{AC3}
 \end{gathered}
\]
The convergence is holomorphic on a neighborhood of each compact subset of the closed half-plane away from zero, in the sense that a common neighborhood can be used for all sufficiently large \(m\).

Here are details. For \(\tau=\tau_1+i\tau_2=(D_1+z^{1/\alpha_m})^{-1}\) one has
\[
      \tan\psi(\lambda_m)(\tau_1-D_1|\tau|^2)\ge|\tau_2| .
\]
For \(0\le\theta\le\lambda_m\), the real disk centered at \(P+\tau_1 e(\theta)\) with radius \(|\tau_2|\) perpendicular to \(e(\theta)\) has normal coordinate \(a\) at least
\[
        \sin\psi(\theta)\,\tau_1-\cos\psi(\theta)|\tau_2|
                                     \ge c D_1|\tau|^2 .
\]
The points have distance \(O(|\tau|)\) from \(P\). A sufficiently large \(D_1\) thus places the disk with a collar of size \(c'|\tau|^2\) in the actual fluid. This geometry also holds at the central direction with exponent two. The real wave-disk formula of **cost7-rate** §4 gives holomorphy in \(\tau\) locally at each such point. To justify the bounds and the angular division in (AC2), we describe its action on the data.

Write \(F=\partial_x V\), \(e^\perp(\theta)=-\sin\theta\,e_t+\cos\theta\,e_s\), and \(Y_0=P+\tau_1 e(\theta)\). For a fixed wave number \(k\) the evaluation is
\[
  \partial_{\tau_2}\!\left[\tau_2
    \operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
           F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta)))\right]
  + i\tau_2\operatorname{avg}_{\omega\in S^2} e^{k\tau_2\omega_3}
        \partial_{e(\theta)}F(Y_0+\tau_2(\omega_1 e_x+\omega_2 e^\perp(\theta))).
                                                                    \tag{AC4}
\]
In the first term \(\tau_1\) is fixed. This is the three-dimensional wave formula with an extra spatial coordinate having exponential factor \(e^{kv}\), for the two transverse coordinates and the extra coordinate. The two initial data are \(F\) and \(i\partial_{e(\theta)}F\). The Helmholtz equation gives the Cauchy–Riemann identity by wave uniqueness, or equivalently by real analyticity on the disk and continuation from \(\tau_2=0\). Interior analyticity gives holomorphic dependence locally also on the angular parameter. Finite compact families of disks with positive clearance permit a common neighborhood by the same formula and interior analytic estimates. For a compact set of \(z\)'s away from zero and infinity the formula therefore continues locally through the finite boundary, uniformly for small real \(\theta\) and exponents near two.

Every Taylor polynomial of \(F\) at \(P\) is odd in \(x\). Indeed (BG2) kills its \(x^0\) coefficients, and successive even derivatives in \(x\) follow by applying \(-(\partial_t^2+\partial_s^2+k^2)\) to the preceding ones. Replacing \(F\) by such a polynomial gives zero in (AC4) by symmetry of \(\omega_1\), including in the derivative term since \(e(\theta)\) has zero \(x\)-component. The identity holds throughout the angle range, so it also holds after any fixed number of angular derivatives with \(\tau\) fixed. For a prescribed power \(|\tau|^b\), subtract a Taylor polynomial of sufficiently high fixed order. The remaining real values and their finitely many differentiated data in (AC4) are \(O_b(|\tau|^b)\), using smoothness to the boundary and a smooth extension for Taylor remainder estimates. Angular derivatives of the moving points and unit vectors are bounded, and (AC4) has no inverse powers of the collar width. This proves the same rapid decay for each fixed angular derivative, uniformly for \(0\le\theta\le\lambda_m\).

Apply Taylor's formula in \(\theta\) at each fixed \(\tau\) of (AC2). Lower angular data vanish by continuation of their axial identities. The estimates through order \(p\) supply the uniform bound after division by \(\lambda_m^p\), with \(\alpha_m\le\alpha_0<3\). The next derivative gives local convergence to (AC1) as \(\tau\to(D_1+\sqrt z)^{-1}\) at each fixed \(z\), uniformly on compacta. Near \(z=0\) use interior analyticity at the real point \(\tau=1/D_1\) and the uniform continuity of the principal powers on the closed half-disk. This proves (AC3). In particular the \(h_m\) are nonzero functions for all sufficiently large \(m\) and uniformly bounded away from zero near \(z=0\).

## 2. A center identity and the exact amount available to the escaping zeros

For \(g=h\) or \(h_m\), choose \(M\ge\|g\|_\infty>0\) on the right half-plane. Write \(\mathcal Z_g\) for its interior zeros with multiplicities,
\[
  L_g(v)=-\log|g(iv)/M|,\qquad
  G(q,\zeta)=\log\left|\frac{q+\bar\zeta}{q-\zeta}\right|
                    \qquad(q>0).
\]
Let \(b(g)\) be its singular inner coefficient at infinity in the right half-plane, defined precisely below. Thus \(b(h)=b_p\) refers to the central angular coefficient of order \(p\), and \(b(h_m)\) refers to the **individual oblique function** (AC2). This distinction matters. For every \(q>0\) with \(g(q)\ne0\) we have the exact formula
\[
  -\log|g(q)/M|
     = q b(g)
       +\sum_{\zeta\in\mathcal Z_g}G(q,\zeta)
       +\frac1\pi\int_{\mathbb R}\frac{q L_g(v)}{q^2+v^2}\,dv .
                                                                    \tag{AC5}
\]
Here is a proof and the precise normalization. Map the half-plane to the disk by \(\xi=(z-q)/(z+q)\). In these coordinates the zeros \(\xi_j\) are nonzero and Jensen's formula at radius \(r<1\) gives
\(\sum_{|\xi_j|<r}\log(r/|\xi_j|)\le-\log|g(q)/M|\).
Equivalently, factor out the zeros inside that circle and apply the mean value identity for the remaining harmonic logarithm. Let \(r\uparrow1\), obtaining \(\sum_j(1-|\xi_j|)<\infty\), or \(\sum_{\zeta\in\mathcal Z_g}\Re\zeta/(1+|\zeta|^2)<\infty\) by the disk map. Divide \(g/M\) by any finite product of the factors \((\xi-\xi_j)/(1-\overline{\xi_j}\xi)\). The quotient is bounded by one by applying the maximum principle at circles tending to the boundary where the product modulus tends uniformly to one. Thus the finite sums of the Green terms are dominated by \(-\log|g/M|\). Their limit is locally normally convergent away from the zeros by Blaschke summability and the Green formula, since for large \(|\zeta|\) on compact sets the summand is \(O(\Re\zeta/|\zeta|^2)\), and the zeros here are locally finite up to the finite boundary. The latter follows from continuation and nonvanishing near zero. The singularity at each interior zero cancels after subtraction. The remainder is nonnegative harmonic on the whole disk.

For that remainder take the boundary densities equal to its values on circles of radii tending to one, against normalized angular measure. The total mass is the value at the center. A weakly convergent subsequence of these finite measures yields its Poisson representation by the ordinary circle formula and uniform kernel convergence at each interior point. The atom at \(\xi=1\) contributes \(b(g)\Re z\), with \(b(g)\) equal to that mass divided by \(q\), since \((1-|\xi|^2)/|1-\xi|^2=\Re z/q\). At other boundary points the disk Poisson kernel times normalized angular measure in the parameter \(iv\) equals \(\Re z\,dv/(\pi|z-iv|^2)\), directly by the disk map.

On each compact boundary interval where \(g\) has no zeros, the remainder is bounded near the interval by \(-\log|g/M|\). It has boundary values \(L_g\) there, since the Green sum tends to zero locally uniformly. Indeed the zeros avoid a neighborhood of such an interval, and the terms for large \(|\zeta|\) are bounded there by \(C\Re z\, \Re\zeta/|\zeta|^2\) for the interior argument \(z\) approaching the interval. Use Blaschke summability and the finitely many remaining terms. At zero the same proof applies by continuity and nonvanishing. Thus the representing measure on these intervals has precisely the indicated density, by taking the weak limit of the positive harmonic boundary values on smaller concentric disks in the disk model. The remaining finite boundary points are isolated zeros, at most countably many, admitting a local logarithmic bound on the radial growth of the positive harmonic remainder by (AC3) and local factorization. No such point can carry an atom, which would give inverse-distance growth. This proves (AC5), including integrability of \(L_g/(1+v^2)\). There is no unaccounted finite-boundary singular measure.

The coefficient is intrinsic. For \(S\to\infty\),
\[
   \int_1^2\left|-\frac{\log|g(Su)|}{S}-b(g)u\right|\,du
                                            \longrightarrow0 .   \tag{AC5a}
\]
Indeed the uniform bound
\[
       S^{-1}\int_1^2 G(Su,\zeta)\,du
                  \le C\frac{\Re\zeta}{S^2+|\zeta|^2}
\]
follows by scaling to \(\zeta/S=\sigma\). The kernel is \(\frac12\log(1+4u\Re\sigma/|u-\sigma|^2)\). Outside a fixed neighborhood of \([1,2]\) bound the logarithm by its increment. Near the interval use uniform integrability of translated real logarithmic singularities, since \(\Re\sigma/(1+|\sigma|^2)\) is bounded below there. The scaled boundary integral in (AC5) costs at most \(C\int L_g(v)/(S^2+v^2)\,dv\). Both bounds tend to zero after summation or integration by dominated convergence, proving (AC5a). This characterization is invariant under nonzero constant factors and multiplication or division by a fixed power of \(1+z\) when using a bounded normalization. Changing \(D_1\) in an angular coefficient also preserves its atom. At positive large \(Su\) the two arguments correspond by \(Su\mapsto(\sqrt{Su}+\Delta)^2\), with \(\Delta\) the fixed difference of shifts. After dividing by \(S\) this real change tends in \(C^1([1,2])\) to the identity. Apply (AC5a) also on \([1/2,1]\) and \([2,4]\) by fixed rescalings. The same statement for (AC2) at a fixed \(m\) uses \(Su\mapsto((Su)^{1/\alpha_m}+\Delta)^{\alpha_m}\). All assertions remain valid for a zero of finite order at \(z=0\) in the local power variable \(z^{1/\alpha_m}\) or \(\sqrt z\), in which case its growth in the logarithmic representation excludes a boundary atom there.

Fix \(q>0\) with \(h(q)\ne0\), so \(h_m(q)\ne0\) eventually. Use a common \(M\) for (AC5) given by (AC3). Then
\[
 \lim_{R\to\infty}\limsup_{m\to\infty}
 \left|\,b(h)-b(h_m)
       -2\!\!\sum_{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R}
                                     \Re(1/\zeta)
       -\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\,\right|=0.
                                                                    \tag{AC6}
\]
One may first take \(R\) avoiding the moduli of zeros of \(h\) on the closed half-plane. On each such compact half-disk the sum of the Green terms for \(h_m\) converges to the central sum there. In fact (AC3) and local factorization or Rouché's theorem give convergence of zeros about each interior zero, and zeros converging to boundary zeros contribute vanishing Green terms with bounded multiplicity. There are no additional zeros on the remaining compact set. Also \(L_{h_m}\to L_h\) in \(L^1([-R,R])\). Near a boundary zero factor off all the finitely many approaching complex zeros, including those just outside the half-plane, using the common continuation in (AC3). The remaining analytic factors converge and stay bounded away from zero on a smaller disk. For an approaching zero \(\zeta_m\), the positive logarithmic singularity in \(-\log|iv-\zeta_m|\) is bounded above by \(\log^+(1/|v-\Im\zeta_m|)\), whose integral on any interval of length \(\epsilon\) is \(O(\epsilon(1+|\log\epsilon|))\) uniformly. This proves the asserted convergence, including the integrals with the Poisson kernel.

For \(|\zeta|>R>2q\),
\[
       q^{-1}G(q,\zeta)
             =2\Re(1/\zeta)\big(1+O(q^2/R^2)\big).
\]
This follows from the real inverse hyperbolic tangent at \(2q\Re\zeta/(|\zeta|^2+q^2)\). Likewise \(1/(q^2+v^2)=v^{-2}(1+O(q^2/R^2))\) for \(|v|>R\). The left side of (AC5) stays bounded for \(g=h_m\). Thus after division by \(q\) both approximations introduce \(O_q(R^{-2})\) absolute error in the sum. Pass first in \(m\) on the compact parts of (AC5) and then in \(R\), using (AC5) for \(h\). This proves (AC6). Monotonicity of the tail sums in \(R\) fills the excluded radii by squeezing.

Let a collection of real zeros with multiplicity be chosen in the scheduled intervals \(\tau=(D+(2j+v)^{1/3})^{-1},\ 0\le v\le1\) of the true real reading \(f(\lambda_m,\tau)\), and let
\[
             W_m^\#=\sum_j k_{mj} j^{-\alpha_m/3}
\]
with one count per chosen zero, repetitions allowed only up to multiplicity. In particular two distinct vanishing endpoints count twice. For those zeros the transformed argument is
\[
     \zeta=(D-D_1+(2j+v)^{1/3})^{\alpha_m},\quad 0\le v\le1,
       \qquad j=2^m(2l-1),\quad l\ge1 .
\]
They all go to infinity uniformly as \(m\to\infty\), and
\[
     2/\zeta
       =2^{1-\alpha_m/3}\big(1+O(2^{-m/3})\big)j^{-\alpha_m/3}.
\]
By (AC5) their total reciprocal sum is uniformly bounded, so \(W_m^\#\) is bounded as well for all large \(m\). Denote the remaining multiset of interior zeros by \(\mathcal Z_m^{\rm rem}\). We obtain
\[
 \begin{split}
  b(h)={}& 2^{1/3} W_m^\# + b(h_m)
            +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                                \Re(1/\zeta)\\
         &\hspace{14mm}+\frac1\pi\int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv
                         +o_{R,m}(1),                            \tag{AC7}
 \end{split}
\]
where the absolute error tends to zero in the order of limits in (AC6). In particular
\[
       \limsup_{m\to\infty}\big(2^{1/3}W_m^\#+ b(h_m)\big)\le b(h).
                                                                    \tag{AC8}
\]
This refines the estimate by the first nonzero coefficient. For the bound by the infimum over **all** angular coefficients see (AC10) below. In (AC7) every remaining term after the selected mass is nonnegative up to the specified vanishing error. It follows that if \(2^{1/3}W_m^\#\to b(h)\), then
\[
 \begin{split}
      b(h_m)&\to0,\\
      \lim_{R\to\infty}\limsup_m
          \sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>R}
                                           \Re(1/\zeta)&=0,\\
      \lim_{R\to\infty}\limsup_m
              \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv&=0 .
 \end{split}                                                       \tag{AC9}
\]
Conversely these three conditions imply that saturation. A subsequential saturation has the same consequences along the subsequence. The last condition and the compact \(L^1\) convergence prove convergence in \(L^1(dv/(1+v^2))\) of the logarithmic boundary costs. The second condition controls all extra interior zeros, real or complex, with the indicated Green weight. In particular no other disjoint escaping real list can have positive limiting reciprocal mass on a saturated subsequence.

## 3. The exact amount available beyond the logarithmic scale

The infimum over all angular coefficients has a corresponding exact accounting. Use
\[
  h^{[k]}(w)=
     \left.\frac1{k!}\partial_\theta^k
             f(\theta,(D_1+\sqrt w)^{-1})\right|_{\theta=0},
 \quad b_k=b(h^{[k]}),\quad b_*=\inf_k b_k,\quad S_m=\log(m+1),
\]
where an identically zero function has coefficient \(+\infty\). Thus \(h^{[p]}=h\), and \(0\le b_*\le b_p<\infty\). The superscript here is an angular Taylor index. We will show
\[
 \begin{split}
 b_*={}& 2^{1/3}W_m^\# + b(h_m)
       +2\!\!\sum_{\zeta\in\mathcal Z_m^{\rm rem},\ |\zeta|>L S_m}
                                    \Re(1/\zeta)\\
       &+\frac1\pi\int_{|v|>L S_m}\frac{L_{h_m}(v)}{v^2}\,dv
                              +o_{L,m}(1),                         \tag{AC10}
 \end{split}
\]
where \(\lim_{L\to\infty}\limsup_{m\to\infty}|o_{L,m}(1)|=0\). This strengthens (AC8). It allows all the individual oblique atoms, and the additional escaping complex zeros and boundary costs, to be charged against the same infimum.

### 3.1. Logarithmic limit in the half-plane

For \(z\) in the open right half-plane put
\[
       \Theta_m(z)=-S_m^{-1}\log |h_m(S_m z)/M|,
 \qquad
       \Theta(z)=\min_{k\ge p}\{k-p+b_k\Re z\}.
\]
Ignore identically zero coefficients in taking the minimum. We claim
\[
                   \Theta_m\longrightarrow\Theta
                         \quad\text{in }L^1_{\rm loc}.             \tag{AC11}
\]

First, on each compact subregion \(K\) of the open right half-plane the \(\Theta_m\) have uniformly bounded \(L^2\) norms. For complex \(z\) use (AC5) with \(G(z,\zeta)=\log|(z+\bar\zeta)/(z-\zeta)|\), atomic part \(b(g)\Re z\) and kernel \(\Re z/|z-iv|^2\). This is the same harmonic representation. For any \(S\ge1\),
\[
 \begin{split}
  \|S^{-1}G(Sz,\zeta)\|_{L^2(K)}
      &\le C_K\frac{\Re\zeta}{S^2+|\zeta|^2},\\
  \left\|S^{-1}\frac{\Re(Sz)}{|Sz-iv|^2}\right\|_{L^2(K)}
      &\le \frac{C_K}{S^2+v^2}.
 \end{split}                                                       \tag{AC12}
\]
For the first bound scale to \(\sigma=\zeta/S\) and use \(G(z,\sigma)=\frac12\log(1+4\Re z\Re\sigma/|z-\sigma|^2)\). Away from a fixed neighborhood of \(K\) the direct upper bound by the fraction suffices. Near \(K\), \(\Re\sigma/(1+|\sigma|^2)\) is bounded below and the logarithmic singularities have uniformly bounded \(L^2\) integrals by translation. The second bound is immediate from the positive distance of \(K\) from the boundary. At the fixed center \(q\) in §2, (AC5) bounds all the atoms and the total masses
\[
       \sum_{\zeta\in\mathcal Z_{h_m}}\frac{\Re\zeta}{1+|\zeta|^2}
                   +\int_{\mathbb R}\frac{L_{h_m}(v)}{1+v^2}\,dv
                          \le C .
\]
For the zero sum use \(G(q,\zeta)\ge 2q\Re\zeta/(q^2+|\zeta|^2)\). Applying (AC12) proves the uniform \(L^2\) bound.

For each **fixed** nonzero \(h^{[k]}\), the same estimates and dominated convergence give
\[
        -S^{-1}\log|h^{[k]}(Sz)|\ \longrightarrow\
                              b_k\Re z \quad\text{in }L^2(K).    \tag{AC13}
\]
These fixed angular derivatives are bounded by (AC4) at \(\theta=0\), and have analytic continuation across every finite nonzero boundary point. At zero each is analytic in \(\sqrt z\) and a possible zero there has only finite order in that variable. Its logarithmic growth in the representation cannot support a boundary atom. Thus the proof of (AC5) and (AC12) applies. The constants for (AC13) may depend on \(k\).

To link (AC13) to (AC2), put \(w=(S_m z)^{2/\alpha_m}\). The map \(z\mapsto w/S_m\) tends to the identity with its first derivatives on \(K\), since \(\alpha_m-2=O((m+1)^{-2})\). It is univalent with Jacobian bounded below there for large \(m\) and has image in a fixed compact subregion of the right half-plane. Thus (AC13) holds for these substituted arguments in \(L^2(K)\). Taylor expansion in the real angle at fixed \(\tau=(D_1+\sqrt w)^{-1}\), using (AC4) to bound every fixed angular derivative uniformly as in (AC3), gives for each fixed integer \(P>p\)
\[
        h_m(S_m z)
          =\sum_{p\le k<P}\lambda_m^{k-p}h^{[k]}(w)
                         +O_{P,K}(\lambda_m^{P-p}).
\]
The negative logarithm of the modulus of each nonzero summand divided by \(S_m\) tends in measure to \(k-p+b_k\Re z\), since \(-\log\lambda_m=S_m+O(1)\). Take \(P-p>1+\sup_K b_p\Re z\). For all points other than finitely many vertical lines of equality between distinct affine expressions, the limiting minimum is unique. On any subsequence pass to a further subsequence with pointwise almost everywhere convergence for all these finitely many terms. At every point of unique minimum with this convergence the largest term in modulus dominates the others and the remainder exponentially. Thus \(\Theta_m\to\Theta\) in measure. The uniform \(L^2\) bounds prove (AC11).

### 3.2. Identifying the mass at infinity

On the one-point compactification of the closed right half-plane form the bounded positive measures \(\mu_m\) as follows. Give infinity mass \(b(h_m)\), each zero \(|\zeta|>1\) at its scaled location \(\zeta/S_m\) mass \(2\Re(1/\zeta)\), and push the measure \(L_{h_m}(v)\,dv/(\pi v^2)\) on \(|v|>1\) to \(iv/S_m\). Boundedness is from (AC5). For the interior variable \(z\) set
\[
  \mathcal K(z,\sigma)=
    \begin{cases}
      G(z,\sigma)/(2\Re(1/\sigma)),&\Re\sigma>0,\\
      |\sigma|^2\Re z/|z-\sigma|^2,&\Re\sigma=0,\ \sigma\ne0,\\
      0,&\sigma=0,\\
      \Re z,&\sigma=\infty .
    \end{cases}                                                    \tag{AC14}
\]
As a function of \(\sigma\) integrated against any compactly supported smooth test in \(z\), this is continuous on the compactification. For interior \(\sigma\) use the integrable logarithmic singularity, for finite nonzero imaginary \(\sigma\) the explicit logarithm in (AC12), and for the two ends its expansion or (AC12). The \(L^2(K)\) norm of the kernel is uniformly bounded in \(\sigma\). By (AC5) the functions \(\Theta_m\) agree with \(\int\mathcal K(z,\sigma)d\mu_m(\sigma)\) up to a term tending to zero locally in \(L^2\), since the contributions of unscaled \(|\zeta|\le1,\ |v|\le1\) are \(O_K(S_m^{-2})\) by (AC12).

For any subsequential weak limit \(\mu\), (AC11) gives
\[
                   \Theta(z)=\int\mathcal K(z,\sigma)d\mu(\sigma)
                                \qquad\text{in distributions}.
\]
To find the mass at infinity, average \(\Theta(qz)/q\) against a nonnegative smooth test in a fixed compact interior region, normalized by the integral of \(\Re z\) being one. Use \(\mathcal K(qz,\sigma)/q=\mathcal K(z,\sigma/q)\) for \(q>0\). As \(q\to\infty\) the kernel averages tend to zero for every finite \(\sigma\), and are one for infinity. They are uniformly bounded by (AC12). On the other hand \(\Theta(qz)/q\to b_*\Re z\), bounded above by \(b_p\Re z\), by its defining minimum. Hence every such weak limit has
\[
                  \mu(\{\infty\})=b_* .                           \tag{AC15}
\]
For completeness this implies
\(\lim_{L\to\infty}\limsup_m|\mu_m(\{|\sigma|>L\})-b_*|=0\), with infinity included. For the lower bound take a subsequence minimizing the tail at fixed \(L\) and pass to a weak limit, using the open set \(|\sigma|>L\). For an upper-bound violation take \(L_i\to\infty\) and \(m_i\to\infty\) with tail mass at least \(b_*+\epsilon\). A weak limit then has at least this mass on every fixed closed tail, hence at infinity, a contradiction. Every selected scheduled zero lies on the large tail for each fixed \(L\) and sufficiently large \(m\), since \(j\ge2^m\). Its contribution is exactly the one computed in §2. This proves (AC10).

### 3.3. The zeros forced at the intermediate scale

The concave function \(\Theta\) of \(\Re z\) is piecewise affine, with only finitely many breakpoints on each bounded interval, since the intercepts are distinct nonnegative integers. At every positive breakpoint \(q_l\) let \(\Delta_l>0\) be the drop of its slope. The initial slope is \(b_p\) and the limiting slope is \(b_*\) since \(\Theta(t)/t\to b_*\). In particular \(\sum_l\Delta_l=b_p-b_*\). From (AC11), using \(\Delta\log|z-\zeta|=2\pi\delta_\zeta\), the zero measures satisfy
\[
       \frac1{S_m}\sum_{\zeta\in\mathcal Z_{h_m}}\delta_{\zeta/S_m}
          \ \longrightarrow\
                \frac1{2\pi}\sum_l\Delta_l\,\delta_{\Re z=q_l}\,
                                                    d(\Im z)       \tag{AC16}
\]
on compact subsets of the open right half-plane. Indeed these are \(-\Delta\Theta_m/(2\pi)\) and their distributional limit. Positivity gives local boundedness of the masses by testing with smooth cutoffs, hence convergence also against continuous compactly supported tests. The contribution to the limiting weighted zero mass \(2\Re(1/\zeta)\) from the full line at \(q_l\) is
\[
            \frac{\Delta_l}{2\pi}
                \int_\mathbb R\frac{2q_l}{q_l^2+v^2}\,dv
                    =\Delta_l.
\]
This computation can be used for lower bounds by taking compactly supported tests and then increasing their supports. It still gives the same bound if the real axis is excluded, since the limiting line measures have no atom there. Thus for every fixed \(R>0\),
\[
  \liminf_{m\to\infty}2\!\!\!
       \sum_{\substack{\zeta\in\mathcal Z_{h_m},\ |\zeta|>R\\
                                      \Im\zeta\ne0}}
                                   \Re(1/\zeta)\ge b_p-b_* .       \tag{AC17}
\]
In particular any drop in the minimum costs actual nonreal complex zeros. The proof uses only true continuation inside the half-plane, with no extension of a physical field through its obstacle.

If \(2^{1/3}W_m^\#\to b_*\), use (AC17) to subtract this compulsory cost from (AC7). This gives
\[
   b(h_m)\to0,\qquad
   \lim_{R\to\infty}\limsup_m
       \left(\sum_{\substack{\zeta\in\mathcal Z_m^{\rm rem}\\
                                           \zeta>R\ \mathrm{real}}}
                               \frac1\zeta
              + \int_{|v|>R}\frac{L_{h_m}(v)}{v^2}\,dv\right)=0 .  \tag{AC18}
\]
All terms are nonnegative, and the escaping nonreal mass is exactly \(b_p-b_*\) in the corresponding iterated limits. There can be no additional positive real escaping mass, even on unscheduled intervals. Equation (AC10) gives the more precise statement for all zeros beyond \(L\log(m+1)\). For \(b_p=b_*\) these conclusions reduce to (AC9). They hold along any saturating subsequence as well. In particular, a uniform positive lower bound on the individual oblique singular coefficients, or an extra positive escaped real mass, yields a strict improvement over the selected-weight bound alone.

## 4. Adding the one-point Taylor cost at a fixed center

Take now \(M=\|h\|_\infty\) for (AC5) applied to \(h\). The uniform normalization for the \(h_m\) may be larger. The change of \(M\) is immaterial to all escaping costs, since it adds a constant to a logarithm integrated against \(v^{-2}\) at infinity. For \(C_N=C_N(A)\) as in (BG1), take the good indices
\[
        \mathcal I=\{j\ge j_*:2^j\ge
                              2\lceil B_0 C_{2^j}^{\,8}\rceil\}.
\]
Here \(B_0\) is the cap constant in **cost7-rate** and \(j_*\) can be chosen sufficiently large for the fixed material and \(p\). Write \(V_N\) for the left endpoint of (BG8). The estimate there with transverse derivative \(p\) gives
\[
             L_h(v)\ge c\,2^j\qquad
                   (V_{2^j}\le v\le2V_{2^j},\ j\in\mathcal I).   \tag{AC19}
\]
To see this for the exact supremum normalization, remove the fixed polynomial normalization from (BG8) and insert \(\tau^p/p!\) by (AC1). This costs at most \(C+C\log(1+|v|)\), bounded by \(C'(1+j)\) since \(C_{2^j}\le C 2^{j/8}\) at good indices. It is absorbed by increasing \(j_*\). In a family with common local bounds and strict arc as in (BG6), \(p=0\), the uniform positive lower bound on a compact center segment supplies a uniform lower bound for \(M\), and \(j_*\) is common.

The two parities in (BG8) cover each positive \(v\) at most twice. Thus for \(q\in[1,2]\) with \(h(q)\ne0\), (AC5), (AC10) and (AC19) give the additive bound
\[
 \begin{split}
     &q\,\limsup_m\big[2^{1/3}W_m^\#+b(h_m)\big]
       + q(b_p-b_*)+
          \sum_{\zeta\in\mathcal Z_h}G(q,\zeta)
       +c\,q\sum_{j\in\mathcal I}\frac1{j C_{2^j}^2}\\
     &\hspace{30mm}<-\log\frac{|h(q)|}{\|h\|_\infty}.              \tag{AC20}
 \end{split}
\]
One can replace the limsup by the full quantity \(b_*\) in (AC10) with all remaining tail costs. The constant in (AC20) comes from integrating (AC19) on the positive half of the boundary. On the negative half there is strictly positive unspent boundary integral, because (AC3) makes \(L_h(v)\to+\infty\) as \(v\to-\infty\). This proves strictness independently of the choice of a polynomial denominator. On a family as in (BG6) with uniform fixed-order bounds at the point the strict gap is uniform on \([1,2]\): one finite order in the proof of (AC3) and the common lower bound for \(M\) give \(L_h\ge1\) on a fixed negative interval of positive length. For other fixed \(q>0\), the same argument works with \(q\)-dependent constants or simply with the exact boundary integral (AC5).

In particular a genuine nonzero physical reading cannot spend its whole finite-center value on the atom. The exact scalar optimum over all centers is nevertheless
\[
             \inf_{\substack{q>0\\ h(q)\ne0}}
                     \frac{-\log(|h(q)|/\|h\|_\infty)}{q}
                           = b_p .                               \tag{AC21}
\]
Every finite center gives a strict upper bound for \(b_p\) by (AC5) and the positive boundary term. The reverse approximation follows from (AC5a) on real intervals tending to infinity, choosing a nonzero point with error tending to zero in the normalized logarithm. Formula (AC21) is an infimum for a fixed reading of one material. It must be distinguished from saturation of the atomic bound in (AC10) by actual zeros on different oblique directions. The latter equality is realized in **sp12-critical-v2**.


**sp12-critical-v2**

# Exact attainment of the angular atom bound on one physical material

## 1. Statement and normalization

Use the real projection \(\eta=1\), the physical geometry of **sharp-end**, the rounded pairs (Z1) of **direct-joint** and the critical-order budgets of **sp11-budget**. The construction below uses the uniform profiles of (BG10)–(BG17) and replaces the joint interpolator. It retains all the conclusions of **sp11-joint** for a newly fixed common set of scales and the whole schedule (Z1), including \(m=0\). It adds true readings on a sparse central ray. For each resulting material, with \(b_k\) and \(W_m^\#\) as in **sp12-center-v2**,
\[
        0<b_0=\inf_{k\ge0} b_k
             =2^{1/3}\lim_{m\to\infty} W_m^\#
             =2\pi\kappa^2,\qquad \kappa=\delta r>0 .             \tag{AT1}
\]
Here \(W_m^\#\) counts both scheduled endpoints with weight one each. One obtains the same limit on counting **all** real zeros with multiplicity in all the schedule intervals on these rays. The prefix is fixed in advance. One value of the common start is used in (Z1). There are no further deletions in any direction.

In particular the coefficient of the selected zeros in (AC10) cannot be increased even with the strict arc, a real analytic open exposed side, the physical double eigenvalue and all real mirror jets imposed together. The strict inequality at a fixed finite center in (AC20) is compatible with (AT1). Our construction keeps a nonmatching real arc and a separate reflected-wall failure. No equality of far fields is asserted.

We recall the schedule and all constants needed to handle the small spacings. Put
\[
  \lambda_m=\frac{\pi}{12(m+1)},\quad c_m=\cos\lambda_m,\quad
  \gamma_m=\sin\lambda_m,\quad a_m=\frac{c_m}{\gamma_m},\qquad
  N=\lceil e^{M_0^2}\rceil,\qquad
  I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
\]
The integer \(N\) in this chapter is the angular schedule start, independent of the horizon used in (BG5). For \(i=(n,m)\), \(n\ge N,\ m\in I_n\), the ideal coordinates and the two actual endpoints are
\[
 \begin{split}
    t_i&=a_m\sqrt n,\quad s_i=\sqrt n,\quad R_i=\sqrt n/\gamma_m,
                          \quad w_i=n,\\
    \rho_{iv}&=\kappa[D+(2j_i+v)^{1/3}],\qquad
    w_{iv}=\gamma_m^2\rho_{iv}^2,\quad v=0,1 .
 \end{split}
\]
Here \(D\) is the fixed physical schedule shift. The nearest-index rule and estimate (Z1) give \(w_{i1}>w_{i0}\) and \(|w_{iv}-n|\le C\kappa^3 n^{-1/4}\), uniformly for \(0<\kappa\le1,\ \kappa D\le1\) and sufficiently large \(N\). We add central indices \(i=(\mathrm c,h)\), \(h=1,2,\ldots\), with
\[
                R_i=\rho_h=N2^h,\qquad
            (t_i,s_i)=(\rho_h,0),\qquad w_i=0 .                   \tag{AT2}
\]
They have just one reading each. They are distinct from all oblique nodes. These variables are Kelvin test coordinates. The physical points for radius \(\rho\) and direction \(e\) are \(P+\kappa e/\rho\) in model units at wave number one.

In the harmonic tests keep the notation of (Z3),
\[
 \begin{split}
  W_G(t,x,s)&=-\partial_x[x\,\operatorname{avg}_{S^2}
                             G(t+i x\omega_1,s+i x\omega_2)],\\
  \mathcal B G(t,s)&=\partial_x D_{\rm ang} W_G(t,0,s),\\
  \mathcal B&=t^5(\partial_t^2+\partial_s^2)^3
                  +\sum_{j=1}^5 t^{j-1} B_j(\partial_t,\partial_s).
 \end{split}                                                       \tag{AT3}
\]
Here \(D_{\rm ang}=\Omega(\Omega^2+1)(\Omega^2+4)\), \(\Omega=t\partial_x-x\partial_t\), and the \(B_j\) are homogeneous constant-coefficient operators of order \(j\) or zero, by the harmonic recursion in (Z3). The average will use the deformed contour of (P37). The actual corrected observation before multiplication by \(\rho^3\) is
\[
       \mathcal V_G(t,s)=\mathcal B G(t,s)+
          \int_0^1 L_\rho(v)v^{-3}\mathcal B G(t/v,s/v)\,dv,
                   \qquad \rho=\sqrt{t^2+s^2},                  \tag{AT4}
\]
with \(L_\rho\) of (D7). For general harmonic tests one uses \(\partial_x D_{\rm ang} W(t,0,s)\) in place of \(\mathcal B G\). All actual readings use positive \(\rho\).

## 2. Interpolation of critical type and the full wedge estimate

Fix \(B>\sqrt2 L+10\) for \(L=20\), the common face coefficient \(C_{\rm face}\) of (D23) with (BG17), and set
\[
 \begin{split}
   T&=t+B,\qquad Z=T^2,\qquad w=s^2,\qquad
   A=2\pi,\qquad E(t,s)=\exp[-A(Z+w)-K H_{\rm an}(Z)],\\
   z_i&=(t_i+B)^2,\qquad d(Z)=(1+Z)^{1/4},\qquad d_i=d(z_i),\\
   \Lambda_i(Z)&=\exp[-(d(Z)-d_i)^2],\\
   b_0^{\rm int}(w)&=\left(\frac{\sin\pi w}{\pi w}\right)^2,
   \qquad b_1^{\rm int}(w)=\pi w b_0^{\rm int}(w).
 \end{split}                                                       \tag{AT5}
\]
The superscript distinguishes the two interpolation functions from the angular atoms. The fourth root uses its principal branch. Here \(K\) is a fixed positive multiplier, chosen below, and \(H_{\rm an}\) is (BG12). At each joint index take two real coordinates \(y_{i,0},y_{i,1}\), and at each central index one coordinate \(y_{i,0}\). Use their ordinary unweighted \(\ell^2\) norm on this countable set. Write
\[
     H_y(Z,w)=\sum_{i,l} y_{i,l}\Lambda_i(Z)b_l^{\rm int}(w-w_i),
                     \qquad G=E H_y .                            \tag{AT6}
\]
Only the existing coordinates are summed. All constants will be independent of a later increase of \(N\), of the frequency parameter in the admitted range, and of the normalized profiles of **sp11-budget**.

For \(\Re Z\ge-1/2\) one has
\[
     |H_y(Z,w)|\le C\|y\|_2\log(e+|w|)
                  \exp\big[2\pi|\Im w|+|\Im d(Z)|^2\big].        \tag{AT7}
\]
Indeed the interpolation functions are bounded by
\(C e^{2\pi|\Im w|}/(1+|w|)\). For the oblique part use Cauchy–Schwarz, \(|\Lambda_i(Z)|=\exp[-(\Re d(Z)-d_i)^2+(\Im d(Z))^2]\), and
\[
        \sum_{n\ge N}\frac{|I_n|}{(1+|w-n|)^2}
                              \le C\log^2(e+|w|).
\]
For the sum, split at \(2|w|+2\), using the summable inverse squares near the real part and the tail \(C\log(e+n)/n^2\) above the split. For central indices the numbers \(d_i\asymp\sqrt{\rho_h}\) are separated uniformly, so the sum of the squared real Gaussians is bounded. This proves (AT7), also giving locally normal convergence by applying it to tails of \(y\). The bound with an adjusted constant holds for any fixed number of derivatives in \(w\) and \(Z\) on \(\Re Z\ge0\) at the arguments used below, by Cauchy on fixed small disks. In fact \(|d'|\le C(1+|Z|)^{-3/4}\) there, so the change of \(|\Im d|^2\) is bounded on these disks.

For the shifted wedge \(\mathcal C_L=\{|x|\le t+\sqrt2 L\}\), use the deformed average of (P37) rather than the ordinary circle. For \(x\ge0\), write \((\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)\) with \(0\le h\le1\). Move \(\varphi\) to \(\varphi+i\chi\), where \(\sinh\chi=\sin\varphi\), including the bounded differential factor. The new variables
\[
        T'=T+i xh\cos(\varphi+i\chi),\qquad
        s'=s+i xh\sin(\varphi+i\chi)
\]
satisfy, for \(X=xh\),
\[
     \Re (T')^2-2(\Im s')^2
          =T^2-X^2+2X(T-X)\sin^2\varphi>0,\qquad |T'|\asymp T .
\]
The last comparison uses \(\Re T'=T+X\sin^2\varphi\) and \(X\le T\). Consequently at \(Z=(T')^2,\ w=(s')^2\),
\[
       -2\pi\Re(Z+w)+2\pi|\Im w|
           \le -2\pi\big(|\Re s'|-|\Im s'|\big)^2.               \tag{AT8}
\]
This is the reason the Gaussian coefficient in (AT5) can be exactly \(2\pi\) despite the double cardinal conditions. If \(|s|\) is larger than a sufficiently large constant times \(T\), the right side is at most \(-c s^2\).

The extra factor in (AT7) costs only \(e^{CT}\), because \(|d(Z)|^2=O(T+1)\). At large \(T\) the factor involving \(H_{\rm an}\) gives \(e^{-cK\Phi(T)}\) by (BG15), with \(\Phi\) as in (BG10). At bounded \(T\) use the uniform compact bound. As in (BJ3), choose \(K\) at this step so that the total decay exceeds \((C_{\rm face}+3)\Phi(R)\) in the exponent, up to a uniform additive constant, for \(R=|(t,x,s)|\). For \(|s|\le C T\) use \(\Phi(R)\le C'(1+\Phi(T))\), and otherwise \(-c s^2\) absorbs the weight by (BG11). The bounds also hold on complex coordinate disks of radius \(c'/(1+R)\) at a bounded cost since \(Z,w\) change by \(O(c')\) and \(H_{\rm an}'\) is bounded there by (BG14) or compactness. Taking \(c'\) small ensures \(\Re Z\ge-1/2\).

The contour agrees at small \(x\) with the original average by deformation and periodicity. As in (P37), it gives the harmonic even continuation, using evenness for negative \(x\), across an open neighborhood of the closed wedge. Real data give real functions. Cauchy estimates, including the outside derivative in (AT3), therefore give
\[
         |\partial^\beta W_G|\le C_\beta\|y\|_2
                           e^{-(C_{\rm face}+2)\Phi(R)},\qquad
              \mathcal L(W_G)\le C\|y\|_2,                       \tag{AT9}
\]
where \(\mathcal L\) is the integral on the two faces of the value and gradient with weight \(e^{C_{\rm face}\Phi}\). The absorbed polynomial factors are uniform for fixed \(\beta\). We increase \(K\) at this same step if needed for the pole estimate in §6.


## 3. Static rows including all six derivatives

Let \(E_0=\mathcal B E\) and \(A_{\rm eff}(Z)=A+K H_{\rm an}'(Z)\). Along an oblique row use
\[
                s=\sqrt w,\quad t=a_m\sqrt w,\quad
                Z=(t+B)^2,\quad |w-n|\le2 ,
\]
with the positive-real branch. On the central row use \(s=0,\ t=\rho_h\). The estimates for \(E\) below apply also at \(t_v=t/v,\ s_v=s/v,\ 0<v\le1\), with \(T_v=t_v+B,\ Z_v=T_v^2\) and scale \(R_i/v\). In particular
\[
      (E_0/E)(t_v,s_v)=
           t_v^5\big[4T_v^2 A_{\rm eff}(Z_v)^2+4 A^2s_v^2\big]^3
                   +O((R_i/v)^9),\quad
             |E_0/E|\asymp (R_i/v)^{11}.                         \tag{AT10}
\]
To check the noncancellation without making \(A\) large, observe that on the positive real axis \(H_{\rm an}'(Z)>0\) by (BG12). It is uniformly bounded for large positive \(Z\). On the indicated disks \(|\arg Z_v|\le C/n\) and \(|H_{\rm an}''|\le C/|Z_v|\) by (BG14). Thus the real part of \(A_{\rm eff}\) is at least \(A/2\) and the imaginary part is \(O_K(1/n)\) for large \(N\) uniformly including the dilations. Furthermore \(|t_v|\asymp R_i/v\) and the two squared terms have small arguments. All derivatives of \(\log E\) from order two through six are bounded by (BG14) and the chain rule as in (BJ5). The order-six term with six first logarithmic derivatives gives the displayed main term, and every other term loses at least two powers of the scale. This proves (AT10).

On an oblique row put
\[
    r_i=\frac{A^2 n}
        {(t_i+B)^2 A_{\rm eff}(z_i)^2+A^2 n},
    \qquad
    0\le r_i\le\gamma_m^2\le r_*=\sin^2(\pi/12).
\]
The inequality uses \(A_{\rm eff}(z_i)\ge A\). Put \(r_i=0\) on a central row. With \(D_w=\partial_w\), define
\[
        Q(D_w)=(D_w/(2\pi))^2-2D_w/(2\pi),\qquad
                   M_i(D_w)=(1+r_i Q(D_w))^3 .                  \tag{AT11}
\]
We evaluate the static normalized row \(F_i(w)=\mathcal B G(t,s)/E_0(t,s)\) on the above disk, or the single value \(F_i\) on a central row. For later use set
\[
        D_{ij}=\frac{\exp[-c(d_i-d_j)^2]}{1+|w_i-w_j|},
\]
with a sufficiently small fixed \(c>0\), here indexing the two rows or blocks by \(i,j\). All matrix estimates allow either existing component within each block.

The contribution to \(F_i\) of one coordinate \(y_{j,l}=1\) is
\[
        \Lambda_j(z_i)\,M_i(D_w)b_l^{\rm int}(w-w_j)
                        +O(\epsilon_i D_{ij}),                  \tag{AT12}
\]
where on a central row the displayed term is evaluated at \(w=0\). One may take \(\epsilon_i=n^{-1/2}\) on oblique rows and \(\epsilon_i=R_i^{-1}\) on central ones, for all sufficiently large starts. On oblique rows the error and its first two \(w\)-derivatives satisfy the same bound on \(|w-n|\le1\).

Here is the detailed estimate. On the row disk,
\[
 |Z-z_i|\le C R_i^2/n,\qquad
 |d(Z)-d_i|\le C R_i^{1/2}/n
                 \le C n^{-3/4}\log^{2/5}(e+n),
\]
since \(R_i\le C\sqrt n\log^{4/5}(e+n)\). The corresponding differences are zero on a central row. Thus
\[
 \begin{split}
   |\Lambda_j(Z)-\Lambda_j(z_i)|
       &\le C|d(Z)-d_i|e^{-c(d_i-d_j)^2},\\
   |\partial_Z^a\Lambda_j(Z)|
       &\le C_a R_i^{-3a/2}e^{-c(d_i-d_j)^2}\qquad(0\le a\le6).
 \end{split}
\]
For the second line apply Cauchy on \(Z\)-disks of radius \(c' R_i^{3/2}\), where \(d\) changes by \(O(1)\). For the first line use the derivative of the Gaussian in its scalar argument, absorbing its polynomial factor by reducing \(c\). The functions \(b_l^{\rm int}(w-w_j)\) and their needed derivatives have bound \(C/(1+|w_i-w_j|)\) there.

In a term of (AT3), after removing \(E\), each derivative can cost at most \(C R_i\). If any derivative lands on \(\Lambda_j\), the above estimates give an additional factor \(O(R_i^{-3/2})\) compared to that power count. This includes derivatives of \(Z\), since a differentiation of \(Z\) costs at most \(C R_i\), and its second derivative only a constant. All terms of order \(j'\le5\) in (AT3) cost at most \(C R_i^{2j'-1}D_{ij}\). For the order-six term, keeping the full first-derivative contributions from \(E\) and the first derivatives of \(w=s^2\) on the interpolation functions gives precisely
\[
        t^5\Lambda_j(Z)
          [\,4 T^2 A_{\rm eff}(Z)^2+4w(D_w-A)^2\,]^3
                             b_l^{\rm int}(w-w_j)
\]
after division by \(E\). **In this expression the coefficients are frozen before expanding the cube**, so \(D_w\) acts only on the interpolation function. Differentiating any such coefficient in the actual product rule corresponds to a higher derivative of \(\log E\) or a second derivative of \(w\), losing at least two powers of \(R_i\). Dividing by (AT10) leaves
\[
        \Lambda_j(Z)
          \left(1+\frac{A^2 w}{T^2 A_{\rm eff}(Z)^2+A^2 w}
                                    Q(D_w)\right)^3 b_l^{\rm int}(w-w_j)
\]
up to \(O(R_i^{-3/2}D_{ij})\), with the same frozen-coefficient convention. The scalar fraction differs from \(r_i\) by \(O(1/n)\) on an oblique disk, since its denominator has magnitude comparable to \(R_i^2\), the relative change of \(T^2\) is \(O(1/n)\), and (BG14) bounds the variation of \(H_{\rm an}'\) by \(O(1/n)\). It is zero on the central row. The bounds on \(d(Z)\) finish (AT12). Cauchy on the larger disk supplies the derivative bounds for the entire row error.

Use the following normalized two-component observations of a function \(F_i\) on a joint row:
\[
     \left(F_i(w_{i0}),
          \frac{F_i(w_{i1})-F_i(w_{i0})}{\pi(w_{i1}-w_{i0})}\right).
                                                                    \tag{AT13}
\]
By (AT12), the disk estimates and (Z1), each block is given by the value and \(1/\pi\) times the derivative at \(w=n\) of the leading expression in (AT12), up to \(C n^{-1/4}D_{ij}\) in each entry. Indeed integrate the first derivative between the two real points and use the second derivative estimate. This does not require a uniform positive lower bound on their spacing. The central row is a single observation and has the error of (AT12).

## 4. Norm estimate for the infinite static matrix

### 4.1. Separation in the \(Z\) variable

We show that the matrix in the preceding paragraph differs in \(\ell^2\)-operator norm by \(o(1)\), as \(N\to\infty\), from its leading blocks **within each fixed oblique direction**, together with the identity on central indices. All error entries on oblique rows carry the factor \(C n^{-1/4}\). The leading entries themselves are bounded by \(C D_{ij}\) by (AT11)–(AT12). Here are row and column bounds for these comparisons.

For two oblique rows \(i=(n,m),j=(n',m')\) where
\[
                 |d_i-d_j|>\log(e+n+n')
\]
the Gaussian in \(D_{ij}\) gives \(O_P((e+n+n')^{-P})\) for every fixed \(P\). These parts have vanishing row and column sums after summing the logarithmic multiplicities. On the remaining part, let \(L_n=\log(e+n)\) in this paragraph. Then for a fixed exponent \(C\)
\[
   c n/L_n^C\le n'\le C n L_n^C,\quad
      m'\le C L_n^{4/5},\qquad
       |a_m^2 n-a_{m'}^2 n'|\le C n^{3/4}L_n^C .                \tag{AT14}
\]
For detail, \(d_i\asymp (m+1)^{1/2}n^{1/4}\), since \(a_m=\cot\lambda_m\asymp m+1\). The maximum of \(d_i,d_j\) grows at least like \(\max(n,n')^{1/4}\), hence the near condition makes them comparable. This gives \(\max(n,n')\le C\min(n,n')\log^C(e+\min(n,n'))\) and comparability of the logarithms. Next \(z_i=d_i^4-1\) and \(z_j=d_j^4-1\), so \(|z_i-z_j|\le C n^{3/4} L_n^C\). Subtract the fixed shifts \(B\) in their square roots to obtain (AT14).

If \(m'\ne m\), the derivative of \(\cot(\pi/[12(m+1)])\) as a real function of \(m\ge0\) is bounded below by a positive constant. Thus \(|a_m^2/a_{m'}^2-1|\ge c/L_n^C\), and (AT14) gives \(|n-n'|\ge c n/L_n^C\). For each \(m'\) at most \(C n^{3/4}L_n^C\) integers \(n'\) are eligible by the same inequality. Their total row sum, including all \(m'\ne m\), is therefore at most \(C n^{-1/4}L_n^C=o(1)\). Symmetry gives the same column estimate. For \(m'=m\) the row sum on the near part is at most \(C L_n\) by summation of \((1+|n-n'|)^{-1}\). Hence the errors multiplied by \(n^{-1/4}\) have vanishing row and column sums, using (AT14) also for the column sums.

For an oblique and a central index compare \(d_i\) with \(d_{(\mathrm c,h)}\asymp\sqrt{\rho_h}\). Outside the distance \(\log(e+n+\rho_h)\) use the same rapid decay. Inside it, comparability gives
\[
      c \rho_h^2/\log^C(e+\rho_h)\le n\le C\rho_h^2,\qquad
        |a_m^2 n-\rho_h^2|\le C\rho_h^{3/2}\log^C(e+\rho_h).
\]
Thus each central row meets at most \(C\rho_h^{3/2}\log^C(e+\rho_h)\) oblique indices there, each carrying a factor \(1/(1+n)\). The sum tends uniformly to zero. Conversely, at fixed oblique row there are boundedly many comparable \(\rho_h\) by geometric spacing, and their total is \(O(1/n)\). Off-diagonal central blocks have Gaussian bound \(Ce^{-c\max(\rho_h,\rho_{h'})}\) by that spacing. Their diagonal leading entry is one by (AT5), (AT11) at \(r_i=0\) and (AT12). The diagonal errors tend to zero. The row and column estimates prove the asserted \(o(1)\) norm by the Schur test, or directly by weighted Cauchy–Schwarz for each row and then summing over rows.


### 4.2. The same-direction matrix at exact type

It remains to control, for each fixed direction \(m\), the samples at integral \(w=n\) of
\[
   \sum_{n',l}
       e^{-(d_{(n,m)}-d_{(n',m)})^2}
               y_{(n',m),l}\ M_{(n,m)}(D_w)b_l^{\rm int}(w-n') ,
\]
using the value and the derivative divided by \(\pi\). The part from the constant term one of \(M_i\) is exactly the identity: the two interpolation functions have the prescribed jets at zero and double zeros at all other integers.

We first ignore the Gaussian factor and use all integers as a convolution calculation. For \(j=1,2,3\), the map from two \(\ell^2(\mathbb Z)\) sequences to the value and \(1/\pi\) times the derivative at all integers of
\[
        Q(D_w)^j\sum_{\nu\in\mathbb Z}
              [y_{\nu,0}b_0^{\rm int}(w-\nu)
                    +y_{\nu,1} b_1^{\rm int}(w-\nu)]
\]
has norm at most \(\tfrac32(\sqrt5)^j\). To see this start with finite data and use the Fourier transform \(\widehat g(\xi)=\int g(w)e^{-i\xi w}dw\). The transforms of the two interpolants are \((1-|\xi|/(2\pi))_+\) and \(-\tfrac i2\operatorname{sgn}\xi\) on \((-2\pi,2\pi)\), zero outside. The first identity follows from convolution of rectangles for the squared sinc and the second from multiplication by \(\pi w\), or by weak differentiation of the continuous triangle. Both transforms are integrable, so their values at endpoints do not matter. Inverting at integers folds the two intervals onto \(\xi=2\pi t,\ 0<t<1\) and \(\xi=2\pi(t-1)\). Let \(a,b\) denote the two \(1\)-periodic Fourier polynomials of the input, using the sign \(-2\pi i \nu t\). Before applying the differential operators the two contributions are
\[
          U_+=(1-t)a-\tfrac i2 b,\qquad U_-=ta+\tfrac i2 b .
\]
The symbols for \(Q\) are \(q_+=-t^2-2it\) and \(q_-=-(1-t)^2+2i(1-t)\). The output Fourier polynomials or \(L^2\) functions are
\[
          q_+^j U_+ +q_-^j U_-,\qquad
             2it q_+^j U_+ -2i(1-t) q_-^j U_- .
\]
The two diagonal matrix entries are bounded by \((\sqrt5)^j\), and the off-diagonal ones by \((\sqrt5)^j/2\). Indeed \(|q_+^j|+|q_-^j|\le(\sqrt5)^j(t^j+(1-t)^j)\le(\sqrt5)^j\), and \(2t(1-t)\le1/2\). The maximum row and column sums are at most \(\tfrac32(\sqrt5)^j\). Parseval and density prove the bound, also for compression to the actual integer subset at any fixed \(m\).

Entrywise multiplication of each two-by-two block by \(e^{-(d_i-d_{i'})^2}\) cannot enlarge this norm. In fact the Gaussian is the average of \(e^{iu(d_i-d_{i'})}\) against \(e^{-u^2/4}du/(2\sqrt\pi)\), so on finite vectors this is averaging unitary conjugations of the compressed operator, using the same diagonal phase on both components. The bound extends by density. Multiplying rows by \(\binom3j r_i^j\), summing \(j=1,2,3\) in (AT11) and taking the orthogonal sum of the directions, we conclude that the norm of the departure from identity is at most
\[
              \frac32\big((1+\sqrt5\,r_*)^3-1\big)<0.79.         \tag{AT15}
\]
For instance \(r_*=(2-\sqrt3)/4<0.067,\ \sqrt5<2.237\) suffice. The additional \(o(1)\) of §4.1 is uniform. This estimate retains the whole sixth-order principal polynomial at every direction, including the largest angle. Absolute summation of the same-direction derivative kernels on the full integer line would lose the necessary bound.

## 5. The exact radial correction on the sequence space

On oblique rows define the full normalized function by \(\mathcal V_G/E_0\) on the disk \(|w-n|\le2\). The integral in (AT4) is holomorphic there by the estimates below. On a central row we use its value at \(w=0,\ t=R_i\). The map of interest sends \(y\) to the observations (AT13) of these normalized functions and the single central values.

We claim that the integral part adds \(o(1)\) in norm. In the oblique disks \(\rho=\sqrt w/\gamma_m\), so \(|\rho|\asymp R_i\). For \(0<v\le1\),
\[
     \Re[(Z_v-Z)+(w/v^2-w)]\ge c R_i^2(v^{-2}-1),\qquad
     \Re[H_{\rm an}(Z_v)-H_{\rm an}(Z)]\ge0 .                    \tag{AT16}
\]
The first follows by expanding \(Z_v=(t/v+B)^2\). For the second, if \(v<1\) the argument of
\((v^{-1}-1)[t^2(v^{-1}+1)+2Bt]\) is \(O(1/n)\), as are the arguments on the segment from \(Z\) to \(Z_v\). By (BG13)–(BG14), \(H_{\rm an}'\) on that segment is a positive scalar \(E_{\rm tail}(|Z'|)\) times \(1+O(1/\ell(|Z'|))\), where \(E_{\rm tail}\) is the integral called \(E\) in (BG12). The constants are uniform over the profiles. Thus the derivative in the segment direction has nonnegative real part. The central ray case holds by monotonicity on positive reals.

Using (AT7) and its derivative version, (AT10), (AT16) and the chain rule in (AT3), on the oblique disks we obtain
\[
 \left|\frac{\mathcal B G(t_v,s_v)}{E_0(t,s)}\right|
   \le C\|y\|_2 v^{-11}\log(e+n/v^2)\,
       \exp\left[-cR_i^2(v^{-2}-1)+\frac{2\pi|\Im w|}{v^2}
                                   +\frac{C R_i}{v n^2}\right].  \tag{AT17}
\]
In fact \(|\Im d(Z_v)|\le C(R_i/v)^{1/2}/n\) by the small argument of \(Z_v\). The powers in front come from the \(t^{j-1}\) coefficients and at most six derivatives, each costing at most \(C R_i/v\) by (AT7) and the logarithmic derivatives of \(E\). The two positive terms in the exponent are absorbed after halving the decay coefficient and inserting a bounded factor, since \(|\Im w|\le2\) and \(R_i/n^2=O(1)\). The central ray bound is the same with the logarithmic factor replaced by a constant and the two positive exponent terms absent.

By (D7), \(|L_\rho(v)|\le C\kappa^2R_i^{-2}v^{3/2}\). Integration with \(v^{-3}\) in (AT4) and (AT17) costs at most
\[
           C\kappa^2 R_i^{-4}\log(e+R_i)\|y\|_2
\]
after normalization. Here one uses \(u=v^{-2}-1\) to bound the integral of any fixed power of \(1/v\) times the remaining exponential by \(C R_i^{-2}\), also absorbing \(|\log v|\). This supplies local holomorphic domination and, by Cauchy on the disk of radius one, the same bound on the first derivative for (AT13). The squared bounds are summable with tails tending to zero uniformly because \(R_i\ge\sqrt n\) on joint indices, \(|I_n|\le C\log(e+n)\) and the central radii grow geometrically. Thus the radial part has operator norm \(o(1)\).

Combining (AT15) with the error estimates proves that the entire real map
\[
    \mathcal T:y\ \longmapsto\
       \big\{\,\text{normalized observations of }\mathcal V_G/E_0
                        \text{ on all joint and central rows}\,\big\}
                                                                    \tag{AT18}
\]
is boundedly invertible on the specified \(\ell^2\) space for all sufficiently large starts. For example the norm of its difference from identity is at most \(0.9\) after a fixed increase of the start. At infinite data, the estimates extend by density and (AT7), (AT17) identify the limits with the actual functions and integrals. The inverse is the norm-convergent Neumann series. All bounds are independent of the subsequent physical scales, the selected target, and the profile. In particular the estimate treats the finite earliest angles at their actual size and includes every scaled term of the auxiliary real Helmholtz representation in (D7)–(D9).


## 6. Two Green tests with different tasks

### 6.1. The bound on every finite combination

Use the pole function of (P21) with the exponent in its regularization replaced everywhere by
\[
                   A_* Z+K H_{\rm an}(Z).
\]
The argument in §2 of **sp11-joint** applies. In detail, on (P23) the lower bound \(cK\Phi(R)\) in the real part is needed against at most \(C A_*R\) of loss. Choose \(K\) in §2 of the present chapter large enough to exceed the face coefficient with a fixed margin. For every subsequent fixed \(A_*\), the linear loss is absorbed at large radius by (BG11). The horizontal derivative of the exponent in (P24) has real part at least \(A_*\) for these arguments by (BG15). The branch, compact estimates, normalization and distributional Laplacian are exactly those of (P20)–(P25). Thus the pole test has uniform face cost, including for all \(|X|\le5\) and all profiles.

On the oblique disks of §5 and at central arguments,
\[
       Z_X(t_v,s_v)=\rho^2/v^2+O(R_i/v+1),\qquad
                      \Re(\rho^2)\ge (1-2/n)R_i^2
\]
with the factor \(1\) in place of \(1-2/n\) at the center. In the notation of (P24), \(\Re H_{\rm an}(Z_X)\ge0\) since \(Z_X\) has positive real part for large starts, also on unit tangential disks there. The trace and the harmonic recursion give a bound \(C e^{-A_* R_i^2/(2v^2)}\) for the required fixed derivatives including \(\partial_x D_{\rm ang}\), by absorbing polynomial factors. The reciprocal of \(E_0(t,s)\) is at most \(C\exp(C_3 R_i^2)\) on the undilated disks by (AT10) and (BG14), with \(C_3\) independent of \(A_*\). Fix \(A_*>4(C_3+1)\). The normalized pole reading after the radial integral and the first ray derivative on the smaller disk are \(O(e^{-cR_i^2})\), uniformly. The data in (AT13) and at the central nodes consequently have bounded \(\ell^2\) norm.

Apply (AT18) to their negatives and add \(W_G\) to the pole test. By (AT9) the result has the uniform face bound, it preserves the Laplacian (P20), and at every included node its corrected reading \(q_i\) of (P28) is zero. In this last assertion (AT13) first gives the value at the lower endpoint and the difference quotient, hence it gives both values before undoing division by \(E_0\). The factor \(\rho^3\) is then restored at each node separately. The proof of (D20) from (D23) in **direct-face** applies to the enlarged system. Thus for every finite combination \(Q,Q^\kappa\) of the polynomial, joint and central tests of (D7) we have, with the weight (BG17),
\[
     \sup_{|\xi|\le5}|D_{\rm ang}Q(\xi)|
                              \le C d,\qquad
                       d=\|w_{\rm meas} J Q^\kappa\|_2 .           \tag{AT19}
\]
The smallness bound on \(\kappa\) in the absorption may be fixed before any individual profiles, starts or physical parameters. Concretely (AT9) and the pole bound give a uniform upper bound \(C'\) for the face integral of the corrected pole test, even after the radial correction has been solved. The identity in **direct-face** §2 therefore gives \(4\pi |D_{\rm ang}Q(X)|\le C''(d+\kappa^2 S)\), where \(S\) is the supremum on the left side of (AT19). Absorb \(C''\kappa^2 S\) with this fixed constant. The frequency restriction involves no unknown individual node coefficients. The uniform angular separation from the measured set used in (D7) and (D9) includes the central direction, whose two Kelvin normal coordinates are both \(1/\sqrt2\).

### 6.2. A nonzero central functional with all other readings zero

A second test has **no poles** in the wedge. In (AT18) prescribe zero joint data and the central data
\[
                           \sigma_h=(1+h)^{-1}.
\]
They have bounded \(\ell^2\) norm. The resulting \(W_G\) satisfies (AT9), with zero corrected readings on both actual endpoints in every oblique row, and
\[
            q_{(\mathrm c,h)}(W_G)
                    =\rho_h^3 E_0(\rho_h,0)\,\sigma_h .            \tag{AT20}
\]
For a finite combination in (AT19), denote its central coefficients in (D7) by \(\beta_h\). Green's formula of **direct-face** §2 with this harmonic \(W_G\) gives
\[
         \left|\sum_h\beta_h \rho_h^3 E_0(\rho_h,0)\sigma_h\right|
                              \le C d .                           \tag{AT21}
\]
Indeed the polynomial part of \(D_{\rm ang}Q\) has no sources. The other terms contribute \(4\pi\) times the sum by (P28) and (AT20). The face integral is bounded by \(C d\) by (D23), (AT19) and (AT9). At infinity the test decays faster than every power. As in **direct-face** apply the formula first to the individual dilated static kernels, whose poles lie off both faces. The estimates on the ray and faces justify integrating the resulting identities against \(L_\rho(v)\). There is no Green identity taken across an unresolved ray singularity. In particular (AT21) gives a well-defined functional on the finite **measured vectors** even in the presence of linear dependencies.

## 7. The physical return and saturation on the very same body

To the functional (D24) on this enlarged system add
\[
                \varepsilon_0\sum_h\beta_h
                              \rho_h^3 E_0(\rho_h,0)\sigma_h ,
                   \qquad \varepsilon_0=r^3\delta^2.              \tag{AT22}
\]
Use fixed positive scales \(r,\delta,\ \kappa=\delta r\) as in **direct-return** and **sp11-budget**. The functional in (D24) has its original bound (D26) by (AT19). The added functional has norm at most \(C\varepsilon_0\) by (AT21) and is independent of the analytic input once a profile and scales are fixed. Take the single real Riesz representative on the closed span of all these tests. On polynomial rows and on the oblique rows the new functional is zero apart from (D24). On a central row (D25) cancels the derivative of the analytic field exactly, leaving the prescribed additional value. Thus for \(E_{\rm in}\) denoting the analytic input of **direct-return**, and \(V_{x'}\) the returned potential, the symmetric jet and oblique requirements of (D27) hold, and additionally
\[
 \left.\partial_{Z_x}\big[(E_{\rm in}+V_{x'})(r Z)\big]
                   \right|_{Z=e_t/\rho_h}
                 =\varepsilon_0\rho_h^3 E_0(\rho_h,0)\sigma_h
                                   \qquad(h\ge1).                 \tag{AT23}
\]
Here \(Z\) is the three-dimensional variable in (D25), separate from the scalar square in (AT5). The division by \(E_0\) was used to solve the test interpolation problem only. The recovered physical data in (AT23) are unnormalized.

The order in (AT22) fits the \(O(r^3\delta^2)\) part of (C7), and the norm continuity on the compactifying sequences of **cost9-close** is unchanged by a fixed added functional. As in **sp11-budget** §§5.3–7, the uniform potential estimates, the axis gap, the true graph remainder and the analytic recovery use the same Hilbert input ball and weight. All constants through (AT21) are fixed before the small cubic parameter and finite reference family. Select the scales as there, and increase the global \(N\) if needed to put all the oblique pairs and (AT2) beyond the finite prefix and in the fixed central cone. The dependence of the schedule on the scales is unchanged. The further central points are strictly on the fluid side by the tangent cone. Now fix a profile and apply the same compact physical return of **cost9-close** §7 with (AT22). For the additional central observations the prescribed target is the right side of (AT23). Equivalently the residual is the reading minus this fixed target, and that residual is exactly zero. The low equations and the coupled problem use only the input potential, and no zero value of a central observation enters their proofs. The Riesz bound has only a change of the fixed constant. The incident plane, outgoing equation and all finite controls and independent strict checks remain the same. In particular the proof does not prescribe the pressure of a different field after solving this return.

At the fixed point \(x'=x\) the true physical real component on these points in scaled coordinates is \(\delta^2(E_{\rm in}+V_x)\). Undoing (AT23) gives the exact nonzero physical readings at the center,
\[
       \partial_x\Re U_A(P+\kappa e_t/\rho_h)
             =\frac{\delta}{r}\,\varepsilon_0\rho_h^3
                                       E_0(\rho_h,0)\sigma_h .   \tag{AT24}
\]
For large starts \(E_0(\rho_h,0)\) is positive by (AT10). For each fixed profile,
\(H_{\rm an}(Z)/Z\to0\) on the positive real axis by (BG12) and dominated convergence, since \(W(t)/t\) is integrable on \([C_0,\infty)\). This last limit is needed for one material at a time. No uniform vanishing of \(H_{\rm an}'\) over the profile family was used. By (AT5), (AT10) and (AT24),
\[
       -\log\left|\partial_x\Re U_A(P+\kappa e_t/\rho_h)\right|
                                 =2\pi\rho_h^2+o(\rho_h^2).
\]
The terms \(\log(1+h)\), \(\log\rho_h\) and the linear shift of \(\rho_h\) are all lower order. In the central half-plane of **sp12-center-v2**, take
\(q_h=(\rho_h/\kappa-D_1)^2\) for sufficiently large \(h\). The same physical field has \(p=0\), so the preceding estimate and (AC5) prove
\[
       b_0\le\lim_{h\to\infty}
                \frac{-\log(|h^{[0]}(q_h)|/\|h^{[0]}\|_\infty)}{q_h}
                       =2\pi\kappa^2 .
\]
On the other hand all the oblique pairs of (Z1) vanish at both actual endpoints by the same return. Their weights by (Z2) give
\[
           2^{1/3}\lim_m W_m^\#
                     =2^{1/3}\,2\,(2^{-1/3}\pi\kappa^2)
                     =2\pi\kappa^2
                     \le\inf_k b_k\le b_0 ,
\]
using (AC10). This proves (AT1). Counting any further zeros with multiplicity can only increase the left hand side before taking the limit, and the upper bound for its limsup is unchanged. In fact by (AC9), all additional escaping interior zeros, including nonreal ones, have zero limiting weighted mass, the boundary logarithms converge in the indicated weighted \(L^1\) norm and the individual oblique atoms tend to zero.

Thus the atomic coefficient is attained exactly, while the finite-center boundary cost of (AC20) stays strict. The approach to the center infimum (AC21) occurs along the explicit sequence \(q_h\). The construction also shows why the canonical product weight cannot by itself give a strict contradiction for a nonmatching material at this threshold.


Use AGENTS.md to verify the above proof for the statement.