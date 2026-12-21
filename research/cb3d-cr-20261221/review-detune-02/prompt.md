Run_id: 20261221T125720Z_c78a9be376fe. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Let $\Phi=-\Im\operatorname{tr}V$. Prove the following theorem and the uniform weighted variant Z7, including the actual construction of the chosen exterior in the proof. Only the symmetric-exterior instance of the preceding S construction is needed. Only those parts of preliminary lemmas actually used in this proof are asserted here. All limits in Z1–Z7 are in the ordinary real physical 3D problem.
# Simultaneous approach of the two genuine losses with fixed genus and an unchanged full collar

Work in the physical single-room setting above. Let the closed exposed face be a smooth disk with the seam as its boundary. All exterior data use $p=e^{iz}$ of coefficient one, wave number one, with $e^{ir}/(4\pi r)$ normalization. A matching completion means equality of the complex far fields of the mirror pair in every direction. We claim the following existence theorem.

There is one fixed finite envelope with connected exterior, the indicated circular five-jet, the entire open exposed face analytic without a rotational patch, independent leading pressure directions on arcs, and no logarithm at any order of the true exterior expansion on the whole circle, with these properties.

1. **Every** legal smooth one-room completion of this envelope has different complex far fields for the two materials. There is no restriction on the genus of a proposed replacement, nor a reflection requirement on it beyond the given mirror relation.
2. Nevertheless there is a sequence of legal completions $A_j,B_j=MA_j$ of that same envelope, both complete walls of genus zero, with a fixed positive lower bound on $|A_j\triangle B_j|$. The rooms $Q_j$ agree in a fixed neighborhood of the **entire closed** exposed face, including the smooth join at the seam. In particular the area of the fixed exposed face, a fixed interior ball and the whole right angle are retained. The full Dirichlet levels satisfy
$$
 \lambda_1(Q_j)<1=\lambda_2(Q_j)=\lambda_3(Q_j)<\lambda_4(Q_j)
$$
with the two outside gaps bounded below. For real orthonormal bases $e_{i,j}$ of this exact eigenspace and some $\alpha_j>0$ tending to zero,
$$
        \alpha_j^{-1}\partial_\nu e_{i,j}|_\Sigma\ \longrightarrow\
                 g_i\quad\text{strongly in } L^2(\Sigma),\qquad i=1,2. \tag{Z1}
$$
Here $g_1,g_2$ are the two actual quadratures of the fixed exterior conormal. The projection matrix is invertible for every sufficiently late member, although its size tends to zero.

3. Put $N_j=\mathrm{span}_{\mathbb R}(\partial_\nu e_{1,j},\partial_\nu e_{2,j})|_\Sigma$, and for a fixed positive definite bounded real metric $D_*$ with bounded inverse on $L^2(\Sigma;\mathbb R^2)$ define
$$
            \Psi_j=\inf_{f\in N_j\times N_j}\langle g-f,D_*(g-f)\rangle .
$$
For the **same** fixed bounded symmetric coercive-imaginary-part impedance as in the physical problem above (in particular the four-power choice), we have
$$
 \begin{split}
 &0<\Phi_j\longrightarrow0,\qquad 0<\Psi_j\longrightarrow0,\qquad
                    \Phi_j\le C\Psi_j,\\
 &\|U_{A_j}|_\Sigma\|_{H^{1/2}(\Sigma)}
   +\|F_{A_j}-F_O\|_\infty+\|F_{A_j}-F_{B_j}\|_\infty
                            \le C\sqrt{\Psi_j},\\
 &\inf_{\beta\in\mathbb R}\|\Re(e^{i\beta}U_{A_j})\|_{L^2(Q_j)}
                         \ge c/\alpha_j .                           \tag{Z2}
 \end{split}
$$
In particular a common subsequence realizes discrete simultaneous halvings of both losses.
4. There is a genuine cumulative cost obstruction on this sequence. Given any prescribed $M_j\to\infty$, the members can be chosen so that every ambient diffeomorphic flow carrying a fixed initial reference room to the $j$th room costs at least $M_j$ in time-integrated supremum norm of the spatial velocity derivative, for all sufficiently large $j$. The lower bound applies regardless of whether the intervening rooms are resonant. It is not an impossibility claim about other sequences.

All statements concern the same exterior and its actual pressure. In particular, the first assertion and the last three are compatible. These are not exact counterexamples.

In addition prove the following DT1–DT5 theorem for the **fixed-envelope Z case only**. The separate example U, and all references to U, UC or BF as options, are outside this review. For four-power assertions use the operator and variables of the appended auxiliary setup. Check the actual moving finite bodies, uniform energy statements, initial resonance, every claimed successive decrease, the lower bounds and the existence of a further direction after reaching the three-control minimum. No single trajectory to zero is asserted.
# A fixed level, arbitrarily many paid halvings and a sharp motion scale

## DT1. Physical assertion

We give the argument for either of the following sequences of **finite** anchors. A symbol used below refers to the selected sequence.

* The fixed log-free envelope with the internal reservoir, full isolated doublet and housing obstruction of Z. The envelope is the **same** for all the trajectories here, and it admits no exact matching completion by the housing test.
* The all-jet, analytic open arm and full pressure approximation of U. The envelopes can vary between trajectories. The chamber and the physical experiment at the resonant anchor are the ones in U. This version permits the additional selections in UC and BF when invoked.

At the anchor write $a=\alpha_j\downarrow0$ and $E_1,E_2$ for the real Dirichlet basis before the amplification by $1/a$ (we suppress $j$). Its mass Gram converges to identity. Put $N_k=a^{-1}\partial_\nu E_k$ on the entire exposed face and
$$
      d_j=\bigg(\sum_{k=1}^2\|N_k-g_k\|_2^2\bigg)^{1/2}\to0 .
$$
The two bases and the parameters in the two constructions are not to be identified. Use the impedance of the question with its four powers, keeping a single small positive $\epsilon$ and fixed collar cutoff throughout, or any bounded symmetric impedance prescription with uniform bounds and strictly positive uniform imaginary coercivity, **fixed for each whole trajectory**. These trajectories only move the buried arm. Write
$$
      X_1=\Phi,\qquad X_2=\|U_A|_\Sigma\|_2^2,\qquad
      X_3=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$

There is a fixed $\Phi_*>0$. For every prescribed finite number $n$ and all sufficiently late anchors there is a finite legal starting material at $\Phi=\Phi_*$ and a smooth path of actual materials with **strict decrease of all three $X_l$**, reaching successively
$$
                   \Phi=2^{-k}\Phi_*,\qquad k=1,\ldots,n .
                                                               \tag{DT.1}
$$
Only three fixed, real, smooth reservoir controls in a common safe patch are needed. The starting member and all the levels are on one path for the same actual exterior, unit plane and full Robin prescription. In the symmetric construction take the corresponding symmetric controls. At every point of this descending segment
$$
  X_2\asymp X_3\asymp\Phi,\qquad
   -\dot\Phi\ \ge\ c_m a^{-2}\sqrt\Phi\,
                 \|\dot I\|_{C^m}                              \tag{DT.2}
$$
for every fixed $m$ in the common chart, with constants independent of $j,k$. The movement in level $k$ costs at most $C_m a^2\sqrt{2^{1-k}\Phi_*}$, and the entire length at most $C'_m a^2$. The order of this cost for the first halving, and in fact for each attained halving in the Lipschitz metric, is sharp even among arbitrary bi-Lipschitz room changes fixing the exposed face pointwise: each such change from the corresponding level start to at most half its loss must have
$$
        \|T-\mathrm{Id}\|_{W^{1,\infty}}\ \ge\ c a^2\sqrt{\Phi_{\rm start}} .
                                                               \tag{DT.3}
$$
The graph motion and the inverse and forward maps on the closures can be taken within a uniform multiple of the stated upper costs of identity in Lipschitz norm (the last assertion is about these constructed paths).

More precisely the path from $\Phi_*$ reaches all dyadic levels down to a constant times $d_j^2$. In the full three-dimensional scaled parameter ball below each of the three squared losses is uniformly strictly convex, with a unique local minimum in the ball at parameter distance $O(d_j)$ from the anchor. For some choices in the broader class of fixed impedances, the three minima are not all attained at the same point, as specified in DT6. This assertion about their locations is not required for the four-power choice. Thus the three-parameter mechanism cannot simply be iterated towards a zero if its minimum is positive. We give no global existence inference from (DT.2). The quantifier in (DT.1) is arbitrary finite $n$ **before** the choice of a sufficiently late anchor.

. Proof:
# theorem thm:paid_halvings_minima

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Let $\Phi=-\Im\operatorname{tr}V$. Prove the following theorem and the uniform weighted variant Z7, including the actual construction of the chosen exterior in the proof. Only the symmetric-exterior instance of the preceding S construction is needed. Only those parts of preliminary lemmas actually used in this proof are asserted here. All limits in Z1–Z7 are in the ordinary real physical 3D problem.
# Simultaneous approach of the two genuine losses with fixed genus and an unchanged full collar

Work in the physical single-room setting above. Let the closed exposed face be a smooth disk with the seam as its boundary. All exterior data use $p=e^{iz}$ of coefficient one, wave number one, with $e^{ir}/(4\pi r)$ normalization. A matching completion means equality of the complex far fields of the mirror pair in every direction. We claim the following existence theorem.

There is one fixed finite envelope with connected exterior, the indicated circular five-jet, the entire open exposed face analytic without a rotational patch, independent leading pressure directions on arcs, and no logarithm at any order of the true exterior expansion on the whole circle, with these properties.

1. **Every** legal smooth one-room completion of this envelope has different complex far fields for the two materials. There is no restriction on the genus of a proposed replacement, nor a reflection requirement on it beyond the given mirror relation.
2. Nevertheless there is a sequence of legal completions $A_j,B_j=MA_j$ of that same envelope, both complete walls of genus zero, with a fixed positive lower bound on $|A_j\triangle B_j|$. The rooms $Q_j$ agree in a fixed neighborhood of the **entire closed** exposed face, including the smooth join at the seam. In particular the area of the fixed exposed face, a fixed interior ball and the whole right angle are retained. The full Dirichlet levels satisfy
$$
 \lambda_1(Q_j)<1=\lambda_2(Q_j)=\lambda_3(Q_j)<\lambda_4(Q_j)
$$
with the two outside gaps bounded below. For real orthonormal bases $e_{i,j}$ of this exact eigenspace and some $\alpha_j>0$ tending to zero,
$$
        \alpha_j^{-1}\partial_\nu e_{i,j}|_\Sigma\ \longrightarrow\
                 g_i\quad\text{strongly in } L^2(\Sigma),\qquad i=1,2. \tag{Z1}
$$
Here $g_1,g_2$ are the two actual quadratures of the fixed exterior conormal. The projection matrix is invertible for every sufficiently late member, although its size tends to zero.

3. Put $N_j=\mathrm{span}_{\mathbb R}(\partial_\nu e_{1,j},\partial_\nu e_{2,j})|_\Sigma$, and for a fixed positive definite bounded real metric $D_*$ with bounded inverse on $L^2(\Sigma;\mathbb R^2)$ define
$$
            \Psi_j=\inf_{f\in N_j\times N_j}\langle g-f,D_*(g-f)\rangle .
$$
For the **same** fixed bounded symmetric coercive-imaginary-part impedance as in the physical problem above (in particular the four-power choice), we have
$$
 \begin{split}
 &0<\Phi_j\longrightarrow0,\qquad 0<\Psi_j\longrightarrow0,\qquad
                    \Phi_j\le C\Psi_j,\\
 &\|U_{A_j}|_\Sigma\|_{H^{1/2}(\Sigma)}
   +\|F_{A_j}-F_O\|_\infty+\|F_{A_j}-F_{B_j}\|_\infty
                            \le C\sqrt{\Psi_j},\\
 &\inf_{\beta\in\mathbb R}\|\Re(e^{i\beta}U_{A_j})\|_{L^2(Q_j)}
                         \ge c/\alpha_j .                           \tag{Z2}
 \end{split}
$$
In particular a common subsequence realizes discrete simultaneous halvings of both losses.
4. There is a genuine cumulative cost obstruction on this sequence. Given any prescribed $M_j\to\infty$, the members can be chosen so that every ambient diffeomorphic flow carrying a fixed initial reference room to the $j$th room costs at least $M_j$ in time-integrated supremum norm of the spatial velocity derivative, for all sufficiently large $j$. The lower bound applies regardless of whether the intervening rooms are resonant. It is not an impossibility claim about other sequences.

All statements concern the same exterior and its actual pressure. In particular, the first assertion and the last three are compatible. These are not exact counterexamples.

In addition prove the following DT1–DT5 theorem for the **fixed-envelope Z case only**. The separate example U, and all references to U, UC or BF as options, are outside this review. For four-power assertions use the operator and variables of the appended auxiliary setup. Check the actual moving finite bodies, uniform energy statements, initial resonance, every claimed successive decrease, the lower bounds and the existence of a further direction after reaching the three-control minimum. No single trajectory to zero is asserted.
# A fixed level, arbitrarily many paid halvings and a sharp motion scale

## DT1. Physical assertion

We give the argument for either of the following sequences of **finite** anchors. A symbol used below refers to the selected sequence.

* The fixed log-free envelope with the internal reservoir, full isolated doublet and housing obstruction of Z. The envelope is the **same** for all the trajectories here, and it admits no exact matching completion by the housing test.
* The all-jet, analytic open arm and full pressure approximation of U. The envelopes can vary between trajectories. The chamber and the physical experiment at the resonant anchor are the ones in U. This version permits the additional selections in UC and BF when invoked.

At the anchor write $a=\alpha_j\downarrow0$ and $E_1,E_2$ for the real Dirichlet basis before the amplification by $1/a$ (we suppress $j$). Its mass Gram converges to identity. Put $N_k=a^{-1}\partial_\nu E_k$ on the entire exposed face and
$$
      d_j=\bigg(\sum_{k=1}^2\|N_k-g_k\|_2^2\bigg)^{1/2}\to0 .
$$
The two bases and the parameters in the two constructions are not to be identified. Use the impedance of the question with its four powers, keeping a single small positive $\epsilon$ and fixed collar cutoff throughout, or any bounded symmetric impedance prescription with uniform bounds and strictly positive uniform imaginary coercivity, **fixed for each whole trajectory**. These trajectories only move the buried arm. Write
$$
      X_1=\Phi,\qquad X_2=\|U_A|_\Sigma\|_2^2,\qquad
      X_3=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$

There is a fixed $\Phi_*>0$. For every prescribed finite number $n$ and all sufficiently late anchors there is a finite legal starting material at $\Phi=\Phi_*$ and a smooth path of actual materials with **strict decrease of all three $X_l$**, reaching successively
$$
                   \Phi=2^{-k}\Phi_*,\qquad k=1,\ldots,n .
                                                               \tag{DT.1}
$$
Only three fixed, real, smooth reservoir controls in a common safe patch are needed. The starting member and all the levels are on one path for the same actual exterior, unit plane and full Robin prescription. In the symmetric construction take the corresponding symmetric controls. At every point of this descending segment
$$
  X_2\asymp X_3\asymp\Phi,\qquad
   -\dot\Phi\ \ge\ c_m a^{-2}\sqrt\Phi\,
                 \|\dot I\|_{C^m}                              \tag{DT.2}
$$
for every fixed $m$ in the common chart, with constants independent of $j,k$. The movement in level $k$ costs at most $C_m a^2\sqrt{2^{1-k}\Phi_*}$, and the entire length at most $C'_m a^2$. The order of this cost for the first halving, and in fact for each attained halving in the Lipschitz metric, is sharp even among arbitrary bi-Lipschitz room changes fixing the exposed face pointwise: each such change from the corresponding level start to at most half its loss must have
$$
        \|T-\mathrm{Id}\|_{W^{1,\infty}}\ \ge\ c a^2\sqrt{\Phi_{\rm start}} .
                                                               \tag{DT.3}
$$
The graph motion and the inverse and forward maps on the closures can be taken within a uniform multiple of the stated upper costs of identity in Lipschitz norm (the last assertion is about these constructed paths).

More precisely the path from $\Phi_*$ reaches all dyadic levels down to a constant times $d_j^2$. In the full three-dimensional scaled parameter ball below each of the three squared losses is uniformly strictly convex, with a unique local minimum in the ball at parameter distance $O(d_j)$ from the anchor. For some choices in the broader class of fixed impedances, the three minima are not all attained at the same point, as specified in DT6. This assertion about their locations is not required for the four-power choice. Thus the three-parameter mechanism cannot simply be iterated towards a zero if its minimum is positive. We give no global existence inference from (DT.2). The quantifier in (DT.1) is arbitrary finite $n$ **before** the choice of a sufficiently late anchor.

## proof
# True exterior edge coefficients in the reflected circular geometry

All assertions here concern a single local geometry in the model units $k=1$, $d=e_z$. The exterior of the auxiliary union is denoted by $E$. Its boundary is Dirichlet. Its physical total field $Z$ has incident $e^{iz}$ and outgoing scattered part. The reflection $M$ changes $x$ to $-x$ and preserves $E$ and the incidence. Uniqueness gives $Z\circ M=Z$. Only this symmetry, the field equation, $H^1$ locally up to the boundary and the two Dirichlet traces enter the local expansion. Its free coefficients must be read from the specified physical $Z$.

## Theorem E

Use $z+iy=\rho e^{i\theta}$, $b>0$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Near the entire circle $u=a=0$ suppose
$$
 E=\{a>h(u,\theta),\ u>h(a,\theta)\},
 \qquad h(0,\theta)=h_u(0,\theta)=0.
$$
The two faces are obtained by taking equality in one inequality at a time. Only nonnegative arguments of $h$ on the faces are needed. Use any smooth extension across argument zero when writing the inequalities. Let $h$ be smooth. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad \xi=t+ix=r e^{i\varphi},\qquad
 L(t)=1+(b+t)^{-2}(\partial_\theta^2+1/4).
$$
Use the branch about the positive real axis. The positive-$x$ face is $\xi=e^{i\pi/4}(u-ih(u,\theta))$. On the negative face $\Sigma$ use the reflected expression. In these coordinates
$$
 (\partial_t^2+\partial_x^2+L(t))W=0.                         \tag{E1}
$$
Indeed $\partial_\rho^2+\rho^{-1}\partial_\rho$ conjugates to $\partial_t^2+1/(4\rho^2)$. This retains both circular curvature and all azimuthal modes.

For each integer $N\ge 1$ the actual field admits a finite expansion
$$
 W=\sum_{m=2}^N r^m P_m(\varphi,\theta,\log r)
       +O_{\rm ann}(r^{N+1/2}).                              \tag{E2}
$$
Here $P_m$ is even in $\varphi$, smooth in both angles up to and a little beyond the two limiting sides, polynomial in its last variable and complex valued. The remainder estimate holds for every fixed finite number of applications of $r\partial_r,\partial_\varphi,\partial_\theta$, on the true closed sector at positive radii, uniformly around the circle. The only possible new free amplitudes are one complex smooth periodic function at each
$$
 m=2,6,10,\ldots.
$$
Given all lower orders, the freedom at $m$ adds $c_m(\theta) r^m\cos(m\varphi)$ locally. Fix the other terms at such $m$ by setting their coefficient at $\varphi=0$, log degree zero, equal to zero. This is a normalization of local particular solutions. The physical choice of $c_m$ is unique.

Until the first nonzero obstruction all terms can be taken as ordinary homogeneous polynomials in $(t,x)$. The following algorithm includes the order of the first obstruction. Write $D_l$ for the known polynomial at degree $l$, with $D_0=D_1=0$. Set $L_j=[t^j]L(t)$. Form the unique even polynomial $D_m^*$ of degree $m$, zero at $x=0$, satisfying
$$
 \Delta_{t,x}D_m^*=-\sum_{j+l=m-2}t^j L_j D_l .              \tag{E3}
$$
Use the accumulated trace
$$
 T_m=[u^m]\left(D_m^*+\sum_{l<m}D_l\right)
       \bigg|_{(t,x)=((u+h)/\sqrt2,(u-h)/\sqrt2)}.           \tag{E4}
$$
For $\cos(m\pi/4)\ne0$ set $D_m=D_m^*-(T_m/\cos(m\pi/4))\Re(\xi^m)$. Here $\Re$ acts on the indicated monomial alone. For $m=2\bmod 4$ set $D_m=D_m^*+c_m\Re(\xi^m)$ and include the additional term
$$
 \frac{4T_m}{\pi\sin(m\pi/4)}
 r^m\{\log r\cos(m\varphi)-\varphi\sin(m\varphi)\}.          \tag{E5}
$$
If $T_m=0$, continue the polynomial algorithm. Otherwise higher terms use the logarithmic recurrence below. In particular, through the first such $m$,
$$
 c_m(\theta)=\lim_{t\downarrow0}t^{-m}
 \left(W(0,t,\theta)-\sum_{l<m}D_l(t,0,\theta)
 -\frac{4T_m}{\pi\sin(m\pi/4)}t^m\log t\right).              \tag{E6}
$$
The arguments on $W$ here are $(x,t,\theta)$. Changing the length inside the logarithm affects only the convention for the regular coefficient at and after that order.

Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.

## Uniform estimates and dependence

All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with (E7). The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients are $b^2c_2,b^6 c_6$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

More generally, for $N\ge6$, graph bounds in $C_u^N C_\theta^{j+2N+6}$ (all the indicated mixed derivatives) give the same conclusions for every extracted coefficient through order $N$. This includes the log degree zero free coefficients even in the presence of lower logarithms. The graph jets beyond order one need not be fixed for this estimate. The analytic dependence requires the $H^1$ pullback in the actual collar chart used below. The remainder estimate at this regularity is in scaled transverse $H^2$ with $H^{j+1}$ angular regularity.

## Proof of the expansion

### Flattening and strip estimates

Set
$$
 u=U+h(A,\theta),\qquad a=A+h(U,\theta),\qquad U,A>0.
$$
This map is a diffeomorphism in a uniform collar. Its transverse Jacobian is the identity plus $O(R)$, $R=(U^2+A^2)^{1/2}$. For example the difference $a-h(u,\theta)$ is $A+O(A^2)$, and the other difference is $U+O(U^2)$. Reflection swaps $U,A$. Set
$$
 ((U+A)+i(U-A))/\sqrt2=R e^{i\psi},\qquad
 w=-\log R,\qquad |\psi|<\pi/4.
$$
Write $\widetilde W$ for the pullback. In these variables the PDE takes the form
$$
 (\partial_w^2+\partial_\psi^2)\widetilde W
       ={\cal E}\widetilde W .                              \tag{E9}
$$
The operator on the right has order at most two in $w,\psi,\theta$, with coefficients $O(e^{-w})$. To see this, multiply the flattened nondivergence equation by $R^2$. Transverse second derivative errors have coefficients $O(R)$ before scaling, mixed and pure $\theta$ coefficients are bounded, and first derivative coefficients are bounded. Each transverse derivative costs $R^{-1}$ in passing to $w,\psi$, while $R^2\Delta_{U,A}=\partial_w^2+\partial_\psi^2$. The coefficient bounds hold also after any fixed number of scaled derivatives in the smooth setting and for $\partial_\theta^l$, $l\le j+2N+4$, in the finite version. A pulled back inhomogeneity in (E1) is multiplied by $R^2$.

Here are details of the initial regularity estimates used in (E9).

1. In the Cartesian variables $U,A,\theta$, use the divergence form obtained by changing variables in (E1) in its weak form. Its principal matrix is uniformly positive, the Jacobian and its inverse are bounded, and all lower terms are bounded. Interior cutoffs can meet both faces because the Dirichlet data are zero. For nested smaller collars one obtains
$$
 \|\partial_\theta^l\widetilde W\|_{H^1}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}.   \tag{E10}
$$
Indeed apply one periodic difference quotient to the equation for the derivative of order $l-1$. The coefficient differences in commutators through order $l$ are bounded, multiplying gradients or values of lower derivatives. For terms already containing a coefficient derivative, a new quotient on the field uses at most order $l-1$ in $H^1$. Test by the new quotient times a squared radial cutoff, conjugating the quotient. Ellipticity and Cauchy's inequality absorb half the localized gradient energy. The remaining $L^2$ norm of that quotient is bounded by the previous $H^1$ norm. Taking weak limits gives (E10), including the zero traces. This uses at most $l+1$ angular derivatives of $h$ and proves (E10) through $l=j+2N+5$ in the finite version. The same estimate holds on small complex parameter balls by taking real parts, since accretivity persists there.

2. The transverse energy in (E10) becomes the integral of the squared $w,\psi$ derivatives in $dw\,d\psi\,d\theta$. Poincaré in $\psi$ supplies the unweighted $L^2$ norm of the field. We use $H^d_\perp H^l_\theta$ on strips of length one in $w$, with $d$ derivatives in $(w,\psi)$, $l$ in $\theta$, and mixed derivatives included. On each strip far enough down the collar,
$$
 \|\widetilde W\|_{H^2_\perp H^l_\theta}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}
       \qquad(0\le l\le j+2N+3) .                           \tag{E11}
$$
For clarity, isolate the divergence operator in the two transverse variables on a strip enlarged by a fixed amount. It is uniformly elliptic with bounded Lipschitz coefficients. Mixed terms, pure angular terms and first order terms are in $L^2$ by step 1 after expanding derivatives. One can obtain the divergence form directly on each strip by writing transverse second derivatives of (E9) in divergence form and transferring first derivatives to the right. For almost every $\theta$ the transverse Dirichlet equation then holds weakly. A local estimate on the strip follows by taking a $w$ difference quotient and testing with the negative backward quotient of the cutoff-squared times that quotient. The source pairs with an $L^2$ function bounded by a constant times the localized gradient of the quotient plus the old $H^1$ norm. The matrix commutator is bounded by its Lipschitz constant times this same expression times the old gradient norm. Absorption bounds $\partial_w\nabla_\perp\widetilde W$, and the equation with nonzero $\partial_\psi^2$ coefficient supplies the last second derivative. Integrate in $\theta$. For $l>0$ repeat on the differentiated equation by induction in $l$, using the just established transverse second derivatives at lower orders in all commutators. At most $l+2$ angular derivatives from step 1 are used. In the smooth case the argument gives all higher transverse derivatives as well. Specifically, differentiate tangentially in $w$, use the same estimate with differentiated source, and solve for derivatives with two or more $\psi$ factors successively from the equation. For the mixed terms it suffices to have lower transverse order with additional angular derivatives, known by induction for every angular order. Use nested strips of fixed enlarged width at each finite step.

These proofs also give the usual constant-coefficient strip estimate used below, with a bound in $H^2_\perp H^l_\theta$ by the $L^2_\perp H^l_\theta$ norms of the solution and source on a larger strip, for zero face traces. In this case a cutoff energy test first controls the transverse $H^1$ norm. All angular derivatives commute. The proof by differentiation works for higher transverse regularity with corresponding source bounds.

### Extraction on the straight strip

Let $v$ be even, zero on the two faces, with finite unweighted strip energy and $L^2$ norm on a half-strip $w>w_0$. Suppose
$$
 (\partial_w^2+\partial_\psi^2)v=F,\qquad
 \|F\|_{L^2_\perp H^l_\theta([w,w+1])}=O(e^{-\delta w})
$$
for $\delta>0$ different from all $\nu=2+4p$, $p=0,1,\ldots$. Then after moving $w_0$ in a fixed amount,
$$
 v=\sum_{\nu<\delta} e^{-\nu w}d_\nu(\theta)\cos(\nu\psi)
                       +O(e^{-\delta w})                     \tag{E12}
$$
in $H^2_\perp H^l_\theta$ on unit strips. We assume the angular regularity through $l$ in the energy bound as obtained above. The coefficient norms are controlled by the source bound and the energy near $w_0$.

Indeed the normalized cosines are the even Dirichlet basis. For frequency $\nu$ take the particular solution
$$
 -\frac1{2\nu}\int_{w_0}^\infty
      e^{-\nu|w-\lambda|} F_\nu(\lambda,\theta)\,d\lambda.
$$
The complementary growing solution is excluded by square integrability. For $\nu<\delta$, extract the multiple of $e^{-\nu w}$ obtained by integrating $e^{\nu\lambda}F_\nu$ all the way to infinity in the past part. Both remaining tails are $O(e^{-\delta w})$ by Cauchy on unit intervals and a convergent geometric sum. For the frequencies above $\delta$ use the operator norm bound $C e^{-\nu_*|w-\lambda|}$ on their joint convolution kernel with $\nu_*=\min\{\nu>\delta\}$. This gives the same remainder bound at once in $L^2_\psi H^l_\theta$. The decaying homogeneous terms have coefficients controlled at an initial section by the $H^1$ strip bound and the particular solution there. The high homogeneous terms therefore decay at least as fast as $e^{-\nu_* w}$ up to an initial shift. Apply the preceding constant-coefficient estimate to the remainder. Higher regularity follows with analogous source bounds. This argument is linear and continuous in the indicated norms.

### Physical rather than flattened coefficients

Write $q_0=\log r$ for the formal log variable in this paragraph. Assume degrees below $m$ have been found. Compute the uncancelled coefficient $F_{m-2}(\varphi,\theta,q_0)$ of degree $m-2$ in the left side of (E1), and the coefficient $G_m(\theta,\log u)$ of degree $m$ in the positive face trace, using all known terms. Reflection gives the same trace coefficient on the other face. We need a polynomial in $q_0$ satisfying
$$
 \{(\partial_{q_0}+m)^2+\partial_\varphi^2\}P_m=-F_{m-2},
 \qquad P_m(\pm\pi/4,\theta,q_0)=-G_m(\theta,q_0).
                                                               \tag{E13}
$$
Indeed on that graph $r/u=1+O(u^2)$ and $\varphi-\pi/4=O(u)$. Subtract the constant-in-$\varphi$ lift of the boundary values. On the orthogonal complement of the possible Dirichlet kernel, start with the highest log coefficient and invert $\partial_\varphi^2+m^2$ with zero boundary values and even symmetry, then proceed downwards. When a kernel is present, the projected equation is instead $(2m\partial_{q_0}+\partial_{q_0}^2)p=f$ on polynomials. For $m>0$ this is surjective with the constant free, as follows by integrating once and triangular inversion of $2m+\partial_{q_0}$. The solutions extend smoothly a little past both endpoints by the ordinary differential equation. In fact their angular factors are analytic in $\varphi$ on a common neighborhood for any fixed finite truncation by induction in (E13). They are finite sums of fixed analytic angular factors times functions of $\theta$ and powers of $q_0$. Choose the free constant initially by the zero center convention above.

If the lower terms are polynomials in $(t,x)$, (E3) is solved by determining successively the $x^2,x^4,\ldots$ coefficients, so the polynomial exists uniquely. The missing even harmonic is a multiple of $\Re(\xi^m)$, with trace coefficient $\cos(m\pi/4)$. The expression inside (E5) including $r^m$ is harmonic by differentiation of $r^\lambda\cos(\lambda\varphi)$ in $\lambda$ at $\lambda=m$. Its trace coefficient is $-(\pi/4)\sin(m\pi/4)$ at the resonant degree. This proves the stated formulas for the particular terms and their signs.

It remains to prove that this construction actually expands $\widetilde W$. For $m=0$ apply (E12) with $\delta=1/2$ to (E9) using (E11). There is no term to extract and the remainder is $O(R^{1/2})$. For $m=1$ the same argument gives $O(R^{3/2})$. Suppose after order $m-1$ the remainder is $O(R^{m-1/2})$ in the strip norms. Subtract the pulled back particular solution $r^mP_m$ in (E13) as well. Call the resulting remainder $v_*$. It still has this last bound. The scaled equation (E9) for $v_*$ has right side
$$
 {\cal E}v_*+O(R^{m+1}(1+|\log R|)^K)
             =O(R^{m+1/2})                                  \tag{E14}
$$
in the source norms, for a finite $K$. The first equality follows by cancellation of the physical equation through degree $m-2$ before pulling back and multiplying by $R^2$. The two traces of $v_*$ coincide and are $O(R^{m+1}(1+|\log R|)^K)$ with their scaled derivatives. Subtract this exact trace extended constantly in $\psi$. The lifted function and its two transverse derivatives have the latter bound, so the new zero-trace equation still has source $O(R^{m+1/2})$.

Apply (E12) at $\delta=m+1/2$. No terms with $\nu<m$ can occur, by the old remainder bound. For $\nu=m$ the extracted term is
$$
 d_m R^m\cos(m\psi)=d_m r^m\cos(m\varphi)+O(R^{m+1}).
$$
Thus we obtain exactly the allowed free term, including its true physical normalization. The lift and this replacement error enter the remainder. This proves the induction. In the smooth setting one can use arbitrary finite orders of strip estimates in this induction, since the indicated smooth source bounds follow from the preceding remainder estimates with two more derivatives. Sobolev embedding on fixed-width strips and the uniform changes of variables yield (E2) in the stated pointwise sense.

For the finite version keep $H^2_\perp H^{l_m}_\theta$ after step $m$, with $l_m=j+2N+1-2m$. The loss of two angular derivatives in (E14) is covered by the preceding bound, starting from (E11). In (E13) the source uses physical terms of degrees at most $m-2$, with two angular derivatives. The trace uses terms through $m-1$, without angular derivatives. Hence the particular solution still has at least $l_m+2$ angular derivatives before (E14). The trace remainders use at most the Taylor polynomial of $h$ through degree $N-1$. Indeed the first nonzero field degree is at least two. Replacing $h$ by that polynomial in the face trace creates an error $O(R^{N+1}(1+|\log R|)^K)$ since the wall derivative of each field term starts at degree at least one up to log factors. The same bound holds under up to two applications of $R\partial_R$, by Taylor's estimate for $h$ and its first two derivatives. This proves all claimed finite bounds. For the center limits, the $H^2_\perp$ bound gives transverse point evaluation on a strip into the indicated angular Sobolev space.

For analytic families, complexify locally in the parameter. The equation in the fixed chart, its zero traces and reflection continue as identities from the real family. The estimates above persist on a sufficiently small ball with uniform coefficient bounds and accretivity. For complex graphs the substitutions for $r/R$, $\log(r/R)$ and $\varphi-\psi$ are interpreted by the local analytic formulas near $1,0,0$ respectively, with the square root of the sum of squares in the complexified real coordinates. The harmonic polynomial convention uses $(\xi^m+(t-ix)^m)/2$. The analytic angular extensions just proved make all finite substitutions valid on a sufficiently small collar. The residual identities persist there, or follow directly by the same chain rules. Thus the extracted coefficients are locally bounded in the stated norms also for complex parameters.

Here is one explicit analytic extraction argument. After the lower degrees and the particular term have been subtracted, project the pullback onto $\cos(m\psi)$ at resonant $m$, multiply by $e^{mw}$ and average over a unit strip going to infinity, dividing by the squared angular basis norm. The averages converge to $d_m$ uniformly on the parameter ball with error $O(e^{-w/2})$ in $H^{l_m}_\theta$. For each fixed strip they are holomorphic into $L^2_\theta$ by the $H^1$ family hypothesis and induction. Their limit is holomorphic into $L^2_\theta$ and locally bounded into $H^{l_m}_\theta$. This gives holomorphy into the latter space too. Indeed apply the one-variable Cauchy estimates along every parameter line to finite Fourier projections, in the stronger norm, then pass to the supremum of the projections. The Taylor coefficients have the same bounds in the stronger norm and are continuous homogeneous polynomials by polarization. The series converges there on each smaller ball. This proves the assertion.

### Pressure and the zero test

On $\Sigma$, one has $\varphi=-\pi/4+O(r)$ and the unit normal into $E$ is the positive angular unit vector up to $O(r)$. In the geodesic collar $r=s+O(s^2)$ and the physical azimuth differs smoothly from its initial value by $O(s)$. Normal differentiation of the factor between $W$ and $Z$ contributes zero times the Dirichlet trace. At leading degree $W=c_2(t^2-x^2)=2c_2ua$ up to higher orders. In (E5) at $m=10$, the normal angular derivative of $\cos(10\varphi)$ has factor $-10\sin(-10\pi/4)=10$ before division by $r$. This proves (E8), including the sign, with the differentiated remainder controlled by (E2).

For equal far fields, Rellich uniqueness gives equality of the two physical totals on the connected exterior $E$ of the union. The restrictions there have zero Dirichlet trace on both open faces and belong locally to $H^1$ up to the edge. By exterior Dirichlet uniqueness they agree there with $Z$. The total for $A$ is smooth up to the complete smooth wall of $A$ by Dirichlet boundary regularity. Its normal derivative along the smooth face $\Sigma$ therefore has a one-sided smooth extension to the edge. This contradicts (E8) at any point with $T_{10}\ne0$, by Taylor's theorem through degree nine in $s$. No continuation of the solution through an entire difference room is used.


# The prescribed five-jet, the actual tenth obstruction and higher triangular terms

Use the coordinates and normalizations of Theorem E. This chapter also gives the elementary geometric checks for the radial trial in part four of the stage question. It keeps the trial separate from any modified exterior.

## Local construction

Take the analytic even comparison field $T/\sqrt b$ independent of $\theta$ with the prescribed Cauchy data (MT, rooms-04, PC11). The local analytic equation is solved by Cauchy–Kowalevski at the noncharacteristic plane $x=0$. Only a finite polynomial calculation is needed here. If $D_n=\sum_j p_{n,j}t^{n-j}x^j$, the recurrence at even $j\ge2$ is
$$
 p_{n,j}=-\frac{(n-j+2)(n-j+1)p_{n,j-2}
             +\sum_{k=0}^{n-j}L_k p_{n-2-k,j-2}}
                     {j(j-1)}.                               \tag{T1}
$$
All odd $j$ are zero and missing lower terms count as zero. For the Cauchy data use
$$
 p_{2,0}=1/2,\qquad p_{4,0}=1/(4b^2)-(1+1/(4b^2))/24
$$
and all others zero. The leading term is $ua$. Substitute $a=u\eta$ and divide by $u^2$. The resulting analytic equation has derivative one in $\eta$ at $(0,0)$ and therefore defines the analytic sheet through the $u$ axis. At trace degree $n$ its new coefficient $h_{n-1}$ has multiplier one from $ua$. For the trace through degree six the successive residuals are
$$
 h_2,\quad h_3-1/(4b^2),\quad h_4+\sqrt2/(192b^3),\quad
 h_5-1/(120b^2),                                              \tag{T2}
$$
each evaluated after setting the earlier residuals to zero. One direct check is to insert
$$
 H_3=1/2,\quad H_4=-1/48,\quad H_5=B_0/30,\qquad
 B_0=b^2,\quad y_0=u/(\sqrt2 b),\quad
 H=h/(\sqrt2 b)=\sum H_i y_0^i.
$$
Then $t/b=y_0+H$, $x/b=y_0-H$. For the comparison field divided by $b^2$ the scaled center coefficients required by the traces at orders $3,4,5$ are $0,1/4-(B_0+1/4)/24,0$ with center coefficient $1/2$ at order two. With these values the order six trace vanishes. This follows by (T1) and is reproduced in the last checks of the script **edge-ten.py**. The triangular multiplier one proves (T2) and determines the five-jet without making any assignment to the actual sixth center coefficient.

## The physical recurrence

From now on take the actual exterior $W=\sqrt{\rho/b}Z$ and write $c=c_2$, $d_6=c_6$. All lower obstructions can be tested without dividing by $c$. Under (E7), at resonant degree $m=2\bmod4$ suppose the lower resonances have been made compatible. Vary the free center coefficient $c_m$ by a smooth complex $C$ at fixed graph, keeping all preceding data fixed. For $n=m+4$ one has the exact variation
$$
 \Delta T_n=
 \sigma\,\frac{m(m-2)(m+6)}{120 b^2(m+1)(m+3)}\,C,
 \qquad \sigma=\sin(m\pi/4).                                  \tag{T3}
$$
These are changes of the local algebraic recurrence. The physical free coefficients themselves are determined by the radiation problem. Equation (T3) describes how that true choice enters the obstruction.

To verify (T3), abbreviate $Y=\partial_\theta^2+1/4$, $L_0=1+b^{-2}Y$, $L_1=-2b^{-3}Y$, $L_2=3b^{-4}Y$. The changes at degrees $m$ and $m+1$ are $C r^m\cos(m\varphi)$ and zero. At degree $m+2$ the change is
$$
 r^{m+2}\left[
       -\frac{L_0 C}{4(m+1)}\cos(m\varphi)
                 +m h_3 C\cos((m+2)\varphi)\right].
$$
Indeed the trace correction of the first harmonic at this degree is $\sigma m h_3 C$, while $\cos((m+2)\pi/4)=-\sigma$. The degree $m+3$ change will have no effect at $m+4$ because $h_2=0$. At degree $m+4$ invert the Laplacian against $-L_0$ times the displayed degree $m+2$ term and $-L_2 t^2$ times the degree $m$ term. For a source at angular frequency $j$ the inverse denominator is $(m+4)^2-j^2$. Only frequencies $m+2,m-2$ contribute to the trace. In $t^2 r^m\cos(m\varphi)$ they have coefficients $1/4,1/4$. The two denominators are $4(m+3)$ and $12(m+1)$, with cosine trace factors $-\sigma,\sigma$. The trace changes from degrees $m,m+2$ are $\sigma m h_5 C$ and $-\sigma m h_3 L_0 C/(4(m+1))$. The sum is
$$
 \sigma m \left[
 h_5 C-\frac{h_3 L_0 C}{2(m+1)(m+3)}
                 +\frac{L_2 C}{24(m+1)(m+3)}\right],
$$
giving (T3) by cancellation of $Y$. In particular $T_2=T_6=0$ for arbitrary $c$ since at $m=2$ the operator vanishes and the lower equations are linear homogeneous. For $m\ge6$ the operator is an invertible scalar. This agrees with PC2 and PC12 of MT, rooms-04. In that notation $\alpha=0$, $d=h_3=1/(4b^2)$, $E=0$, $\mu=h_5=d/30$ and $\lambda_m=(m+1)(m+3)$. The trace multiplier here equals the PC12 multiplier $2b^2d(\lambda_m/15-1)$ times $\sigma m/(4b^2\lambda_m)$. We have computed it directly in the physical harmonic and center convention of (E3)–(E6). Thus at every subsequent resonance it is the **preceding** physical free coefficient that has to take a specified value. Formal solvability from PC12 gives no such equality for the outgoing field.

## Complete formula at degree ten

Use dimensionless functions
$$
 A_0=b^2 c,\qquad L=b^6 d_6,\qquad H_j=(\sqrt2 b)^{j-1}h_j.
$$
For compactness in the next display only put $A=A_0$, $B=B_0$, $K=H_7-2H_6$. Primes are $\theta$ derivatives. We obtain
$$
\begin{aligned}
 32 b^{10} T_{10}
  ={}&A\left(-\frac{143}{51840}+\frac{2881}{15120}B
              -\frac{407}{14175}B^2+\frac{2}{567}B^3\right)\\
    &+A''\left(\frac1{48}-\frac{158}{945}B+\frac4{567}B^2\right)
           +A''''\left(\frac1{405}+\frac2{567}B\right)\\
    &+ A\left(4H_9+\frac{H_6}{18}-\frac{1+4B}{9}H_7\right)
       +\frac{2 A K''+4 A' K'-4 A''K}{9}
       -\frac{128}{105} B L .                                \tag{T4}
\end{aligned}
$$
In particular the coefficient on $d_6$ in $T_{10}$ is $-4/(105 b^2)$. Denote by $T_{10}^{(0)}$ the expression at $d_6=0$ with the actual $c$. The order-ten compatibility equation is
$$
             d_6=\frac{105 b^2}{4}\ T_{10}^{(0)}.              \tag{T5}
$$
It holds exactly when the logarithm at that degree vanishes. The true logarithm coefficient is $4T_{10}/\pi$ in $W$, including its phase. For $\sqrt\rho\, Z$ every field coefficient is multiplied by $\sqrt b$.

To reproduce the full algebra of (T4), work in $t/b,x/b$. In (T1) replace $L_k$ by $(-1)^k(k+1)Y+\mathbf1_{k=0}B_0$. Start at each degree with center coefficient zero. The provisional trace at degree $n$ is exactly
$$
 \sum_{\ell\le n,\ j\ {\rm even}}p_{\ell,j}
        [y_0^n](y_0+H)^{\ell-j}(y_0-H)^j .
$$
Only $H_i$ through $i=n-1$ can occur. The trace divisor for a new center harmonic is $\sum_{j\ {\rm even}}\binom nj (-1)^{j/2}$, since its value is taken at $(1,1)$. If this is nonzero take the negative provisional trace divided by that divisor, otherwise retain $A_0$ at degree two and $L$ at degree six. For the degree-ten provisional trace divide by $(\sqrt2 b)^{10}=32b^{10}$. These finite sums are an alternative exact expression for (T4). The script **edge-ten.py** evaluates them over rational polynomial coefficients including the angular product rule. Its output **edge-ten.txt** gives all the center values and the unscaled trace before division. The center printed at degree ten is the provisional zero and carries no physical assignment.

## Direct graph term and the effect of recalculating the exterior

For $n=10,14,\ldots$ with all previous resonances compatible fix the previous free coefficients and change just
$$
 \Delta h_{n-4}=s_0,\qquad\Delta h_{n-3}=f,\qquad
 \Delta h_{n-2}=e_0,\qquad\Delta h_{n-1}=g.
$$
These high coefficients cannot disturb a lower resonance at fixed free data. Then
$$
\begin{aligned}
 \Delta T_n={}&2cg+\frac{L_0(cf)}{2(n-1)}-\frac{f L_0 c}{6}\\
 &+(2n-16)h_4 c s_0+
 \frac1{\sqrt2}\left[\frac{L_1(c s_0)}{2(n-1)}
                         -\frac{s_0 L_1 c}{6}\right].         \tag{T6}
\end{aligned}
$$
To prove this, $D_2=2cua$, $D_3=0$, and
$$
 D_4/r^4=-\frac{L_0 c}{12}\cos(2\varphi)+2h_3 c\cos(4\varphi).
$$
Its $a$ derivative at $a=0$ is $-u^3L_0 c/6$. Similarly (E3) with source $-t L_1 D_2$ gives
$$
 D_5/r^5=-\frac{L_1 c}{32}\cos(3\varphi)
          -\frac{L_1 c}{48}\cos\varphi
          +(2\sqrt2 h_4 c+L_1 c/96)\cos(5\varphi).
$$
Its $a$ derivative there is $u^4(-10h_4 c-L_1 c/(6\sqrt2))$. For $D_4$, the correction to this derivative from moving to the old face has order at least five in $u$. These are all direct contributions together with $2cg$, since the new powers are at least $n-4$ and products of two such changes start above $n$.

Write $\tau=\sin(n\pi/4)$. The earliest changes to the field polynomials are
$$
 \Delta D_{n-3}=-2\sqrt2\tau c s_0\,\Re(\xi^{n-3}),\qquad
 \Delta D_{n-2}=-2\tau c f\,\Re(\xi^{n-2}).
$$
Indeed the harmonic divisors are $\tau/\sqrt2$ and $\tau$. The trace change of the former at degree $n$ is $2(n-3)h_4 c s_0$ by its angular derivative. The latter contributes zero there since $\sin((n-2)\pi/4)=0$. Degree $n-1$ cannot contribute by $h_2=0$, in particular $e_0$ is absent. For the degree $n$ equation the new source is
$$
             -L_0\Delta D_{n-2}-t L_1\Delta D_{n-3}.
$$
Only its angular frequency $n-2$ contributes to the trace, as $\cos((n-4)\pi/4)=0$. The factor from inversion and tracing is $\tau/(4(n-1))$. Adding these changes gives (T6).

In particular, writing $\omega=\Im(\bar c c')$, $\widehat f=f-\sqrt2 s_0/b$ and taking real wall coefficients gives
$$
 \Im(\bar c\,\Delta T_n)=
 \frac{\omega\widehat f'-(n-4)\omega'\widehat f/6}{(n-1)b^2}. \tag{T7}
$$
No extra real phase is available from the direct $s_0$ term. The transverse equation (T7) degenerates at zeros of the Wronskian. This calculation alone gives no surjectivity there.

For actual changes of the exterior use the full chain rule. At fixed $b$ and fixed (E7), let $\mathcal B_h c=T_{10}^{(0)}$ in (T4). Along a differentiable family with differentiable fixed-chart physical pullback, the linearized value is
$$
 \dot T_{10}=(\dot{\mathcal B}_h)c
       +\mathcal B_h\dot c-\frac4{105b^2}\dot d_6.             \tag{T8}
$$
Here $(\dot{\mathcal B}_h)c$ is precisely (T6) at $n=10$ for the wall velocities, while $\dot c,\dot d_6$ are derivatives of the actual exterior center values. For analytic pullbacks this follows directly from Theorem E. For $C^1$ pullbacks with smooth spatial control the same estimates apply to differences and their first derivatives by the linear strip construction. More explicitly one may apply the analytic argument to the local solution map taking both the graph and outer cutoff data as inputs. On a sufficiently thin fixed flattened collar with zero traces on its sides and ends, the local divergence form is coercive by transverse Poincaré. Multiply the pulled back field by a fixed radial cutoff equal to one near the edge and vanishing before the outer end. The commutator with the differential operator is a bounded analytic map of the graph and an $H^1$ input into $H^{-1}$ supported away from the edge, using the weak divergence form. Inversion by a local Neumann series gives an analytic $H^1$ family agreeing near the edge with the original field at the prescribed inputs. Theorem E thus applies on the smaller collar. Take the input even and with both face traces zero, which is preserved by the fixed chart. Composition with a $C^1$ family proves the claim. The same argument gives a uniform local Lipschitz estimate on bounded small neighborhoods. In particular, a far-cap displacement leaves only the last two terms of (T8). Ignoring those terms for a fixed actual displacement would give only a partial derivative.

## The finite radial trial

On the profile above write $r_0=R_0/b$. Then
$$
 r_0^2=1+2y_0+2H+2y_0^2+2H^2,\qquad
 v=(y_0-H)/r_0 .
$$
To check the conversion put $w=r_0^2-1$ and use $\log r_0=\frac12\sum_{j=1}^5(-1)^{j+1}w^j/j$ and $r_0^{-1}=\sum_{j=0}^5\binom{-1/2}{j}w^j$ modulo $y_0^6$. Subtract the current residual coefficient at degree $j$ times $v^j$, successively for $j=1,\ldots,5$, since $v=y_0+O(y_0^2)$. The coefficients, also obtained by **edge-ten.py**, give
$$
 P_5(v)=v+v^2+\frac{11}{6}v^3+\frac{95}{24}v^4+
                   \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Consider the material interior to the radial graph
$$
 R(\omega)=b\exp\left(\frac{P_5(v)}{1+(2v)^6}
                +\frac{v^7}{2}+v^6 f(\omega)\right),
 \quad f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10,
 \qquad v=\omega_x.                                         \tag{T9}
$$
It is positive and real analytic on the sphere, including the poles. The first five coefficients are unchanged. The map between its logarithm and the wall graph has an invertible linear change at the seam by $v=y_0+O(y_0^2)$ and the nonzero radial component of the normal. Thus the actual graph satisfies (E7). The degree-six angular part is nonconstant since $f$ is nonconstant at $v=0$, and its multiplier at fixed $u$ is nonzero. For instance at the seam radial displacement $\delta R$ at fixed direction changes $a$ by $\delta R/\sqrt2$, with no adjustment from the leading slope $h_u(0)=0$.

The reflection $M$ preserves $f$. The odd part of the displayed exponent is strictly positive for $v>0$, so $R(\omega)>R(M\omega)$ on that hemisphere. Both bodies are smooth embedded radial balls with connected one-sided full walls and connected exteriors. The room between the two radii in $v<0$ has positive volume and is connected, being parametrized by the open hemisphere times the open interval. It has exactly the two smooth faces of the question and the circle seam. The common fluid above the larger radius is connected. The two walls have orthogonal normal directions there by (E7).

No open patch of this analytic trial can be rotational about any line. If a rotation generator is tangent on an open patch of the wall, its scalar product with the analytic normal vanishes everywhere by analytic continuation. In coordinates $(x,Y)$ with $Y=(y,z)$ the generator is of the form
$$
   (\alpha+w\cdot Y,\ \beta-xw+K_0Y),\qquad K_0^\top=-K_0 .
$$
The wall in a collar is $\rho=b+x+O(x^3)$, with angular dependence only from order six. At $x=0$ tangency gives $\beta\cdot n=\alpha+b w\cdot n$ for every planar unit vector $n$, hence $\alpha=0$, $\beta=b w$. Differentiate the tangency condition in $x$ at fixed angle. This gives $-w\cdot n=w\cdot n$ since $\rho_{xx}=0$ there and the angular derivative term is $O(x^6)$. Thus $w=0$. The remaining planar rotation would require angular independence, already contradicted at order six. This proves the claim for both reflected walls and both open exterior faces.



# A real outer pressure test with the complete chamber doublet

## O1. Scope

Use model units $k=1$, $p=e^{iz}$ and the involutions $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$. The edge variables are
$$
 z+iy=\rho e^{i\theta},\quad t=\rho-b,\quad
 u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2 .
$$
The material $A$ is on the side $a<H(u,\theta)$, $B=MA$. We use precisely the five-jet
$$
 H_5^{\rm fix}=\frac{u^3}{4b^2}-\frac{\sqrt2\,u^4}{192 b^3}+\frac{u^5}{120b^2}.
$$
Here and below $h_i=[u^i]H$ are ordinary power coefficients. The common unbounded fluid has a right angle, bounded locally by the positive arm and its reflection. Its total field is $Z$ with unit incident coefficient. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad c=[t^2]W(0,t,\theta),\qquad d_6=[t^6]W(0,t,\theta),
 \qquad \omega=\Im(\overline c\,c').
$$
We use the *actual* exterior coefficients. Primes on circle functions indicate $\partial_\theta$. We use the edge expansion chapter for the existence and estimates of these coefficients, for the automatic compatibility in degree six and for the degree-ten obstruction $T_{10}$. In particular the leading term is $2cau$, and a change of $h_9$ alone by $g$ at fixed $c,d_6$ changes $T_{10}$ by $2cg$. The equation with a nonzero $T_{10}$ has a nonremovable logarithm in degree ten. The estimates used below are continuous control of $c,d_6$ through any fixed angular order from the local pulled-back field in $H^1$ and the graph through six radial derivatives and sufficiently many angular derivatives. A scaled version at wave number zero follows from the identical estimates with the bounded zeroth-order coefficient $b^2$ in the scaled equation. We specify the pullbacks below.

**Theorem O.** There exist finite, $J$-symmetric, smooth one-seam pairs as above with the following properties simultaneously.

* Each material is a topological ball with embedded connected smooth boundary and connected exterior. The chamber $Q=B\setminus\overline A$ is connected in $x<0$, with just the two specified faces. The common fluid is connected. The symmetric difference has positive volume.
* The full Dirichlet eigenvalue at $1$ on $Q$ has multiplicity exactly two. There is one lower eigenvalue. This property can be retuned under sufficiently small $J$-symmetric deformations by changing the buried face alone.
* $c$ is nowhere zero and $\omega/\sin\theta$ extends smoothly without zeros. In particular the two real phases of the leading pressure are independent on two edge arcs, with a quantitative bound below.
* $h_6$ is nonconstant and $T_{10}\not\equiv0$. One can require no open patch of either outer face to be a surface of revolution about any line.

For these fixed envelopes **every** admissible buried wall fails the true equal-far-field test. Indeed equality would identify $Z$ on the exterior with the restriction of the true smooth-wall total field of $A$, by Rellich, reflection and exterior uniqueness. Smooth boundary regularity gives a Taylor expansion to order ten up to the seam, contradicting the logarithm.  This last observation is pointwise in the wall. The optional quantitative O7 is outside this theorem.

## O2. Small center, fixed incident wave

In terms of $v$ equal to the $x$-component of a unit direction, take the central $A$-body with radius
$$
 b\exp L_b(v),\qquad L_b(v)=v+\chi(v)(P_5(v)-v),
$$
where $\chi$ is even, smooth, equal to one near zero, between zero and one, and supported in $|v|<1/4$. Here
$$
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
        \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Substitution of $v=x/\sqrt{x^2+\rho^2}$ gives the fixed jet above as verified in the edge computation. The odd difference is strictly positive for $v>0$. Reflect this body in $x=0$, taking the regular union as central envelope. After scaling by $1/b$, its shape is an analytic family in $b^2$ near zero. The dimensionless coordinates in this section are $(X,Y,Z_*)=(x,y,z)/b$, $\rho_*=\rho/b$, $T=t/b$, $a_*=a/b$, $u_*=u/b$. The center's rotation symmetry is used only to prove a nondegeneracy estimate. It is removed at the seam in O6.

Here are details of the low-frequency argument. On a fixed enclosing sphere of radius $L$ in scaled units the exact exterior outgoing Dirichlet-to-Neumann multiplier on degree $l$ is
$$
 N_{b,l}=-(l+1)/L+ib+b P_l'(bL)/P_l(bL),\qquad
 P_l(w)=\sum_{j=0}^l\frac{(2l-j)!\,l!}{(2l)!\,j!\,(l-j)!}(-2iw)^j .
$$
This follows by substitution of $r^{-l-1}e^{ibr}P_l(br)$ into the radial equation. Each coefficient has magnitude at most $1/j!$. Thus the family is analytic uniformly near zero after subtracting $N_0$, including between the $H^{1/2}$ and $H^{-1/2}$ trace spaces. At zero, the negative boundary term $-N_0$ and the gradient energy give coercivity. At each fixed positive frequency the same truncation gives an invertible Dirichlet scattering problem on a bounded Lipschitz exterior with connected fluid. For clarity, $P_l(w)\to e^{-iw}$ locally uniformly with derivatives, and $P_l$ has no positive real zero by the nonzero flux of its radial outgoing solution. Hence $N_b-N_0$ is bounded in $L^2$, a compact perturbation in the variational form by compactness of the trace. The homogeneous problem vanishes by the exterior radiation identity, Rellich and continuation. This reasoning also applies to a finite number of disjoint components.

In a seam neighborhood pull back by
$$
 (U,D,\theta)\longmapsto (u_*,a_*,\theta)
 =(U+H_*(D,\theta),D+H_*(U,\theta),\theta),
 \quad H_*(s,\theta)=H(bs,\theta)/b
$$
on the quadrant. Use the relative map from the old to the new collar and interpolate away from the edge in smooth face charts, keeping the enclosing sphere fixed. More explicitly the prescribed displacement on each open face away from this collar can be given by a transverse graph, with parametrization chosen to agree on the overlap by blending the tangential reparametrizations in a face coordinate. Extend by a tubular cutoff, using the collar map on the smaller collar. For radial families analytic in $b^2$ the central seam graph is analytic jointly near the seam, and one may use radial maps on the remaining surface, interpolating the two face parametrizations within the overlap where both are analytic in surface variables. These maps are small in Lipschitz norm relative to the identity. For isolated jet perturbations supported in a smaller collar the quadrant displacement already cuts off in its own argument. Multiply each displacement by a second cutoff in the transverse argument, identically one over the entire relevant strip on the face. Then no tangential interpolation is needed. The pulled-back energy forms depend analytically in operator norm under analytic Lipschitz displacements by the Jacobian formula. Invertibility persists by the Neumann series. The incident data enter on the sphere by $\partial_r p_*-N_b p_*$. The same construction gives continuity under smooth convergence of graphs and local parametrizations.

Let $A_0,B_1$ be the quadratic edge coefficients of $\sqrt{\rho_*}$ times the static total fields with respective harmonic incidents $1,Z_*$ on the limiting central envelope, factoring out $\cos\theta$ in the second case. Scattered parts decay. We claim
$$
                         A_0>0,\qquad B_1>0.                       \tag{O.1}
$$
The constant-incident solution is positive by the maximum principle. The dipole-incident solution is odd in $Z_*$ and positive on the exterior with $Z_*>0$. To check the latter at infinity, its decaying correction is $O(1/r)$ with derivative $O(1/r^2)$ by the exterior harmonic representation. For $Z_*\le r/2$ integrate the derivative from the plane $Z_*=0$ to bound the correction by $O(Z_*/r^2)$. For $Z_*>r/2$ its value bound suffices. Apply the maximum principle. Rotation invariance about $X$ separates exactly the zero and first cosine modes. After multiplication by $\sqrt{\rho_*}$ the two positive meridian functions solve
$$
 {\cal L}_m w=\left(\Delta_{a_*,u_*}+(1/4-m^2)/\rho_*^2\right)w=0,
 \quad m=0,1.
$$
Write $h$ for the limiting positive graph and suppress stars on $a,u$. In the small angular sector the function
$$
                 (a-h(u))(u-h(a))(1+a+u)
$$
is positive inside, zero on the arms, and has $\mathcal L_m$ strictly positive, since its Laplacian is $2(a+u)+O(a^2+u^2)$ and $h=O(u^3)$. A small positive multiple is dominated by $w$ on the outer circular arc, including near its endpoints by the ordinary boundary point lemma on the open arms. Comparison holds on this small sector by testing with the negative part and using the Dirichlet Poincaré bound on the containing disk. Evaluation on the bisector proves (O.1).

Consequently, if the regular physical incident field near zero is even under both $M,J$ and has Taylor data $C+D z+O(|(x,y,z)|^2)$, the scaled edge coefficient for this isolated center has expansion
$$
             b^2c=A_0 C+b(K C+B_1D\cos\theta)+O_{C^j}(b^2)          \tag{O.2}
$$
for every fixed $j$. Here $K$ is a constant accounting for the first derivative of the radial radiation problem on constant data. Indeed on the scaled sphere the regular field and its derivatives have the two displayed orders, with the sphere forcing expanded by the multiplier formula. The shape and interior equation have no first variation at zero. The only angular first harmonic in the first derivative comes from the incident linear term. The edge estimates give the expansion in $C^j$ by applying them to difference quotients, or by analytic dependence. For the latter argument with fixed physical background, the regular incident solution is analytic in a ball about zero. The construction of this background and the correction due to scattering back to it follow next.

## O3. Three attachments and two pressure directions

Choose three directions
$$
 e_\ell=(1/2,(\sqrt3/2)\sin(2\pi\ell/3),(\sqrt3/2)\cos(2\pi\ell/3)),
 \qquad 0\le\ell<3 .
$$
First take all six balls of radius $\pi$ with centers $R e_\ell,R M e_\ell$, without necks or center. At $R>9$ they are disjoint and strictly on their respective sides. For this six-ball problem alone the true total field near the origin is
$$
                   C(R)+D(R) z+O(|(x,y,z)|^2)
$$
by $M,J$ symmetry. Both coefficients are real analytic in $R$ by local translations of the obstacles, cut off before the origin and a truncating sphere, and the invertible exterior equation of O2. Interior derivative evaluation is continuous by elliptic regularity. As $R\to\infty$, $(C,D)\to(1,i)$. To see this, solve for the six scattered components using isolated outgoing solution operators from Dirichlet $H^{1/2}$ traces. The off-diagonal trace operators are $O(1/R)$ by Green representation on translating spheres of fixed radius, including one spatial derivative, while each individual incident trace is bounded. A Neumann series and the same representation at the origin prove the limit. Hence choose a finite $10<R<12$ with
$$
                     \mu=A_0 B_1\Im(\overline C D)\ne0 .              \tag{O.3}
$$
This specifies an existence construction, for instance taking the first successful rational in any enumeration with a certified strict test. No numerical lower bound for this choice of $R$ is assumed.

Now insert the central envelope. In scaled coordinates the incoming field there is the six-ball background plus a regular return of size $O(b)$ in fixed physical $C^j$ norms near zero. Here is a direct estimate. On scaled incident Dirichlet and derivative data on the fixed sphere at $L$, use the product $H^{1/2}\times H^{-1/2}$ norm. For regular Helmholtz data the isolated scattered field's Cauchy traces there are bounded by a uniform constant times this norm, by O2. Their outgoing representation at fixed physical distance has kernel $b\,e^{i|X_{\rm ph}-bY|}/(4\pi|X_{\rm ph}-bY|)$ in scaled sphere variables $Y$, and its scaled normal derivative. All required derivatives on the remote balls are $O(b)$. Solving the six-ball return problem therefore sends these data to regular solutions of size $O(b)$ on a fixed physical neighborhood, with all fixed derivatives controlled. Restriction back to the scaled sphere is bounded. Sum the resulting norm-convergent series. Superposition solves the exact scattered problem by its traces, so no independent extra incidents have been introduced. The return contributes $O(b)$ constant data and $O(b^2)$ variation at the scaled center, hence
$$
 \widehat c:=b^2 c=A_0 C+b(K_b+B_1D\cos\theta)+O_{C^j}(b^2),
                    \qquad |K_b|=O(1).                              \tag{O.4}
$$
In particular $\Im(\overline{\widehat c}\,\widehat c')/\sin\theta=-b\mu+O(b^2)$ uniformly. For the division at the two endpoints use evenness under $J$, which forces the numerator to vanish there, and take $j\ge2$ in (O.4).

Use the two arcs $\cos\theta>3/4$ and $\cos\varphi<-3/4$. Choose $b>0$ sufficiently small. By (O.4) and (O.3) we may allow a further sufficiently small $J$-even $C^2$ perturbation of $\widehat c$ and still have
$$
 \begin{split}
  &A_0|C|/2<|\widehat c|<2 A_0|C|,\qquad
  |\Im(\overline{\widehat c}\,\widehat c')/\sin\theta|>b|\mu|/2,\\
  &|\Im(\overline{\widehat c(\theta)}\widehat c(\varphi))|>b|\mu|
          \quad\hbox{on the two arcs}.
 \end{split}                                                        \tag{O.5}
$$
These strict inequalities can also be imposed on the closed arcs. The leading pressure vector on the exposed $\Sigma$ is $G=2(\Re c,\Im c)^{\mathsf T}$, since the exterior direction on that arm is increasing $u$ to leading order, and arclength from the seam agrees with $a$ to first order. For the two-column matrix $[G(\theta),G(\varphi)]$, the determinant divided in absolute value by the Frobenius norm gives
$$
                  \sigma_{\min}\ \ge\ \frac{|\mu|}{\sqrt2\, b A_0 |C|}.
                                                                    \tag{O.6}
$$
This bound involves the actual finite background of (O.3) and the two static coefficients of (O.1). It does not import a prescribed edge phase from a different obstacle.

## O4. Connecting the materials and tuning the full spectrum

Fix the small $b>0$ just chosen. Vary the common satellite radius $s$ over a sufficiently small closed interval containing $\pi$ in its interior. By continuity we retain (O.5) with room on that interval. Join each positive-side ball to the central $A$ by a tube of radius $\eta$ along its ray, with smooth flares of size $O(\eta)$ at both ends. Reflect to obtain $B$. This surgery is equivariant under the dihedral group generated by the $2\pi/3$ rotation about $x$ and $J$. For specificity, the ray is transverse at both attachment points. In small end charts flatten the original boundary as a graph over the plane perpendicular to the ray, translating along the ray by its graph height minus the axial value. This leaves transverse distances unchanged. Join the plane to the cylinder by a scaled smooth quarter bend, with planar and cylindrical ends, and undo the flattening. One obtains such a bend by integrating a unit tangent whose turning angle increases smoothly from zero to $\pi/2$, constant near the two ends, and translating to set the final radius and initial height. The charts and all attachments for fixed small $\eta$ may vary smoothly in $s$. All changes from the disconnected bodies lie in an $O(\eta)$ neighborhood of the joining segments. Attachments are disjoint and away from the seam and the opposite material. In particular the new parts of the positive body lie strictly on the side where it was already the larger one, away from $\overline B$.

Before attachment each central body and the regular union are radial balls. Their positive and negative radial inequalities are strict away from the unique equatorial seam. The central chamber fibers as a nonempty radial interval over the open negative hemisphere. The attachments join balls along a tree on each side, by boundary disks, giving three-dimensional balls for the two materials and the regular union, and adding three connected lobes to the central chamber. In particular the complement of each closed material and that of the closed union are connected by separation for an embedded sphere. There is only one chamber on the negative side and no hidden common fluid. Positive asymmetric volume follows already from an interior ball in one lobe. These properties persist for all sufficiently small smooth changes below. Near the seam this uses the fixed transverse first jet and small $C^1$ graph changes, away from it disjoint compact pieces have positive clearance. Equivalently, the collar maps for both crossing graphs and ordinary smooth tubular charts away from the seam yield a small ambient diffeomorphism carrying all the regions.

As $\eta\downarrow0$, the exterior coefficients converge in each fixed $C^j$ to the disconnected values for $s$ in the selected interval. Here are details to handle the vanishing necks. Truncate on a common enclosing sphere and extend zero through the obstacles into the ball. The exact variational forms satisfy a common Gårding estimate on these zero-trace subspaces by O2 and the compact trace on the fixed ball. Any bounded sequence, with $s\to s_*$, has a weak $H^1$ limit vanishing in the limiting obstacles, and is strongly precompact in $L^2$ and in $L^2$ on the enclosing sphere. Tests smooth up to the enclosing sphere, vanishing near all limiting obstacles and joining segments, pass to the limit. These are dense among tests vanishing on the limiting obstacles. Indeed the Lipschitz walls give the usual zero-trace density away from the obstacles, while a segment can be cut out with a logarithmic cutoff in its distance between radii $\tau^2,\tau$. Its squared gradient integral is $O(1/|\log\tau|)$ by cylindrical integration and the two end caps. If the norms were unbounded, divide the solutions by their norms to obtain a homogeneous limiting solution, zero by uniqueness, contradicting the Gårding estimate. For the actual bounded sequence uniqueness then identifies the limit. In a fixed seam collar with unchanged graph, testing the homogeneous difference with a cutoff times its conjugate upgrades local $L^2$ convergence to local $H^1$ convergence. The edge estimates now apply. This subsequence proof gives uniformity in $s$ and ensures (O.5) for small positive $\eta$.

On the chamber the Dirichlet spectrum tends to the direct sum of the central chamber spectrum and three isolated ball spectra. Indeed compactly supported smooth approximations to finitely many limiting modes give the upper min-max bound, and bounded-energy normalized families extended by zero into a fixed ball have strongly convergent $L^2$ subsequences vanishing off the limiting components almost everywhere. Their limits belong to the zero-trace spaces by Lipschitz regularity. The lower bound follows by applying weak lower semicontinuity to linear combinations. The same argument with interior test functions identifies individual limits as eigenfunctions. These arguments also hold along $s\to s_*$.

The central chamber lies in a ball of radius $O(b)$, so its lowest eigenvalue is arbitrarily high for small $b$. The first single-ball eigenvalue is $\pi^2/s^2$, simple by positivity, with a fixed gap to the second on our small interval. Thus the first three chamber eigenvalues form the entire cluster near $1$. For small $\eta$ the projection of their span onto the three isolated ball ground states, in a common ambient $L^2$ space, is an isomorphism. Failure along a subsequence would produce a normalized limit in the three-dimensional ground space orthogonal to that space. The projection intertwines the dihedral action, so the cluster is the permutation representation. The positive simple first eigenfunction spans the invariant line because $Q$ is connected. Its orthogonal complement in the cluster carries the irreducible real plane representation, on which the symmetric chamber operator is scalar. Hence $\lambda_2=\lambda_3$ exactly. The two endpoint values of the common eigenvalue straddle $1$, by the uniform small-neck limit. Varying $s$ is continuous by the variational principle on smoothly deformed domains, so fix a positive $\eta$ and an interior $s$ giving $\lambda_2=\lambda_3=1$.

## O5. Maintaining the whole doublet by buried corrections

At the selected geometry the doublet splits into one even and one odd line under $J$, with real normalized eigenfunctions $\psi_+,\psi_-$. Under small $J$-equivariant changes of the full geometry each restricted eigenvalue stays simple and is differentiable in a Lipschitz pullback near the identity. Indeed the pulled-back Dirichlet and mass forms vary analytically in a $W^{1,\infty}$ neighborhood, the resolvent is obtained by inversion of the form pencil away from the spectrum, and integration on an isolating contour gives a differentiable one-dimensional eigenprojection in each parity space.

For a real $J$-even speed $h$ compactly supported on the open buried face, with positive direction outward from $Q$, differentiation gives
$$
        D\lambda_\pm[h]=-\int_I h\,(\partial_{\nu_Q}\psi_\pm)^2 .
                                                                    \tag{O.7}
$$
For example, the Eulerian derivative has boundary data $-h\partial_{\nu_Q}\psi_\pm$ and the differentiated equation has right side $D\lambda_\pm\,\psi_\pm$ for the operator $-\Delta-\lambda_\pm$. Testing against $\psi_\pm$ gives (O.7). The displacement is zero near the edge, so the nonzero derivative trace has a lifting in smooth boundary charts, and the remaining zero-trace test uses the weak equation. No edge normal trace is used in (O.7).

On any open buried patch the two squared derivatives are independent. Otherwise on some open subset one derivative is a constant real multiple of the other, or one vanishes identically. This follows by taking the ratio where a denominator is nonzero and using continuity. Zero Cauchy data there force the corresponding eigenfunction combination to vanish, by extension by zero and interior continuation. This contradicts independence. The squares are $J$-even, so two symmetrized test speeds give an invertible two-by-two derivative matrix. Fix those speeds in buried charts disjoint from the seam. The implicit function theorem gives small buried adjustments restoring *both* eigenvalues exactly to $1$ for small $J$-symmetric changes. The cluster gap to every other mode persists. Since the adjustments are supported strictly inside $B$, with their reflected copies strictly inside $A$, they do not change the outer field. All modifications below can be made in this one neighborhood. The clearance and spectral gaps are fixed before decreasing their sizes.

## O6. Moving the obstruction and removing rotation patches

First change $h_6$ by a small nonzero multiple of $\cos\theta$, supported in the seam collar by a smooth cutoff equal to one on both sides of $u=0$ near zero. This retains (O.5) and the spectral correction neighborhood. Then add
$$
              \lambda u^9\chi_0(u/\delta)
$$
to $H$, with a smooth even cutoff $\chi_0=1$ near zero, supported in $(-1,1)$. These are deformations of one smooth $A$-wall, reflected to get $B$, and thus also of the real exterior. Let $T^0,c^0$ be the actual values before this last deformation. Uniformly for $0\le\lambda\le1$ we have
$$
       T_{10}(\lambda,\delta)=T^0+2\lambda c^0+o_{C^0}(1),
       \qquad
       \partial_\lambda T_{10}(\lambda,\delta)=2c^0+o_{C^0}(1)
                      \quad(\delta\downarrow0).                    \tag{O.8}
$$

Indeed the graph displacement and its parameter derivative are $O(\delta^3)$ in $C_u^6 C_\theta^m$ for every fixed $m$. The pulled-back exterior solution and its parameter derivative differ from the base and zero by $O(\delta^3)$ in $H^1$ by O2. Apply the edge estimates to $c,d_6$ through the angular orders in the degree-ten formula. The only remaining direct term is $2\lambda c$ by the trace recursion. More generally, for any differentiable exterior change preserving the five-jet, the derivative of $T_{10}$ is the differential of that trace polynomial in $(h_6,\ldots,h_9,c,d_6)$ evaluated on the real graph changes and the two actual coefficient derivatives. The latter come from the differentiated pulled-back problem. In the fluid interior the Eulerian derivative of $Z$ is outgoing, has no varying incident term, and has Dirichlet data $-V\cdot\nabla Z$ on both open faces for displacement $V$, by differentiating the zero trace. This proves (O.8) without treating either free edge coefficient as independent of the shape.

Because $c^0$ is nowhere zero, either $\lambda=0$ or $\lambda=1$ gives a nonzero obstruction, with a positive margin at a chosen point. Fix such a choice and a small finite $\delta$. This argument detects a true exterior logarithm through the direct action of a wall jet together with a bound on its physical feedback. It does not assert that the original trial graph in the question has that logarithm.

To remove all rotational open patches without an analyticity assumption, use arbitrarily small $J$-symmetric smooth normal graphs on the positive outer arm $M\Sigma$ flat to infinite order at its boundary. Extend by zero to the rest of the $A$-wall and reflect to make $B$. The space of such scalar graphs on the closed face is a closed Fréchet subspace of smooth functions. On each member of a countable basis of open subpatches of the positive arm, chosen away from $y=0$ and with closures disjoint from their $J$-images, require that at some six points the rows
$$
                (\mathbf n,\ \mathbf X\times\mathbf n)
$$
span $\mathbb R^6$, where $\mathbf X$ and $\mathbf n$ are the perturbed positions and unit normals. This is an open dense requirement in a sufficiently small open neighborhood of zero in the graph space. Here are details of density. At any small starting graph and any such open patch, the collection of possible rows, varying the point and the graph one-jet by arbitrarily small amounts locally, spans the full space. Otherwise the affine field $v+\Omega\times \mathbf X$ of some nonzero pair would be orthogonal to an open set of normals at every such $\mathbf X$, since variations of the slope sweep an open set. The positions sweep a three-dimensional open set by varying the point and graph height. An affine field zero there is identically zero. Select six independent rows with distinct base points by openness. At those points the determinant is a nontrivial real analytic function of the six one-jets using the graph formula for normals. It can therefore be made nonzero by arbitrarily small changes of the six jets, implemented by fixed smooth bumps and their reflections. They can be as small as needed in any prescribed finite family of seminorms.

Baire's theorem gives graphs meeting every requirement. Any rotational open patch would admit a nonzero infinitesimal rotation tangent everywhere on one of these subpatches, impossible by the six rows. The same holds by reflection on the other outer arm. Work in an open neighborhood preserving the strict nonzero test, (O.5) and the spectral correction neighborhood. The first two follow by O2 and the edge estimate. Finish with the buried retuning of O5, which leaves the exterior unchanged. This proves Theorem O.


## O8. Removing chamber parity and making the actual pressure projection invertible

There is an independent obstruction at the $J$-symmetric example of Theorem O. The two real pressure components are even under $J$, while the doublet has just one even direction. Equality of the mirror far fields would yield two independent even real chamber modes, by restriction of the true solution and its symmetry. Thus that particular pair was already excluded by parity. The following refinement avoids that rank defect while retaining the *same* exterior and the nonzero logarithm.

**Refinement.** After arbitrarily small buried changes dropping the requirement $JA=A$, one can keep the full isolated doublet at one and arrange
$$
        \det P\ne0,\qquad
        P_{ij}=\int_\Sigma g_i\,\partial_{\nu_Q}\psi_j,\quad
        g_1=\Re q,\quad g_2=\Im q,                                \tag{O.11}
$$
for a real orthonormal basis of the doublet. This remains possible after sufficiently small general smooth outer changes, with the entire two-by-two symmetric cluster matrix restored by buried corrections. In particular the pressure test can exclude a mirror pair passing the complete cluster dimension and projection-rank checks. Mirror reflection alone then gives no half-turn assertion.

First, for an unrestricted small geometric change use the rank-two spectral projection to transport a real basis and orthonormalize in the changed mass form. The energy matrix minus the identity in this basis is a smooth function of the shape, and its differential at the tuned pair on compact buried speeds is
$$
        -\left(\int_I f p_i p_j\right)_{ij},\qquad
                       p_j=\partial_{\nu_Q}\psi_j|_I .
$$
Indeed differentiate energy minus mass on any fixed linear combination of the transported basis. Terms from the changing basis vectors with zero trace cancel at the common eigenvalue. On the support of the speed, the Eulerian derivative has trace $-f\partial_{\nu_Q}\psi$, giving twice the negative of the boundary energy term, while differentiating the domain contributes that term once positively. This proves the formula by polarization. On any open patch the three products $p_1^2,p_1p_2,p_2^2$ are independent. A relation would give a finite set of possible ratios on a patch where a denominator is nonzero, contradicting zero-Cauchy uniqueness there. Hence three compact buried controls give an isomorphism onto the symmetric matrices. The implicit function theorem restores the full matrix under all small deformations. Every compact speed annihilating the three products is tangent to an exact preserving curve with the correcting controls of order two. In the even subproblem use the two diagonal controls of O5.

We record two points on the buried surface at the tuned dihedral geometry of O4. On the central buried collar take a fixed circle at $u<0$ close to but separated from the seam. The odd mode $\psi_-$ is a first Dirichlet eigenfunction in the half chamber $Q\cap\{y>0\}$. Indeed the odd subspace is identified with that half-chamber problem by reflection, and the ground state of $Q$ is even. The half chamber is connected by the central radial intervals, the positive-$y$ lobe and the cut half of the in-plane lobe with their tubes. The negative-$y$ lobe and its tube stay on the opposite side. Thus $\psi_-$ has one sign there, and $p_-$ is nonzero by the boundary point lemma on the open semicircle. Its rotational image under the dihedral group enjoys the corresponding nonvanishing off its own mirror plane. At $\theta=0,\pi$ on the buried circle one has $p_-=0$ but the rotated odd derivative is nonzero. Since the rotation acts in the doublet, $p_+$ is nonzero there. Also
$$
           \sum_{\ell=0}^2 p_+(\theta+2\pi\ell/3)=0
$$
on this circle by the absence of an invariant vector of the cyclic action on the doublet. Thus $p_+$ takes both signs, and by evenness it has opposite signs at two interior points of the upper semicircle. Between them $p_-$ is bounded away from zero.

These strict tests persist through the sufficiently small changes of O5–O6. The positive-arm, edge and retuning changes can be supported away from this buried circle. For retuning choose controls in another patch. The modes converge in the energy space under small $C^1$ deformations by their spectral projections, and in $C^1$ on a neighborhood of the test circle by local smooth boundary estimates since the wall there is unchanged. Hence we retain points where $p_-=0$, $p_+\ne0$ by parity and points where $p_+=0$, $p_-\ne0$ by the intermediate value theorem. This argument requires no axial symmetry after the perturbations.

Here and below the face pairings also have the weak meaning given by lifting Dirichlet data. They agree with the displayed integrals. Indeed the chamber Dirichlet eigenfunctions have local $H^2$ regularity up to the edge. One direct verification uses the flattened right angle, tangential difference quotients in the seam variable as in the exterior expansion, and the transverse Dirichlet estimate in a quadrant. With a transverse cutoff the flat estimate follows by odd reflection across both axes. The leading transverse coefficient error is arbitrarily small in a sufficiently small collar. For a weak solution one can justify absorption by adding a large positive constant to the negative transverse Laplacian and inverting on the quadrant at each fixed seam angle. The inverse maps $L^2$ into $H^2\cap H^1_0$ with a uniform Hessian estimate by the reflected Fourier multiplier and with gradient bound $O(\lambda^{-1/2})$ at shift $\lambda$. The transverse coefficient perturbation, cut off outside the collar, is then a contraction in the shifted equation. Derivatives of coefficients are bounded and all mixed and tangential terms are in $L^2$ by the difference quotient estimates. Weak uniqueness for the shifted transverse operator identifies the constructed strong solution. The same estimate on a fixed collar gives continuity for smooth parameter changes. The $g_i$ vanish linearly at the seam with bounded first derivatives by the exterior expansion, so their zero extensions onto $I$ belong to the Dirichlet trace space.

Suppose a nonzero combination $h$ of the $g_i$ annihilates the whole doublet in (O.11). By the Dirichlet Fredholm alternative there exists a real $Y$ satisfying
$$
      (\Delta+1)Y=0,\qquad Y|_I=0,\qquad Y|_\Sigma=h .
$$
Indeed lift these data and test the resulting zero-trace forcing against the doublet. Its compatibility conditions are precisely the two pairings with $h$. One may choose $Y$ even in the even geometry. For a normalized doublet vector $\psi$ transported along a preserving curve of buried speed $f$, the derivative of the corresponding pairing is
$$
             \frac{d}{d\tau}\bigg|_0
               \int_\Sigma h\,\partial_{\nu_Q}\psi(\tau)
              =-\int_I f\,p_\psi\,p_Y,\qquad
                  p_Y=\partial_{\nu_Q}Y|_I .                      \tag{O.12}
$$
The Eulerian derivative solves the homogeneous equation, has trace $-f p_\psi$ on $I$ and zero on $\Sigma$. Apply Green's identity with $Y$. One can differentiate the pairing by a lifting supported away from the compact control supports, hence the formula needs no variation of an edge normal trace. Adding a doublet vector to $Y$ has no effect along a preserving speed.

If the even column of $P$ vanishes, use $h=g_1$ and $\psi=\psi_+$, keeping $J$ for this step. Both columns then vanish by parity, and $h$ is nonzero by (O.5). If every even preserving speed gave zero in (O.12), the linear functional on even speeds would factor through the two diagonal constraints. All products in this relation are even, so
$$
                        p_+p_Y=A p_+^2+B p_-^2
$$
pointwise on the open buried wall. At a zero of $p_+$ with $p_-\ne0$ we get $B=0$. Consequently $Y-A\psi_+$ has zero Cauchy data on an open patch and vanishes in $Q$, contradicting $h\ne0$. Thus an arbitrarily small preserving even change gives a nonzero even column. The point on the mirror plane with $p_-=0$, $p_+\ne0$ persists by parity and smooth dependence near that point.

The odd column still vanishes. Take $h$ from the nontrivial left kernel and now let $\psi=\psi_-$, admitting all compact buried speeds preserving the full symmetric matrix to first order. The same argument would give
$$
                  p_-p_Y=A p_+^2+B p_+p_-+D p_-^2
$$
if the derivative vanished for all these speeds. The point with $p_-=0$, $p_+\ne0$ forces $A=0$. On a patch with $p_-\ne0$ this gives the Cauchy data of $B\psi_++D\psi_-$ for $Y$, again impossible. Some actual preserving curve therefore has nonzero derivative of the odd column against the left kernel. At the rank-one matrix with nonzero even column this is a nonzero determinant derivative up to a fixed nonzero scalar. Taking a sufficiently small nonzero step proves (O.11). Independence of the real data used in this argument follows from (O.5).

Small further general smooth changes preserve the open determinant condition after full retuning by continuity of the cluster and pressure. One may also see continuity of (O.11) under $C^1$ pullback convergence of the chamber if the zero-extended pressures converge in the pulled-back $H^{1/2}$ trace norm. Use a fixed bounded trace lifting and the weak eigenfunction identity to evaluate the pairing. This completes the refinement. In particular (O.11) precludes exclusion solely by a rank argument, while the degree-ten test still excludes the entire fixed-envelope family.


# Effect of an exterior annulus on the physical free coefficients

## P1. Statement

We retain the model, $W$, $H$, $c=c_2$ and the reflected, five-jet-fixed edge of Theorem O and the expansion theorem E. Put
$$
 L_0=1+b^{-2}(\partial_\theta^2+1/4),\qquad m=6,10,14,\ldots,\qquad
 \sigma=\sin(m\pi/4).
$$
The letter $m$ here is the degree of a free exterior amplitude. Thus $m+4$ is the order at which that amplitude participates in the next obstruction. Use the log-degree-zero center normalization of Theorem E even in the presence of earlier logarithms. All coefficients come from the outgoing solution with the prescribed incident wave.

Choose a real bump $\chi\in C^\infty_c(1,2)$ such that
$$
                   \int s^{-m}\chi(s)\,ds=0,\qquad
                   \int s^{2-m}\chi(s)\,ds=1.                    \tag{P.1}
$$
Two bumps in disjoint subintervals suffice by the strict increase of $s^2$. For a real smooth periodic $D(\theta)$ change the positive arm and its mirror by changing the positive argument part of $H$ to
$$
          H_\lambda(u,\theta)=H(u,\theta)+\lambda F_\delta(u,\theta),
       \qquad F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta).
                                                                    \tag{P.2}
$$
The buried arm is unchanged. For each fixed $\delta$ this motion is flat at the seam.

**Lemma P.** For $\delta\downarrow0$ and $\lambda$ in any fixed bounded interval, the lower free coefficients $c_l$, $l<m$, change by $o(1)$, and
$$
 \begin{split}
 c_m[H_\lambda]-c_m[H]
    &=\lambda\,{\cal D}_m(c,D)
       +{\bf1}_{m=6}\lambda^2 \kappa\,cD^2+o(1),\\
 {\cal D}_m(c,D)&=-\frac{8\sigma}{\pi}
        \left\{\frac{L_0(cD)}{4(m-1)}-\frac{D L_0 c}{12}\right\}.
 \end{split}                                                        \tag{P.3}
$$
Here $\kappa$ is real. Remainders are small in every fixed $C^j(S^1)$ and after one $\lambda$ derivative. The assertion also holds for a baseline varying with $\lambda,\delta$ in fixed smooth charts and tending to a fixed smooth baseline in every required finite norm, including its first two parameter derivatives. In this version the coefficients on the right are evaluated at the varying baseline and a derivative differentiates both the baseline and the annular motion. Only finitely many chart and parameter derivative bounds are needed for any given output norm.

The quadratic term is relevant at $m=6$ but makes no contribution to the projection by $\Im(\bar c\,\cdot)$. In particular
$$
 \Im(\bar c\,{\cal D}_m(c,D))
   =-\frac{4\sigma}{\pi(m-1)b^2}
        \bigg(\omega D'-\frac{m-4}{6}\omega'D\bigg),
                \qquad \omega=\Im(\bar c c').                      \tag{P.4}
$$
This identifies a transport coefficient different from that of a direct jet in the order $m+4$ trace.

## P2. Bounds for localized perturbations

First hold the baseline fixed. In its flattened collar coordinates $(U,A,\theta)$ of E, namely $u=U+H(A,\theta), a=A+H(U,\theta)$, implement (P.2) by
$$
        (u,a)\longmapsto
       \big(u+\lambda F_\delta(A,\theta)\beta(U/\delta),
             a+\lambda F_\delta(U,\theta)\beta(A/\delta)\big),
$$
where $\beta=1$ near zero, supported in $[0,1/2)$ on the nonnegative axis. The angular variable is unchanged. Denote the displacement per unit parameter by $V$. Its support lies at $c_0\delta<r<C_0\delta$ for fixed constants $0<c_0<C_0$ and $r^2=u^2+a^2$. The first derivatives are $O(\delta^{m-4})$, also with any fixed number of $\theta$ derivatives in these charts. The scaled derivatives $\delta\partial_U,\delta\partial_A$ preserve all these bounds. Use the weighted equation (E1) in this collar. One can realize it in the global weak problem by conjugating with the factor $\sqrt{\rho/b}$ near the seam, continued as a smooth positive multiplier equal to one away from the seam and near the enclosing sphere. The change in the weak problem is entirely local.

Pull the perturbed field back by this displacement. For a complex perturbation parameter $z$ in $|z|\le \epsilon\delta^{4-m}$, $\epsilon$ sufficiently small, the pulled-back operator is an analytic small perturbation of the baseline by the Jacobian formulas. For real parameters it is the exact exterior equation. As in O2, the truncated outgoing inverse is uniformly bounded and the incident datum on the enclosing sphere does not change. The unperturbed field and all its tangential derivatives have $H^1$ norm $O(\delta^2)$ on the perturbation shell by the leading degree in E. It follows that the difference of the pulled-back fields has $H^1$ norm $O(\delta^2)$ throughout the truncated domain on this parameter disk. The same holds after any fixed number of angular derivatives in a smaller fixed collar. In fact the right side of the difference equation is the changed form acting on the old field, supported on the shell, with angular derivatives bounded by $C_j\delta^2$ as divergence-form data. Apply angular difference quotients in the baseline chart as in (E10). The coefficient commutators are bounded uniformly in $\delta$ since only angular derivatives of first derivatives of the displacement occur, and the localized energy estimate closes by induction.

Let $Y_j^{\rm mat}$ be the coefficient of $z^j$ for $j\ge1$, with no extra factorial. Cauchy's estimates give
$$
        \|Y_j^{\rm mat}\|_{H^1}\le C(C'\delta^{m-4})^j\delta^2       \tag{P.5}
$$
and the corresponding estimates with finitely many angular derivatives in the collar. The same estimates hold in every fixed scaled $C^k$ on enlarged shells containing the motion and bounded away from the edge in scaled variables. To see this, on such shells scale both transverse variables by $\delta$ and retain $\theta$. Transverse gradient energy is invariant and the transverse $L^2$ bound follows from angular-section Poincaré in the wedge using the zero wall traces. The equation there has uniformly elliptic transverse principal part with bounded scaled derivatives. Tangential and mixed terms can be moved to the right as in (E11) using the already obtained angular bounds. The coefficients are uniformly smooth in the scaled variables, even on the parameter disk after taking $\epsilon$ small. The source for the pulled-back difference has the same scaled smooth bounds of order $\delta^2$ by E. The strip estimates of (E11), differentiation along the sides and solution for the normal second derivative give the stated bounds on smaller shells. The estimates are uniform up to their smooth faces. Cauchy's formula applies first in the energy topology and yields the stronger bounds by the local estimates or weak integration of the uniformly bounded derivatives.

The Eulerian first and second coefficients $Y_1,Y_2$ equal the material ones off the support and satisfy
$$
 \begin{split}
    Y_1&=Y_1^{\rm mat}-V\cdot\nabla W,\\
    Y_2&=Y_2^{\rm mat}-V\cdot\nabla Y_1-\tfrac12 V^{\mathsf T}\nabla^2 W V .
 \end{split}
$$
All derivatives here are in $(u,a)$ at fixed $\theta$. Thus (P.5) and the scaled shell bounds persist for $Y_1,Y_2$, by the scaled bounds on the original field. Each solves (E1) on the baseline domain in the collar. Differentiating the exact Dirichlet trace gives on the positive face
$$
 Y_1=-F_\delta W_a,\qquad
 Y_2=-F_\delta (Y_1)_a-\tfrac12 F_\delta^2 W_{aa},                   \tag{P.6}
$$
and the reflected formulas hold on the other face. In particular the coefficients of these Eulerian fields at the seam are identical to those of the material derivatives there. The equalities use deformation by the straight graph displacement (P.2), with no alteration of the incident field.

We record a direct consequence of the strip proof for extracting coefficients close to the edge. Suppose an even field $Y$ solves (E1) on $r<c_0\delta$, has zero wall traces there, and the energies of the requisite flattened angular derivatives are bounded in norm by $E_0$. For $l\le m$ the extracted free amplitudes satisfy
$$
             \|c_l[Y]\|_{C^k}\le C_k\delta^{-l}
                         (1+|\log\delta|)^N E_0                    \tag{P.7}
$$
for a finite $N$ depending on the extraction order. Indeed rescale $r=\delta R$. The rescaled graph $H(\delta s,\theta)/\delta$ is uniformly smooth in the required finite norms. The scaled equation has angular and potential operator $\delta^2 L(\delta T)$ where $T=t/\delta$. No inverse power of its angular coefficient is needed. The input to (E11) is provided directly by the assumed tangential energy, and the strip equation and all subsequent estimates in E use only transverse ellipticity and upper bounds for the other coefficients. The transformed scaled $L^2$ bound in the inner collar follows from the zero-trace Poincaré inequality in angular sections as above. Thus all scaled log coefficients through degree $m$ are bounded by $C_k E_0$. Undoing $\log r=\log\delta+\log R$ gives (P.7).

Apply (P.7) to (P.5), or to the Taylor remainder by summing the energy estimates on $|z|$ bounded. For $l\le m-4$ all changes are $O(\delta^2(1+|\log\delta|)^N)$. At $l=m$, terms from order two on are $O(\delta^{m-6}(1+|\log\delta|)^N)$ and from order three on $O(\delta^{2m-10}(1+|\log\delta|)^N)$. These estimates allow one derivative on bounded parameter intervals. It remains to calculate the linear term at all $m$ and the quadratic term at $m=6$.

## P3. A local singular test with an integrable residual

For any smooth periodic test $\psi(\theta)$ construct a local even function $K$ with zero face traces, supported in the collar, starting as
$$
 K=r^{-m}\psi\cos(m\varphi)+
 r^{2-m}\left(\frac{L_0\psi}{4(m-1)}\cos(m\varphi)
              -m h_3\psi\cos((m-2)\varphi)\right)
           +O_{\rm ann}(r^{3-m}(1+|\log r|)^N).                    \tag{P.8}
$$
Here $\varphi=\arg(t+ix)$ and $h_3=1/(4b^2)$. The residual $(\Delta_{t,x}+L(t))K$ is in $L^2$ in the collar. To construct $K$, use the angular recurrence (E13) from degree $-m$ through degree $2$. There is no degree $1-m$ correction since the faces have no quadratic wall term and the first lower-order operator is of relative degree two. The particular coefficient at $2-m$ follows from $(2-m)^2-m^2=-4(m-1)$. The leading wall error at that order is $\sigma m h_3\psi$ and $\cos((m-2)\pi/4)=\sigma$, giving the other term in (P.8). At higher orders the same polynomial-in-log recurrence works at negative resonant degrees by invertibility of $2l+\partial_{\log r}$ on polynomials for $l\ne0$. Degree zero has no Dirichlet angular kernel. Choose any fixed zero convention for free terms. Subtract the remaining equal traces on the two actual faces as a function of $(r,\theta)$ constant in $\varphi$. These traces are $O_{\rm ann}(r^3(1+|\log r|)^N)$ since the two faces can be parametrized by $r$. A smooth radial cutoff then gives the claimed test. Its residual is $O_{\rm ann}(r(1+|\log r|)^N)$ near zero. All these constructions are linear combinations of finitely many $\theta$ derivatives of $\psi$ with smooth coefficients away from the edge and the indicated bounds after fixed angular differentiations of the coefficients.

For $Y=Y_1,Y_2$ apply Green's identity on a collar cut at $r=\epsilon$, with volume $du\,da\,d\theta$ in (E1) and bilinear pairings. The conormal on the positive arm times the coordinate measure is $(H_u\partial_u-\partial_a+\rho^{-2}H_\theta\partial_\theta)\,du\,d\theta$. Since $K$ vanishes there, its conormal is $-(1+H_u^2+\rho^{-2}H_\theta^2)K_a$ in this measure. The two arms contribute equally. At the inner cylinder the constant term involving $c_m[Y]$ in the integral of $K\partial_\nu Y-Y\partial_\nu K$ is
$$
 -2m\int_{-\pi/4}^{\pi/4}\cos^2(m\varphi)\,d\varphi
             \int \psi c_m[Y]\,d\theta
                   =-\frac{m\pi}{2}\int\psi c_m[Y]\,d\theta .
$$
All other constant terms are finite differential pairings with free coefficients of strictly lower degrees. Indeed insert E through order $m$ and (P.8) with its finite continuation, expanding the angular endpoints at $r=\epsilon$. The only occurrence of $c_m[Y]$ uses the leading term of $K$ and the constant endpoints. Powers below zero or logarithms at exponent zero cancel in the integrated identity since the remaining integrals have limits. The contribution of all other constant terms tends to zero with $\delta$ by (P.7). The bulk residual paired with $Y$ tends to zero by (P.5). Therefore
$$
 \int\psi c_m[Y]\,d\theta=
        \frac4{m\pi}\int Y(u,H,\theta)K_a(u,H,\theta)
                     (1+H_u^2+\rho^{-2}H_\theta^2)\,du\,d\theta+o(1).
                                                                    \tag{P.9}
$$
Here the error is small in any fixed $C^j$ as a function paired against $\psi$. For the finite lower terms integrate derivatives of $\psi$ by parts on the circle and use (P.7) at higher angular orders. For the bulk residual first pull the integration back to the fixed quadrant, transfer the finite angular derivatives of $\psi$ there and use Cauchy–Schwarz, (P.5) and angular Sobolev embedding. This gives the bound directly in the indicated strong norms.

On the true positive wall,
$$
 \begin{split}
 K_a&=m\sigma u^{-m-1}
        \left(\psi+\frac{u^2L_0\psi}{4(m-1)}
              +O(u^3(1+|\log u|)^N)\right),\\
 W_a&=2cu-\tfrac16 u^3 L_0 c+O(u^4),\qquad W_{aa}=O(u^2).
 \end{split}                                                        \tag{P.10}
$$
Indeed the angular derivative of the last cosine in (P.8) vanishes on the straight face, and evaluation of the leading derivative at $a=H=O(u^3)$ instead of zero gives only relative order four because the leading harmonic is odd across the straight face. For $W$ the degree-three term vanishes and degree four is
$$
       -\tfrac1{12} L_0 c\,r^4\cos(2\varphi)+2c h_3 r^4\cos(4\varphi).
$$
The second term has zero normal derivative at the straight face. These formulas prove (P.10).

Substitute $Y_1$ from (P.6) into (P.9), noting the metric factor is $1+O(u^4)$. The order $\delta^{-2}$ term vanishes by the first moment in (P.1), there is no order $\delta^{-1}$, and the next term is
$$
    -\frac{8\sigma}{\pi}\int D\left(
                     \frac{c L_0\psi}{4(m-1)}
                    -\frac{\psi L_0 c}{12}\right)d\theta .
$$
Moving $L_0$ onto $cD$ gives the first linearly varying term of (P.3). The shell remainder in (P.10) contributes $O(\delta(1+|\log\delta|)^N)$ with any prescribed number of angular derivatives after the same integrations by parts.

## P4. The real quadratic correction

Let $m=6$. On compact meridian annuli in scaled variables $s=u/\delta,\ v=a/\delta$ the functions $\delta^{-4}Y_1$ converge, up to the moving sides and with every fixed number of derivatives in scaled charts, to
$$
                        c(\theta)D(\theta)\,{\cal U}(s,v) .
$$
The real function $\mathcal U$ is harmonic on the positive quadrant, has finite transverse Dirichlet energy, and traces $-2s\chi(s)$ and its reflection. In fact the estimates of P2 give local smooth compactness on the annuli containing the displacement. On any other fixed scaled annulus the same estimates follow from (P.5) and the scaled transverse equation on a larger annulus with zero traces, or with traces given by (P.6) using a smooth lifting. The transverse $L^2$ bound on annuli with nonzero trace follows by subtracting the displayed displacement term $V\cdot\nabla W$ from the zero-trace material coefficient. The coefficients of the meridian equation tend to those of the flat Laplacian, with the other terms suppressed by $\delta^2$. The boundary limit follows from (P.6) and (P.10). The total transverse gradient energy in the limit is finite by (P.5) and scaling, also at each $\theta$ by the angular estimates.

For existence of the finite-energy profile, lift the indicated compact traces in an annulus and solve for the zero-trace correction on the infinite strip in $\log\sqrt{s^2+v^2}$ and the polar angle. Dirichlet energy is invariant under these coordinates and angular Poincaré gives coercivity. Uniqueness of a finite-energy solution follows by the same argument for the difference, which lies in $H^1$ on the strip by Poincaré. This proves convergence of the entire scaled family. In particular on the moving positive wall
$$
      \delta^{-3}(Y_1)_a(\delta s,H(\delta s,\theta),\theta)
            =cD\,{\cal U}_v(s,0)+o(1)
$$
on the support of $\chi$. In (P.6) the $W_{aa}$ term is $O(\delta^8)$. Thus (P.9) for $Y_2$ gives precisely the additional term in (P.3) with
$$
             \kappa=-\frac{4\sigma}{\pi}
                         \int s^{-7}\chi(s){\cal U}_v(s,0)\,ds
                    \in\mathbb R.                                 \tag{P.11}
$$

Finally consider varying baselines as in P1. Label the baseline parameter separately by $\tau$ while taking the Taylor expansion in the annular amplitude $z$. Throughout P2–P4 the estimates at the indicated sizes, before passing to limits, hold also with up to two derivatives in $\tau$ in fixed flattened coordinates. For precision, the unperturbed family and its derivatives are bounded in energy by differentiating the truncated inverse in fixed charts. Estimates in E for the coefficients and scaled strip remainders can be differentiated with respect to smooth charts. One way to see the bounds is to extend the baseline graph in a small complex ball of the required finite mixed norm, use the accretive strip estimates and analytic substitutions in the proof of E, and apply Cauchy's estimates. The same reasoning applies to (P.7) using the rescaled collar. The small size on the perturbation shell persists for the unperturbed fields and their derivatives by the degree-two start in E. For (P.5) pull back simultaneously by the baseline chart and the shell motion above. Even on its complex amplitude disk, the changed form, minus the baseline form, and its baseline derivatives have bounded coefficients supported on a fixed scaled shell, since the motion was defined in the baseline coordinates. Differentiating the inverse difference equation therefore retains the $O(\delta^2)$ energy bound. With the angular difference quotients and scaled shell estimates already proved, this gives the same bounds for derivatives through order two in $\tau$. Equivalently all the bounds through (P.7) before taking real angular projections hold on a small complex baseline neighborhood. The shell cutoffs are functions of the fixed chart variables, and the chosen baseline inverse stays invertible there.

The Green identity (P.9) is only needed on real baselines. Its lower and bulk terms and (P.10) have the same derivative bounds by the explicit finite constructions and integration in the baseline charts. The sole compactness limit in P4 holds in $C^1$ of the real baseline parameter by the two-derivative bounds and uniqueness of the limiting profile. For example every subsequence admits a further subsequence converging on compact scaled annuli with one parameter derivative by the uniform estimates and Arzelà–Ascoli. Its values are fixed by the preceding uniqueness argument, hence so is its derivative. Take $\tau=\lambda$ in the real family after evaluating the Taylor expansion at $z=\lambda$. This proves the varying-baseline statement. Formula (P.4) follows from $\Im(\overline c\, c'')=\omega'$.


# Simultaneous removal of the exterior logarithms on the whole circle

## C1. What is being solved

Throughout this chapter a wall change means a change of the actual material and of the reflected material. We always solve the physical exterior problem again. We use the actual edge expansion E, the trace identities (T3), (T6), (T7), and Lemma P on annular changes. The circle radius $b$, the incident coefficient, frequency and direction, and the five-jet of $H$ are fixed.

**Theorem C.** Let the positive arm of a smooth one-seam pair have the fixed five-jet of O1, let the outer envelope be $J$-symmetric, and suppose its true free coefficient $c=c_2$ satisfies
$$
  \min |c|>0,\qquad
       \min\big|\Im(\bar c c')/\sin\theta\big|>0                   \tag{C.1}
$$
with the smooth extension at the endpoints. There exist arbitrarily small $C^2$ changes, in a prescribed seam collar and preserving that five-jet, making the *actual* exterior field have no logarithms of any order along the entire seam. The two sides of the changed $A$-wall join smoothly. The sixth wall jet is unchanged. The changes of $c$ can be made arbitrarily small in any prescribed finite angular norm. For each $n=10,14,\ldots$ one can instead arrange that degree $n$ is the first genuine logarithmic degree.

In particular, starting from the construction of Theorem O, one can arrange all the following simultaneously in the all-order statement, or at each indicated first logarithmic degree.

* The new pair is legal, has just the one visible crossing circle, no hidden common fluid, positive asymmetric volume and a connected difference chamber.
* The outer envelope has no rotational open patch, and the real leading pressure directions retain (O.5)–(O.6).
* The complete Dirichlet spectrum at one on the chamber is precisely a doublet, with the two real pressure projections forming an invertible matrix (O.11). Only the outer envelope need remain $J$-symmetric when imposing this last condition. The buried adjustments do not affect the exterior.

Absence of all exterior logarithms gives smooth one-sided exterior jets by E. This theorem imposes neither full Cauchy matching on the exposed face nor the vanishing of the Robin loss. In particular no extension across the whole face is inferred from the edge jets.

## C2. A real transport equation with one scalar compatibility condition

Let $m=6,10,14,\ldots$, $n=m+4$, $\gamma=m/6$. We use even circle functions for the $J$-symmetric geometry. Put $\omega=\Im(\bar c c')$. This is odd under $\theta\mapsto-\theta$ and by (C.1) has just two zeros, simple at $0,\pi$. For even $F$ define
$$
 \ell_\omega(F)=\operatorname{FP}\int_0^\pi
                           \frac{F}{\omega|\omega|^\gamma}\,d\theta .
                                                                    \tag{C.2}
$$
The finite part subtracts the diverging powers at the two endpoints, using the ordinary distance to each endpoint. An integral value by this convention is equivalent to the constant term after separate cutoffs tend to zero. There are no logarithmic endpoint integrals because $\gamma=1+2j/3$ for $j\in\mathbb N_0$, and an integral $\gamma$ is always odd, while the Taylor indices of the smooth factors at the endpoints are even.

For integer $q>\gamma$ the equation
$$
                      \omega f'-\gamma\omega'f=F                   \tag{C.3}
$$
has an even $C^q$ solution exactly when $\ell_\omega(F)=0$, for $F\in C^q$ even and $\omega\in C^{q+1}$ odd as above. The solution is unique. Indeed on the open interval $(f/|\omega|^\gamma)'=F/(\omega|\omega|^\gamma)$. At the left endpoint $x=\theta$ write $|\omega|=x w(x)$ with $w>0$ even, and $B=F/(\operatorname{sign}(\omega)w^{1+\gamma})$. The unique branch with even regularity there is
$$
 f(x)=w(x)^\gamma\left[
          \sum_{0\le j<q,\ j\ {\rm even}}\frac{B_j x^j}{j-\gamma}
          +\int_0^1 t^{-1-\gamma}\big(B(tx)-P_{q-1}B(tx)\big)\,dt
                              \right] .                             \tag{C.4}
$$
Here $P_{q-1}B$ is the Taylor polynomial and $B_j$ its coefficients. After $l\le q$ derivatives the differentiated remainder is bounded by a constant times $\|B\|_{C^q} t^q x^{q-l}$ before multiplication by $t^{-1-\gamma}$. Thus the solution is bounded in $C^q$. The other homogeneous branch, a nonzero multiple of $|\omega|^\gamma$, has no even $C^q$ extension. At the right endpoint use $x=\pi-\theta$ and a reversed sign for $B$. Agreement of the two primitives is exactly (C.2) equal to zero.

These operations are real analytic in the stated norms locally, by the formulas, bounded division of odd functions by the endpoint variable with loss of one derivative, and smooth pointwise powers of positive functions. To define an analytic solution map for general right sides, choose a smooth nonnegative nonzero $\eta$ compactly supported in $(0,\pi)$, extended evenly to the circle. Apply (C.4) and the interior primitive to
$$
                F-\eta\,\ell_\omega(F)/\ell_\omega(\eta) .
$$
Denote the result by $\mathcal S_\omega F$. This map is consistent as $q$ increases, by uniqueness of the even solution for the corrected right side.

## C3. The missing scalar is supplied by an actual annulus

At a step $m$ write $T$ for the formal order $n=m+4$ polynomial obstruction using the actual free coefficients through $c_m$ and the specified wall jets, before adding two direct changes
$$
                    \Delta h_{m+1}=f,\qquad \Delta h_{m+3}=g .
$$
In taking the direct changes, keep the physical coefficients at their values for the *changed* shape. In other words, use the same coefficient list to evaluate both polynomials. For intermediate data where earlier rows may not vanish, one may simply define the polynomial by the ordinary recursion omitting logarithmic additions at all lower resonant degrees. Whenever the lower rows vanish this is the actual obstruction by E. The high-jet trace identity (T6) is algebraic in this polynomial, or follows by subtracting the recursions at fixed lower degrees. The order $n$ row is
$$
             T+\Lambda_m(f)+2cg=0,\qquad
             \Lambda_m(f)=\frac{L_0(cf)}{2(m+3)}-\frac{f L_0c}{6}.
                                                                    \tag{C.5}
$$
By (T7), for data held fixed the row is equivalent to the following three real equations, two of them function-valued,
$$
 \begin{split}
        &\ell_\omega(F)=0,\qquad
                    F=-(m+3)b^2\Im(\bar c T),\\
        &f=\mathcal S_\omega F,\qquad
        g=-\frac{\Re\{\bar c(T+\Lambda_m(\mathcal S_\omega F))\}}
                       {2|c|^2}. 
 \end{split}                                                        \tag{C.6}
$$
This recovers both real phases. In (C.6) the data will themselves depend on the unknowns through the full exterior problem and through the recorrection of earlier rows.

Take the annulus (P.2) with a real $D$ compactly supported in $(0,\pi)$ and extended evenly. Assume for the moment that any correction of earlier rows amounts to a smooth baseline converging to the starting shape as $\delta\downarrow0$, also with two derivatives in the bounded amplitude parameter $\lambda$. We justify that assumption below. Set the two high-jet displacements to zero in the physical shape for the moment. By (T3) the coefficient multiplying $c_m$ in $T$ is the nonzero real constant
$$
              \beta_m=\sigma\frac{m(m-2)(m+6)}{120b^2(m+1)(m+3)}.
$$
The lower physical coefficients and all wall jets through $m+3$ converge to their starting values by Lemma P and the baseline assumption. Equations (P.3)–(P.4) give, with subscript $0$ for the starting data,
$$
 \ell_\omega(F)=\ell_{\omega_0}(F_0)+
      \lambda\frac{4\sigma(m+3)\beta_m}{\pi(m-1)}\,
        \ell_{\omega_0}\left(\omega_0 D'
                          -\frac{m-4}{6}\omega_0'D\right)+o(1)      \tag{C.7}
$$
in $C^1$ of the bounded amplitude parameter. In particular at $m=6$ the quadratic term of (P.3) drops out of this projection. The coefficient in the last functional equals
$$
   \ell_{\omega_0}\left(\omega_0D'-\frac{m-4}{6}\omega_0'D\right)
       =\frac23\int_0^\pi D\frac{\omega_0'}{\omega_0}
                                      |\omega_0|^{-\gamma}\,d\theta,
                                                                    \tag{C.8}
$$
by ordinary integration by parts on the compact support. Choose $D$ of one sign supported where $\omega_0'/\omega_0$ has a strict sign, possible near a simple endpoint. We have obtained a nonzero scalar slope. Take a finite interval centered at the root of the limiting affine function. For sufficiently small positive $\delta$ the exact scalar equation has an interior simple root. No uniform bound on these intervals as $m$ increases is needed.

## C4. Extensions of real jets and the finite correction chart

Here we prove the recorrection assertion required above and show that (C.6) holds with the two direct changes physically implemented. Work on a fixed small collar of the *whole* $A$-wall in the graph coordinate $u$, using functions supported inside it. For $k,s$ nonnegative integers use the mixed norm $C_u^k C_\theta^s$ of all derivatives through the indicated orders. The even symmetry in $\theta$ is imposed on every perturbation. To implement a degree $r$ jet $v(\theta)=\sum_{l\ge0}v_l\cos(l\theta)$ put
$$
        \mathcal E_r^\tau v
            =u^r\sum_{l\ge0} v_l\cos(l\theta)
                     \zeta((1+l)^B u/\tau),                       \tag{C.9}
$$
where $\zeta$ is smooth even, one near zero and supported in $(-1,1)$. Here $B$ is a positive integer fixed at the given step and $\tau>0$ is small. For smooth input the result is smooth, with just the one nonzero Taylor coefficient $v$ in degree $r$. This follows by uniform termwise differentiation of every finite order, since the Fourier coefficients decay faster than any polynomial. This definition implements both sides of the seam and has no separate junction error.

The general estimate needed below is
$$
 \|\mathcal E_r^\tau v\|_{C_u^k C_\theta^{s+L}}
        \le C\,\tau^{r-k}\|v\|_{C^s}
       \quad(k<r,\ B(r-k)>L+1,\ 0<\tau<1).                        \tag{C.10}
$$
Each term with $i\le k$ radial derivatives uses the factor $\big(\tau/(1+l)^B\big)^{r-i}$, and $|v_l|\le C_s(1+l)^{-s}\|v\|_{C^s}$. This proves (C.10). Conversely for a previously fixed extension with $B,\tau$ fixed, any output norm $C_u^k C_\theta^{s+L}$ is bounded from $C^{s+L'}$ with a fixed loss $L'$ independent of $s$. One can take $L'=L+B\max(k-r,0)+2$. These two estimates permit later steps to use higher radial derivatives of earlier charts without a loss increasing with the angular index.

We give the precise induction assertion. At the end of step $m$ the actual smooth graph $H^{[m]}$ has all rows through $m+4$ zero. There is a correction map $R_m(X)$, $R_m(0)=0$, consisting of a finite list of amplitudes for previously chosen annuli and functions for previously chosen extensions (C.9), including those of this step. We also use $R_m$ to denote their combined graph displacement. For every sufficiently small smooth extra displacement $X$ with zero jets through $m+3$,
$$
                        H^{[m]}+X+R_m(X)                          \tag{C.11}
$$
again solves the rows through $m+4$. The size required of $X$ is smallness in a fixed finite norm only. For each $s\ge s_m$, the map to the coefficient list (circle functions in $C^s$ and finitely many scalars) is locally real analytic on inputs of finite $C_u^m C_\theta^{s+L_m}$ norm inside a fixed neighborhood of zero in the *base* norm $C_u^m C_\theta^{s_m+L_m}$. The integers $s_m,L_m$ are fixed during the step. Larger angular norms need not be small. The formulas for different $s$ agree.

For this assertion allow Banach inputs $X$ with zero jets through $m$ only. In the equations used to define the correction, direct changes of higher Taylor coefficients of $X$ are labeled zero, whether or not those coefficients exist. This defines analytic auxiliary maps without making any Taylor claim for low-regularity inputs. The input $X$ is always included in the *physical graph* used to extract $c_l$, $l\le m$, for which $C_u^m$ and enough angular derivatives suffice by E. Direct jets of the controlled extensions are likewise recorded by their indicated labels. For a smooth $X$ with zero jets through $m+3$, all labels agree with the true jets after the solution is shown smooth. Only this latter case is used to assert the physical conclusion (C.11).

### Induction step

At $m=6$ there is no older chart or previous nonautomatic row. Otherwise set $p=m-4$ and take the old chart at $H^{[p]}$, writing $R_p$ for its combined correction. At the first step write $H^{[p]}$ for the given starting graph and $R_p=0$. Put
$$
 \begin{split}
      Y&=X+\lambda F_\delta+\mathcal E_{m+1}^\tau f+
                                       \mathcal E_{m+3}^\tau g,\\
      H_{\rm real}&=H^{[p]}+Y+R_p(Y). 
 \end{split}                                                        \tag{C.12}
$$
The two extensions use a new $B$ chosen below. When $\tau=0$ in the auxiliary formulas the extensions are the zero operators into $C_u^m$, and their direct jet labels in (C.5) remain $f,g$. For $\tau>0$ they are actual two-sided wall motions.

First set $X=0,\tau=0$. If $p\ge6$ then $\|\lambda F_\delta\|_{C_u^p C_\theta^s}=O_s(\delta)$ for every fixed $s$ on bounded $\lambda$ intervals, also under two amplitude differentiations. The correction $R_p(\lambda F_\delta)$ converges to zero in every required finite mixed norm, with the same parameter differentiability, by the old chart and the fixed-extension bounds after (C.10). This proves precisely the baseline assumption of C3, since
$$
          H_{\rm real}=(H^{[p]}+R_p(\lambda F_\delta))+\lambda F_\delta .
$$
The earlier equations hold for this real geometry before the provisional new jet labels are used. A change of direct jets of degrees $m+1,m+3$ cannot affect the earlier polynomial rows at fixed physical coefficients.

Consequently choose a finite small $\delta$ and a simple root $\lambda_*$ in (C.7). At this fixed $\delta$ use (C.6) to obtain smooth $f_*,g_*$. All inputs other than the direct labels in (C.6) at $\tau=0$ are independent of $f,g$. We next justify in detail the regularity of the full system with nonzero $\tau$.

At the input $Y$ in (C.12) form the actual coefficients through $m$ from $H_{\rm real}$, and use the old control list for the lower direct jets of $T$. Include the starting jets unchanged at the new controlled degrees when computing $T$, since the new direct terms are separately included by (C.5). Old extensions have their single nonzero jet at lower degrees, and annuli have zero jets. The map from $Y$ to this data, followed by the right sides in (C.6) including the scalar functional, sends
$$
          C_u^m C_\theta^{s+L_m}\longrightarrow
                      C^{s+1}\times C^{s+1}\times\mathbb R          \tag{C.13}
$$
locally analytically for $s\ge s_m$ sufficiently large and a finite loss $L_m$ independent of $s$. In this assertion $Y$ is regarded as a graph input, with no direct labels at the new degrees and zero jets through $m$. Here are the bounds behind (C.13).

1. Use $q=s+3>\gamma$ in the transport solve of C2. It suffices to control $T$ in $C^{s+3}$ and $c$ in $C^{s+5}$. Indeed this gives $\omega$ in $C^{s+4}=C^{q+1}$ and covers the derivative lost in division by the endpoint variable in C2. Hence $\mathcal S_\omega F$ is controlled in $C^{s+3}$, and computing the new $g$ uses two derivatives of $\mathcal S_\omega F$. The polynomial recurrence through $n$ uses a finite number of angular derivatives of the free coefficients and wall jets, bounded for instance by $2n$ as each recursion uses at most two additional derivatives. Thus $C^{s+4+2n}$ on these data suffices.
2. By E the true extracted amplitudes need $C_u^m C_\theta^{s+4+2n+2m+6}$ on the graph, with the exterior field pulled back in the prescribed collar. The pullback is analytic by the exact exterior formulation of O2. On this fixed collar one may always use its displayed quadrant map in model units, since all perturbations are supported inside a smaller collar. The pullback outside uses transverse cutoffs as there.
3. For the old list, use the fixed-extension bounds after (C.10) with $k=m$ and the induction assertion for $R_p$. This uses at most a fixed further loss depending on $m$ and the old extensions, independent of $s$. Increase $L_m$ by this amount and by $L_p$ if needed. Increase $s_m$ to cover the earlier base indices. These estimates hold locally at every input at which the old base chart is defined, the graph stays close in the base norms required for the pullbacks, and (C.1) holds. Smoothness at higher orders uses the same physical inverse and only boundedness of each higher norm locally. The base neighborhood can be taken common to all higher indices.

In particular (C.13) holds in a neighborhood of the chosen input $Y=\lambda_*F_\delta$. The old chart's smallness condition is met in its lower-radial-order norm by choosing $\delta$ small. The $C_u^m$ norm of this finite annulus may be large. The actual exterior pullback requires smallness only in a Lipschitz displacement from the previously admissible structure, which follows here from $\delta^{m-4}\to0$ and the older corrections. The higher bounds in E are local finite bounds at this graph, without any uniformity as $\delta\to0$.

Choose $B>L_m+2$ in both new extensions so that (C.10) holds into the input space of (C.13). Take $X$ in $C_u^m C_\theta^{s_m+L_m}$ with the stated zero jets. Use the residuals $f$ minus its right side in (C.6), $g$ minus its right side there, and the scalar $\ell_\omega(F)$, on
$$
                       C^{s_m}_{\rm even}\times C^{s_m}_{\rm even}
                                                  \times\mathbb R .
$$
At $X=0,\tau=0$ the derivative in $(f,g,\lambda)$ is triangular, with identity on the two function components and a nonzero scalar derivative after them. The maps are analytic in the graph inputs and the unknowns. In this application one can regard the two extension operators themselves as bounded linear operator parameters with initial value zero. By (C.10) their norms into the required graph space tend to zero as $\tau\downarrow0$. The Banach implicit function theorem thus gives a solution near $(f_*,g_*,\lambda_*)$ for all sufficiently small $\tau>0$, analytic for $X$ in a base neighborhood of zero. No derivative of the cutoff as a function of $\tau$ at zero is needed.

Fix such a positive $\tau$. Formula (C.13) improves the angular regularity of each of $f,g$ by one derivative whenever $X$ has the stated higher regularity. Indeed if the unknowns are locally analytic in $C^s$ for inputs of finite $C_u^m C_\theta^{s+L_m}$ norm in the base neighborhood, use (C.10), (C.12), (C.13) and their actual equalities in (C.6) to get the same local analyticity in $C^{s+1}$ on inputs of the next regularity. The scalar has already been solved in the base norm. Induction gives every finite index on this same base neighborhood. All old coefficients inherit the required regularity by (C.12). Thus smooth $X$ gives smooth controls. For convergence as the extension operators go to zero at $X=0$, the same argument gives convergence in any fixed finite index at fixed $\delta$, by induction using (C.10) at that index. This avoids a smallness requirement for infinitely many operator norms simultaneously.

At $X=0$ set $H^{[m]}=H_{\rm real}$ in (C.12) with these solved controls. At other inputs subtract from the whole control list its value at zero, including the old corrections evaluated at the respective $Y$. This defines $R_m(X)$ in (C.11) with the asserted analytic bounds. If $X$ is smooth with zero jets through $m+3$, then $Y$ is smooth and has zero jets through the previous threshold $p+3=m-1$. Thus the old equations hold for $H_{\rm real}$ by the old chart. All labels at the present step are now true, so E and (C.5)–(C.6) give the actual new equation. This proves the induction assertion.

## C5. Smooth limit with the actual physical equations

At step $m$ the change $H^{[m]}-H^{[p]}$ can be made arbitrarily small in $C^{m-4}$, or in $C_u^{m-4} C_\theta^j$ for any fixed finite $j$. First, the bare annulus in (C.12) at $\tau=0$ has this bound of order $O_j(\delta)$, and the earlier corrections converge in every fixed smooth norm. The actual new $c$ approaches the old one in every prescribed finite angular norm by Lemma P. Then at the chosen finite $\delta$ let $\tau$ be small. The new extensions and the further changes of old corrections are small in the indicated norms by (C.10), the bootstrap just proved and the old chart. The new $c$ is close to the value at $\tau=0$ by E. There is no need to keep the cost small in the norm of the very highest new jet.

Carry this out for $m=6+4j$, $j=0,1,\ldots$, with summable bounds for $C^{m-4}$ changes and summable $C^2$ changes of $c$, imposing any desired additional finite angular order on $c$. Use sufficiently small totals for the geometry and (C.1). Smallness of $c$ in $C^2$ controls the endpoint ratios in (C.1) by evenness. Each individual graph remains smooth, and the graphs converge in $C^\infty$ since the controlled orders tend to infinity. They have the same five-jet and sixth coefficient. The positive-sided annuli and two-sided extensions in this process are changes of a single smooth wall and their limit is smooth across the seam. At every fixed degree the pulled-back outgoing fields converge locally in energy by continuity of the exterior inverse, and the free amplitudes converge in the required angular orders by E. Every finite row is exactly zero from its step on, hence also zero in the limit. The expansion E then gives ordinary Taylor polynomials of all orders and differentiated remainders, in particular smoothness up to the seam on the exterior side. This proves the first assertion in C1.

To arrange a specified first logarithmic degree $n=m+4$, first solve through degree $m$. At $m=6$ use the given automatic degree-six compatibility. Use the old chart with the extra displacement
$$
                X=\lambda u^{m+3}\zeta(u/\epsilon).
$$
It is small in $C_u^m C_\theta^j$ for every fixed $j$ and bounded $\lambda$, with size $O(\epsilon^3)$. The old correction if present tends to zero in every required fixed smooth norm. Thus $c_l$ through $m$ converge to the previous actual values while the only direct new jet is $\Delta h_{m+3}=\lambda$. By (C.5) we obtain
$$
                          T_n=T_n^{\rm old}+2\lambda c^{\rm old}+o(1).
$$
One of $\lambda=0,1$ gives an actual nonzero row for small finite $\epsilon$, while all earlier ones still vanish. This proves the additional finite-order assertion, with a real obstruction that excludes every smooth completion of the chosen exterior.

## C6. Keeping the geometric and spectral tests

Start at the $J$-symmetric Theorem O geometry with sufficient room in (O.5), with the two buried derivative tests of O8, and with an unaltered neighborhood of their test circle. All changes above can be made inside a smaller seam collar, leaving these buried neighborhoods untouched. Require small total $C^2$ cost and the indicated small $C^2$ cost for the free coefficient $c$. Then topology, clearance, (O.5)–(O.6), and the fixed full cluster neighborhood of O5 persist. At the end first restore the doublet in the even and odd sectors by buried changes as in O5. The derivative tests of O8 persist by local regularity away from the changes and energy convergence of the spectral projections. With the newly computed exterior pressure use O8 to restore the invertible projection by changing the buried side and dropping $J$ there. These operations leave all exterior compatibility equations untouched. There is no assertion of a uniform gap along an unbounded family with varying initial neck size or collar scale.

For completeness, the absence of any open rotational patch can also be preserved. Unlike finite-order strict tests, this need not follow merely from a small perturbation. We give the additional argument.

### Small effect of localized one-jet changes after correction

Fix one of the finite charts (C.11) at a smooth input in its base neighborhood. Consider a fixed open patch of the positive arm compactly contained away from the seam, also allowing its $J$-image. In that patch take a graph direction $X_\epsilon$ with prescribed bounded one-jets at finitely many distinct points, each component supported on a patch of diameter $O(\epsilon)$ around its point and its reflection. We take each as its affine jet times a rescaled cutoff, so its size is $O(1)$ and first derivatives are $O(\epsilon^{-1})$. At each fixed finite chart the derivative of its correcting coefficient list in this direction tends to zero in every fixed finite angular norm.

Here are details. First, for any fixed smooth current geometry the direct shape derivative of each true free coefficient in this direction is small in every fixed angular norm. Implement the graph motion by a three-dimensional displacement $V_\epsilon$ supported over the indicated patch in a tube of depth $O(\epsilon)$, in the graph direction, extended by an additional scaled transverse cutoff. Use the reflected displacements on the other patches. Its $H^1$ norm is $O(\epsilon^{1/2})$. Differentiate the pulled-back truncated problem with the incident wave unchanged. The derivative of the form applied to the base solution has dual norm $O(\epsilon^{1/2})$, since it involves only $V_\epsilon$, its first derivatives, and bounded field values and gradients on the fixed smooth patches. Hence the material derivative has that energy bound. It is a homogeneous field in an unchanged smaller seam tube, so E gives the stated derivative estimates there. This argument uses a convenient extension to estimate a derivative that is intrinsic to the graph, with the pullback equal to the identity in the smaller seam tube.

Next argue inductively through the charts. At fixed new unknowns in (C.12) the variation of $Y$ is $X_\epsilon$. The older correction has small derivative in every required norm by induction, evaluated at the smooth input $Y$. Hence all lower labels have small derivatives and all changes of the actual graph other than the direct localized direction are small in any fixed mixed norm by the fixed-extension bounds. The preceding energy estimate handles the direct change of the exterior coefficients. Thus the derivative of the residual in (C.6) at fixed new unknowns tends to zero in the base norm and in each required higher angular norm. The inverse derivative in the base implicit system is bounded at the fixed smooth input, shrinking the base neighborhood if necessary. So the solved controls have small derivatives there. The gain in (C.13), applied to the derivative in the unknowns at this fixed input, then gives smallness at every higher angular index by induction, using the already small inhomogeneous derivative at fixed unknowns. The total older correction now has the same property by the chain rule. This proves the assertion, also after re-centering a finite chart at a nearby smooth input. No bounded inverse on the full space of remote-to-face responses is used.

It follows that in any such subpatch away from $y=0$ we may attain the six independent rows $(\mathbf n,\mathbf X\times\mathbf n)$ of O6 after exact recorrection. Choose six points with a nontrivial determinant as a function of their graph one-jets, by the open-position and open-normal argument in O6. Take the eighteen localized jet directions, reflected at $J$, for value and two tangential derivatives at these points. The derivative from their amplitudes to the resulting corrected one-jets tends to the identity as $\epsilon\downarrow0$, by the preceding assertion. Fix a sufficiently small positive $\epsilon$. The ordinary inverse function theorem shows that the corrected jets fill an open neighborhood. The determinant is analytic in the pointwise jets and is not identically zero there, so one can make it nonzero by an arbitrarily small such change. Each such input has zero direct jets at the seam. No degeneration of actual geometric norms in this existence statement is needed since the amplitudes may be taken arbitrarily small after $\epsilon$ is fixed.

Use a countable basis of patches in the positive open collar off $y=0$, with closures away from the seam, taking one patch and its reflected partner at a time. At step $m$ of the infinite construction, after solving its equations, enforce the rank on the next patch using its chart. Re-center the chart at this new smooth graph by replacing $R_m(X)$ by $R_m(X_*+X)-R_m(X_*)$ for the accepted input $X_*$. This keeps the induction assertion since $X_*$ is supported off the seam. The extra change can be as small as needed in the finite norms of that step. Impose on future $C^1$ changes a summable tail smaller than the persistence radius of the finitely many tests already obtained. For example for each new test reserve a positive tolerance for its determinant via $C^1$ continuity and allot the later steps successive geometric fractions of that tolerance. At each finite step only finitely many upper bounds are imposed. The smooth limit then meets all tests. At a fixed first logarithmic degree one can instead apply Baire's theorem in the finite chart for the previous rows to smooth extra inputs supported in the collar and flat at the seam, keeping the strict nonzero test in an open neighborhood. The same jet argument gives openness and density for each patch. If there is no previous chart use the direct jet variations. Outside the modified collar the original exterior already has no rotational open patch by O6. This completes Theorem C.




# The external calibration without reflection in the axial plane

## A1. Statement

Use the same geometry and five-jet as in Theorem C. The reflection $M$ interchanging the two materials is retained, as is its symmetry of the true exterior field. We now remove the extra assumption of $J$-symmetry, where $J(x,y,z)=(x,-y,z)$.

**Theorem A.** The assertions in C1 about removal of all exterior logarithms or prescription of the first logarithmic degree hold without $J$-symmetry when
$$
      \min |c|>0,\qquad \omega=\Im(\bar c c')\ \text{has exactly two
                              zeros, both simple}.                 \tag{A.1}
$$
An outer envelope not preserved by $J$ can thus be used in the finite geometric construction, with no rotational open patch, with two independent leading pressure directions on the two arcs and with (O.11) for the full isolated doublet. Under (A.1) the ratio involving $\sin\theta$ in (O.5) is no longer required or asserted. The lower bound for the arc matrix in (O.6) still holds in the concrete construction with sufficiently small perturbations. All wall and amplitude controls are real, and the fields are always those for $e^{iz}$.

Here are the changes to the proof in C2–C6. In particular we address the moving singular endpoints of the transport equation, the additional compatibility conditions, and rank restoration in the absence of a parity decomposition.

## A2. The transport equation on a full circle

Let $m=6,10,14,\ldots$, $\gamma=m/6$, and denote the two simple zeros by $\alpha,\beta$ in cyclic order, using nearby lifts on a real interval. The quantities $T,F,\Lambda_m$ in C3 use precisely the same formulas. We solve
$$
                  \omega f'-\gamma\omega' f=F
$$
on the circle with no parity requirement. The functions are real. Fix an integer $q>\gamma+1$.

**Nonintegral $\gamma$.** On each complementary arc there is a single scalar condition
$$
                 \operatorname{FP}\int_{\text{arc}}
                         \frac{F}{\omega|\omega|^\gamma}=0.          \tag{A.2}
$$
Here a finite part uses distance to the respective endpoint and drops all diverging powers. At a zero write $x$ for signed angle relative to the zero and $\omega=xw(x)$ with $w(0)\ne0$. Set
$$
          f=|w|^\gamma v,\qquad B=F/(w|w|^\gamma).
$$
Then $xv'-\gamma v=B$. The unique regular branch is
$$
 v(x)=\sum_{0\le j<q}\frac{B_j x^j}{j-\gamma}
       +\int_0^1 t^{-1-\gamma}
                  (B(tx)-P_{q-1}B(tx))\,dt .                       \tag{A.3}
$$
It is $C^q$ on the whole signed neighborhood by the estimate in C2. Neither side admits a further $C^q$ homogeneous term. Matching the two regular endpoint primitives on an arc is precisely (A.2), since $f/|\omega|^\gamma$ has derivative equal to the integrand and its regular endpoint expansion has no constant term. Thus the two conditions suffice globally and the solution is unique.

**Integral $\gamma=k_0$.** This is always an odd positive integer. At the two zeros now use
$$
      f=w^{k_0}v,\qquad B=F/w^{k_0+1}.
$$
The local conditions are
$$
         B_{k_0}(\alpha)=0,\qquad B_{k_0}(\beta)=0                 \tag{A.4}
$$
where the notation denotes the coefficient of $x^{k_0}$ in the respective signed-coordinate expansion. Indeed these are the resonant coefficients of $xv'-k_0v$. When they vanish the formula (A.3) with the resonant summand omitted gives a local solution on the signed neighborhood. Its only additional $C^q$ freedom is the same constant times $x^{k_0}$ on both sides, since the derivative of order $k_0$ must agree. The remaining periodic condition is
$$
            \operatorname{FP}\oint\frac{F}{\omega^{k_0+1}}=0.        \tag{A.5}
$$
To see this, divide each local solution by $\omega^{k_0}$, getting a primitive with a finite principal part in the signed variable and a common free constant. Away from the zeros integrate its derivative $F/\omega^{k_0+1}$. Transport around one cycle adds precisely the sum of the two finite-part integrals to the free constant. This proves both necessity and sufficiency. The kernel is spanned by $\omega^{k_0}$ and we fix the solution by requiring $f=0$ at one preselected regular point away from both zeros. The choice imposes no extra equation on the data.

For using these formulas off the compatibility set, in (A.2) subtract two fixed smooth bumps supported in the respective arc interiors, times the two ratios of residual integrals to the corresponding nonzero bump integrals. In the integral case first subtract two smooth local functions supported near their respective zeros with unit $B_{k_0}$ coefficients there, times the two residuals in (A.4). One may use $x^{k_0}w(0)^{k_0+1}$ times a fixed translated cutoff equal to one near zero. Evaluate (A.5) on this corrected right side and subtract one fixed interior bump times the corresponding integral ratio. Its denominator is nonzero by a one-sign choice of bump. Denote the two or three residuals in these procedures by $\mathcal L_\omega(F)$ and the solution for the adjusted right side by $\mathcal S_\omega F$. These maps are linear in $F$ for fixed $\omega$. With this choice, the three lines of (C.6), using the vector equation $\mathcal L_\omega(F)=0$ for the first line, are sufficient for the physical polynomial equation (C.5), and necessary with the chosen normalization in the integral case.

**Dependence on moving zeros.** For $\omega,F\in C^{q+6}$ in a neighborhood satisfying (A.1), these maps are $C^2$ into the scalar list and $C^q$, respectively. Here are details to avoid treating variable evaluation as analytic in a fixed finite norm. The two simple roots depend $C^2$ on $\omega$ by the scalar implicit function theorem. Use fixed-size disjoint signed-coordinate neighborhoods of the roots, with a fixed smaller size for the local formulas. Translation by a variable amount is $C^2$ from $C^{q+6}$ to $C^{q+4}$ jointly with that amount, by differentiating the translate twice and using uniform continuity of the derivatives. Division of the translated $\omega$ by $x$ loses one further derivative by the integral formula for a difference quotient. Thus $w$, $B$ and the local data have $C^2$ dependence into $C^{q+3}$, and the local power and coefficient operations are smooth with $w$ bounded away from zero. Formula (A.3) can be used with the Taylor degree increased to $q+1$, giving $C^2$ dependence of the primitive solutions into $C^{q+2}$. Its value agrees with the formula of degree $q-1$ whenever both are defined, since integrating the additional monomials recovers the corresponding summands. In the integral case the local solution with the resonant coefficient fixed to zero also has this property. Finite parts can equivalently be evaluated by subtracting these Taylor terms inside the fixed neighborhoods and integrating an integrable remainder, adding the explicit elementary finite parts. Away from the zeros ordinary primitives and their constants are computed at the fixed offsets and at regular points. The compatibility projection above uses translated smooth test functions, scalar multiplication and division by nonzero scalars. Finally translate the local solutions back using the reserved two derivatives and glue over overlapping regular regions where the corrected primitives agree. This proves the claimed $C^2$ dependence with a fixed loss independent of $q$.

## A3. Vector control by the true annular changes

Use the single radial profile in (P.2) with $\lambda D$ replaced by
$$
                     D_\lambda=\sum_{j=1}^{d_*}\lambda_j D_j
$$
where $d_*=2$ in the nonintegral case and $3$ otherwise. Lemma P applies on bounded boxes with one derivative in the parameters. Indeed the support, chart and scaled estimates in P2 hold on a complex polydisk of radius $\epsilon\delta^{4-m}$ in each variable after reducing $\epsilon$ by a fixed factor. The linear part adds and the real quadratic term for $m=6$ is $\kappa cD_\lambda^2$ by polarization. The compactness and derivative estimates of P4 apply to each parameter and to mixed derivatives through order two. No $J$-evenness of $D$ was used in P.

Consequently the analogue of (C.7) has limiting affine map with matrix columns
$$
      \frac{4\sigma(m+3)\beta_m}{\pi(m-1)}
         \,\mathcal L_{\omega_0}
            \left(\omega_0 D_j'-(\gamma-2/3)\omega_0'D_j\right).     \tag{A.6}
$$
Here $\omega_0$ belongs to the geometry at the beginning of this step. The functionals themselves depend on $\omega$, but $\omega\to\omega_0$ with a parameter derivative in every required fixed angular norm, by P. Use the dependence just proved.

For nonintegral $\gamma$, take one one-sign compactly supported $D_j$ on each of the two open arcs where $\omega_0'/\omega_0$ has a strict sign. The integral calculation (C.8) is unchanged on each such interval, so the matrix is diagonal and invertible. For integral $\gamma=k_0$, take $D_j=x^{k_0}$ near each of the two respective zeros with disjoint cutoffs. Writing $\omega_0=xw(x)$ shows
$$
       \omega_0 D_j'-(k_0-2/3)\omega_0'D_j
              =\tfrac23 w(0)x^{k_0}+O(x^{k_0+1})
$$
there. Thus the first two scalar rows have independent nonzero diagonal entries on these two columns. Use a third $D_j$ supported on a regular interval with $\omega_0'/\omega_0$ of strict sign. It leaves the first two rows zero, and (A.5) gives by integration by parts
$$
        \frac23\int D_j\,\frac{\omega_0'}{\omega_0}
                                             \omega_0^{-k_0}\ne0
$$
for a one-sign choice. Hence the three-column matrix is invertible.

Take a bounded open box about the finite affine root. The exact residual map with $\tau=0$ tends to this invertible affine map in $C^1$ on a closed smaller box containing the root in its interior. Multiplying the residual by the inverse limiting matrix and subtracting from the identity gives a contraction on a small closed ball about the root for sufficiently small $\delta$, with derivative norm less than $1/2$ and center drift less than half its radius. This gives an actual root with invertible derivative.

Use the proof of C4–C5 with the following finite modifications.

1. Use both sines and cosines in the extension (C.9), with the same frequency cutoff. Its bounds hold by applying them separately to the two Fourier series of coefficients.
2. In the chart assertion require local $C^2$ dependence instead of analyticity at each angular index. In (C.13) use $q=s+3$ as there and supply $F,\omega\in C^{q+6}$ by increasing the loss $L_m$ by at least six derivatives at this step before accounting for the older chart. This is a fixed further loss independent of $s$. Composition with the old $C^2$ chart is valid by the fixed-extension estimate, since the older index can be raised by any required finite amount. Take $B>L_m+2$ as in C4. The old correction applied at the vector annulus converges to zero in every needed fixed norm with two parameter derivatives since the annulus is $O(\delta)$ in the old input norm. Thus the varying-baseline hypothesis of P still holds.
3. The base implicit derivative now has the finite invertible block from (A.6) perturbed by $o(1)$, in addition to the two identity function blocks. The $C^2$ implicit function theorem on the base spaces, with the extensions as operator parameters, applies exactly as in C4. The higher-index bootstrap uses the right sides of (C.6) and (C.13), now as $C^2$ maps into a space with one more angular derivative. Composition of these maps preserves two parameter derivatives at each finite stage. The chart remains valid on smooth inputs with the prescribed vanishing jets, since the lifted data and labels agree exactly there.
4. Small $C^2$ changes of $c$ preserve the two simple zeros and nonvanishing by $C^1$ continuity of $\omega$ and compactness off the two neighborhoods. Hence the summable construction in C5 and the prescribed first nonzero row both apply. In the localized one-jet argument of C6 omit the reflected $J$-images. Smallness of that derivative used only the bounded implicit inverse, differentiability of the chart, and the regularity gain. It consequently persists here.

This proves the exterior assertion of Theorem A. The singular zeros were allowed to move at every step.

## A4. An actual non-$J$ envelope with the complete spectral tests

Take the dihedral geometry O4. We first strengthen the buried derivative property used in O8. On the fixed buried collar circle there, the real vector
$$
                   p(\theta)=(p_+(\theta),p_-(\theta))^{\mathsf T}
$$
never vanishes and winds once, with either orientation, about zero. Indeed $p_-$ has a strict sign on the open upper semicircle and the opposite sign on the lower one. At $0,\pi$ the rotated odd eigenfunction has nonzero derivatives of opposite signs by the half-chamber argument in O8: those two points lie in opposite rotated half chambers, and the outward derivative of the respective positive or negative ground branch has opposite signs there. The rotated function is a fixed linear combination of the two basis functions, so $p_+$ at these two points has opposite signs. The two open half-plane paths of $p$ join opposite rays of the horizontal axis, giving degree $1$ or $-1$ after normalization. In particular for **every** real unit doublet vector $\psi$ there is a point of this circle at which $p_\psi=0$ but the derivative of its orthogonal partner is nonzero.

This property persists after sufficiently small $C^1$ pullback changes with the wall near the fixed buried circle unchanged and the cluster restored to one. Indeed take the nearby real basis by spectral projection and orthonormalization. The boundary derivatives converge uniformly on the circle by local regularity of the unchanged homogeneous equation and convergence in energy. Nonvanishing and degree persist. This argument is independent of $J$ at the changed geometry.

Use the small positive-arm changes of O6, or simply a small smooth perturbation away from the seam that breaks $J$, together with a small nonconstant sixth jet. Impose a strict $J$ asymmetry on a patch outside the collar to be used in the calibration. The smallness condition (A.1) and the lower bounds on the two arcs persist by O3 and continuity in E. Generic small changes as in O6 without imposing $J$ give no rotational open patches while preserving these strict conditions. The graph changes for Theorem A are confined to the prescribed smaller collar, so the $J$ asymmetry remains. Apply C6 with the modifications in A3 for the rotation tests in that collar. Choose total geometric $C^2$ cost small, and keep the free coefficient close in $C^2$. The three-control full matrix argument of O8 restores the doublet at one after the exterior calibration, with all fixed buried tests maintained. Here the full matrix is required even for the first restoration, because the parity subspaces need no longer exist.

If the actual matrix $P$ in (O.11) were zero, take any real unit doublet vector $\psi$ and $h=g_1$. If it has rank one, take $\psi$ from the right kernel and $h$ from the left kernel. In each case $h$ is a nonzero function by pressure independence. Use the compatible field $Y$ of O8 with trace $h$. If every preserving derivative in (O.12) were zero, then with $\xi$ denoting the doublet partner one would have
$$
               p_\psi p_Y=A p_\psi^2+B p_\psi p_\xi+D p_\xi^2
$$
on the buried face. The degree test above implies $D=0$. Boundary Cauchy uniqueness then gives $Y=A\psi+B\xi$ on the chamber, impossible since $h\ne0$. Thus in the zero-matrix case some preserving variation first makes it nonzero. In the rank-one case the derivative along some preserving curve has nonzero left-kernel versus right-kernel entry, so the determinant has nonzero derivative. These steps can be taken arbitrarily small along smooth compactly supported speeds, so the winding property persists if a second step is needed. Restoration and both rank changes use only buried controls. This proves the spectral and geometric assertions with $JO\ne O$ for the regular union $O$.

The argument constructs mirror candidates beyond a $J$-parity exclusion. Invertibility of two pressure projections and smooth exterior edge jets still do not prescribe equality of the entire two pressure functions with the two-mode normal trace space.


# True exterior calibration with an analytic open exposed face

## S1. Statement and scope

Use the positive-arm geometry of O, P and C. The fixed five-jet is (E7). The symbol $J$ denotes $(x,y,z)\mapsto(x,-y,z)$. We use Theorem E, the trace formulas (T3), (T6), (T7), the physical construction O, the singular test of P3, the transport solve and correction chart of C2–C5, and, for the nonsymmetric variant, the corresponding transport equations and modification in the chapter on calibration without $J$. This chapter supplies changes to the shape spaces and annular estimates used there.

**Theorem S.** There exist finite one-seam examples as in the material assertion of C1, also in its version without $J$, with an additional property. One can arrange simultaneously that

* the **entire open exposed face** is real analytic with no rotational open patch,
* at the edge its graph $H(u,\theta)$ extends holomorphically to
$$
 0<|u|<r_0,\qquad |\arg u|<\pi/2+\epsilon,\qquad
 |\Im\theta|<c\sqrt{|u|}                                      \tag{S1}
$$
for some $\epsilon,c>0$, with $|H|\le C |u|^2$,
* the actual pure-wave field of that exterior is free of logarithms at **every** order on the whole circle,
* the legal completed pair retains the connected difference chamber, the genuine full Dirichlet doublet at one, the strict leading pressure tests of O and the invertible matrix of pressure projections in (O.11).

In the $J$-symmetric calibration the outer envelope can be $J$-symmetric while the buried retuning can break $J$. In the other construction the outer envelope itself can be chosen non-$J$. All the preceding properties except the third can instead be achieved with any prescribed first logarithmic degree $10,14,\ldots$.

In particular the actual all-order construction can respect the holomorphic disk test (NC1) for the positive wall from MT, normal-continuation. Indeed $\Re u>D|u|^2$ lies in (S1) at real $\theta$ when $D$ is large. The result removes the elementary obstruction of nonanalytic splices inside the open exposed face. We do not assert joint analyticity **at** $u=0$, satisfaction of the whole pressure equation, or vanishing Robin loss. The real analytic edge theorem in the companion continuation chapter requires a stronger hypothesis at zero.

The motions here are global on the positive face. Their tails away from the edge are controlled in fixed complex neighborhoods. In particular on a preselected small analytic cap of the initial positive wall, one can require the change to be arbitrarily small in a fixed complex neighborhood of a smaller cap as specified in S2 and S3. This applies also if only the exterior calibration under the strict pressure assumptions is sought, without the spectral setup of O.

## S2. Analytic reference wall and global deformation chart

Start with the positive open arm of the examples in O or its non-$J$ variant. Work with the full $A$-wall, whose two arms lie in $x>0$ and $x<0$ and meet $x=0$ just on the circle. The sixth coefficient can be a nonconstant trigonometric polynomial as after the $\cos\theta$ adjustment to the central rotational collar in O6. One can always arrange this by arbitrarily small preliminary smooth changes in any required finite norm and with the required parity, since the pressure inequalities and the spectral correction neighborhood are open. To break $J$ one can impose a strict asymmetry on a patch, also an open condition. The exposed positive arm is connected, as for the one-seam examples of O. Indeed deleting one separating circle from a connected closed surface gives two connected sides.

We first approximate by a real analytic reference surface $\mathcal S$ having the same edge jets through degree six. In a tube at the circle write $\rho=R(x,\theta)$. The coefficients in $x$ of $R^2$ through order five are constant and its coefficient of order six is a trigonometric polynomial. This follows by the invertible change from $u$ to $x=(u-H)/\sqrt2$ and $\rho=b+(u+H)/\sqrt2$. Write $Y=(y,z)$ and $n(\theta)=(\sin\theta,\cos\theta)$. Let $P_5^*(x)$ be the polynomial through degree five of $R^2$ and take a real polynomial $P_6^*(Y)$ whose values at $Y=b n(\theta)$ give the sixth coefficient. Near the wall consider
$$
 F_0=\rho^2-P_5^*(x)-x^6P_6^*(Y),\qquad F=F_0-x^7 B(X).
$$
One can choose $F$ to be a smooth defining function with correct sign, increasing toward the fluid. Indeed near the circle put
$$
 B(X)=\big(R^2-P_5^*(x)-x^6 P_6^*(R n(\theta))\big)/x^7 .
$$
The quotient is smooth and $\partial_\rho F>0$ there. Away from the circle extend $F$ smoothly as a defining function using a partition of unity with consistently oriented defining functions. The corresponding quotient $B$ is smooth since the rest of the wall stays off $x=0$ outside a smaller collar. Use a compactly supported smooth extension of $B$ from a smaller tubular neighborhood. In the $J$-even case perform this construction on the positive wall and a short negative collar with an even extension of its germ if needed. One may first use a smooth $J$-symmetric full reference wall before the independently chosen buried adjustments of O8. Alternatively retain the positive data and reflect-average the defining function where only the reference for the negative collar is needed. A fixed buried shape may be joined back by ordinary smooth interpolation at small displacement inside a negative collar. No symmetry of the final buried wall is needed here.

Approximate $B$ by normalized real Gaussian convolution
$$
 B_\eta(X)=(\pi\eta^2)^{-3/2}
       \int_{\mathbb R^3}\exp\big(-\textstyle\sum_i(X_i-Y_i')^2/\eta^2\big)
                       B(Y')\,dY' .
$$
This is entire and converges in every fixed finite real norm. The zeros of $F_0-x^7 B_\eta$ in a smaller tube give the desired reference surface by the implicit function theorem in normal coordinates. Only this embedded nearby copy is used. The terms through order six on it are unchanged. For an open reference arm this procedure is applied on a slightly larger surface with negative collar, and the normal comparison with the original wall gives the smooth joining just described. The seams coincide, since the defining equations on the plane near the circle are identical. Geometry, the strict pressure tests and any open spectral correction conditions persist by taking a sufficiently close approximation in a fixed finite norm, using E for the pressure tests. Subsequent global analytic motions will be made on this fixed reference arm.

A preselected cap where the initial wall admits a defining function analytic in a neighborhood disjoint from $x=0$ may be retained to high accuracy in a fixed smaller complex neighborhood. Take $F$ equal to that defining function there. Then $B$ is analytic there too. For complex $X$ close to a smaller compact cap, localize the real Gaussian integral to a box centered at $\Re X$ within that analytic neighborhood. Shift the box to imaginary part $\Im X$, one coordinate at a time. Each connecting side integral is exponentially small since the squared real side distance exceeds $|\Im X|^2$ by a fixed margin. The omitted real tail has the same bound. On the shifted box the kernel is the real Gaussian and the integral converges uniformly to $B(X)$ by continuity. A finite cover and the complex implicit function theorem give convergence of the cap graphs in fixed smaller complex charts. For a cap away from the axis of a translated spherical or slightly ellipsoidal end with center $(R_*,0,0)$, $R_*$ large, these neighborhoods may be chosen of fixed small size independently of $R_*$. Use the ordinary quadratic defining function on the cap in translated coordinates. The size of $\eta$ for a desired tolerance can depend on the whole fixed example.

### Coordinates on the reference arm

For each point with $x>0$ put
$$
 E_x=\exp(-1/\sqrt x),\qquad
 \rho_*=(y^2+z^2+E_x^2)^{1/2},\qquad
 v_*=(\rho_*-b+x)/\sqrt2,\qquad
 U_*=\tfrac12\big(v_*+\sqrt{v_*^2+E_x^2}\big).                \tag{S2}
$$
All roots are positive on real points. In particular $U_*>0$ even where the original meridian coordinate is negative, and the formulas are analytic at $Y=0$. Displace the reference point by the real scalar $P$ times the fixed vector
$$
                  \frac1{\sqrt2}(-1,Y/\rho_*).
$$
In the seam chart of $\mathcal S$, with parameter $u$ and graph $H_0(u,\theta)$, the new coordinates are exactly
$$
 u_{\rm new}=u+\ell(u,\theta)P,\qquad
 a_{\rm new}=H_0(u,\theta)+(1+\ell(u,\theta))P,\qquad
 \ell=\tfrac12(\rho/\rho_*-1).                               \tag{S3}
$$
The azimuth is unchanged in the collar. These formulas add all controls in the *same reference chart*. They do not successively reparametrize the wall.

There are fixed complex sectors as in (S1) with slightly larger margins on which $U_*=u+\text{flat}$, $\ell=\text{flat}$. More precisely both errors are bounded by $C\exp(-c_0/\sqrt{|u|})$, also after any fixed finite mixed derivatives upon decreasing $c_0$. Indeed $x=(u-H_0)/\sqrt2$ and $\rho=b+(u+H_0)/\sqrt2$ are analytic and $H_0=O(u^3)$ here. Use the branches close to the positive real values, expanding each square root around its nonzero leading term after factoring $u$ in the last one. Polynomial losses in $1/|u|$ are absorbed by the exponential bound. These estimates also hold on a fixed initial strip in $\theta$ for just the reference functions. Thus the **whole jet** of the actual wall as a graph in its physical coordinate is exactly that of $H_0+P$. The difference in graph parameters has zero jet. On the negative side of the seam use ordinary smooth extensions with these jets.

### Dependence of the physical coefficients

For the exterior pullback set $J_1=\ell P$, $J_2=H_0+(1+\ell)P$ in the collar and use
$$
               u=U+J_1(U,\theta)+J_2(A,\theta),\qquad
               a=A+J_1(A,\theta)+J_2(U,\theta) .              \tag{S4}
$$
This is the exact chart for the displaced faces, with identity derivative at the corner. On the rest of the fixed arm use smooth extensions of the vector displacements to a neighborhood and cutoffs in fixed coordinates. They can be joined to (S4) by a partition of unity on the domain since the specified boundary displacements agree on overlaps. The pullback is an analytic function of the reference displacement in the small Lipschitz neighborhood needed to invert the exterior equation. Specifically one can use fixed tubular extensions away from the seam, with undisturbed enclosing sphere, and the matrices and Jacobians in the weak equation depend analytically on the first derivatives. The unperturbed truncated exterior operator is invertible by the outgoing argument of O2. Small enough changes preserve this by its Neumann series.

The estimates for the physical $c_j$, $j\le m$, for $m\ge6$, in the proof of E hold with input $C_u^m C_\theta^{s+2m+6}$ in the collar and the additional ordinary $C^1$ bound on the rest of the arm, for output in $C^s$ on the circle. To check the slight chart change, $J_1$ has zero jets, and (S4) is identity plus $O(R^2)$ with all the derivative bounds used in (E9)–(E11). In the trace lift in the expansion proof one evaluates on $(u,a)=(U+J_1(U),J_2(U))$. Only jets through $m-1$ can contribute in orders through $m$ since the field begins in degree two. The unchanged Taylor calculation therefore applies, with the same order of the remainder and its first two scaled derivatives, also on complex parameter balls. The analytic extraction argument of E is unchanged. This avoids differentiating an inverse reparametrization of a varying merely smooth graph in a fixed finite norm.

## S3. Analytic extensions of a single prescribed jet

For positive real $s$ put
$$
        \zeta_*(s)=\exp\big(-\sqrt s\,\exp(-1/\sqrt s)\big).
$$
It continues to $|\arg s|<\pi/2+3\epsilon$ for a small fixed $\epsilon>0$ with principal roots. On closed smaller sectors
$$
 |\zeta_*(s)|\le C e^{-c_1\sqrt{|s|}},\qquad
 |\zeta_*(s)-1|\le C e^{-c_1/\sqrt{|s|}}\quad (|s|\le1).
$$
Indeed $\Re\sqrt s$ and $\Re(1/\sqrt s)$ have uniform positive lower bounds relative to their moduli there, and at infinity $\sqrt s\exp(-1/\sqrt s)=\sqrt s-1+O(|s|^{-1/2})$. The bounds persist under fixed scaled derivatives on still smaller sectors.

For an integer frequency $l$ set
$$
 T_l(X)=\big((z+i\,\operatorname{sgn}(l)y)/\rho_*\big)^{|l|},
 \quad T_0=1,\qquad
 \eta_l=\tau/(1+|l|)^B,\quad B\ge4 .
$$
Use an integer $B$ at least as large as needed in each step of C4. For a real function $v=\sum_l v_l e^{il\theta}$ define the positive-arm scalar field
$$
 \mathcal U_r^\tau v
     = U_*^r\sum_{l\in\mathbb Z}v_l T_l(X)
                            \zeta_*(U_*/\eta_l) .             \tag{S5}
$$
Take the cosine subclass when $J$-symmetry is imposed. At any fixed frequency this has exactly the seam Taylor term $u^r e^{il\theta}$, all remaining terms flat, by (S2)–(S3). On the negative collar use the ordinary smooth compact extension (C.9) with the same frequency scales and jets. There is no change to the smooth joining at the seam in the physical graph by (S3).

Here are the estimates, including the ones needed at finite angular regularity. On a sector as in (S1) the absolute value of one positive summand without $v_l$ is bounded by
$$
           C_r |u|^r \exp(-c_2\sqrt{|u|/\eta_l}) .            \tag{S6}
$$
In fact $T_l=e^{il\theta}(\rho/\rho_*)^{|l|}$ in this chart. The possible growth is at most
$\exp(|l|(c\sqrt{|u|}+C\exp(-c_0/\sqrt{|u|})))$,
absorbed by the damping factor upon decreasing the fixed sector radius and $c$. This can be done uniformly for $B\ge4$ and $0<\tau\le1$. For fixed $r$ we absorb $|U_*/u|^r$ into $C_r$. On any compact part of the open positive arm away from the seam, there are fixed complex charts with $U_*$ bounded away from zero in a small sector about the positive axis and $|T_l|\le C_0^{|l|}$. The damping there is at least $\exp(-c_3(1+|l|)^{B/2}/\sqrt\tau)$ up to the constants in the estimate. It controls this growth, also on the preselected translated cap in S2. There the fixed neighborhoods can be taken in translated coordinates since $x$ is large, $\rho$ bounded away from zero and $U_*$ large positive on the real cap. These estimates imply holomorphy and convergence on fixed smaller complex neighborhoods for each summand series. Supremum norms away from the seam tend to zero faster than any power of $\tau$ for amplitude bounded in $C^0$, with the integer $r$ and the geometry fixed.

On the real collar the $(i,q)$ mixed derivative of the summand without $v_l$ is bounded by
$$
                     C_{i,q,r}(1+|l|)^q\,\eta_l^{\,r-i}.       \tag{S7}
$$
For $u\ge\eta_l$ use Cauchy estimates with circle sizes $c'u$ in $u$ and $c'/(1+|l|)$ in $\theta$. On the latter disks, even where wider than (S1), the reference flat estimates remain valid by the fixed reference strip, and the pure Fourier factor is bounded. The damping controls the other factors as above. For $u<\eta_l$ first subtract $u^r e^{il\theta}$. The remainder on these disks is bounded by
$C_r u^r\exp(-c_4\sqrt{\eta_l/u})$.
Indeed the errors from $U_*/u$ and the power of $\rho/\rho_*$ are exponentially flat in $1/\sqrt u$ even after a polynomial factor of $1+|l|$, since here $1+|l|\le u^{-1/B}$. The remaining error uses $\zeta_*-1$. Cauchy estimates yield (S7), with the subtracted polynomial satisfying the same bound directly. Thus smooth inputs give smooth real graphs up to the seam by termwise differentiation. In the norms of C4 this proves exactly
$$
 \|\mathcal U_r^\tau v\|_{C_u^k C_\theta^{s+L}}
  \le C\tau^{r-k}\|v\|_{C^s},\qquad
         k<r,\quad B(r-k)>L+1,                               \tag{S8}
$$
with the extra $C^1$ away from the collar included for $k\ge1$. Conversely, for a previously fixed $\tau,B$ there is a finite loss independent of $s$ for every fixed $k,L$, namely input $C^{s+L+B\max(k-r,0)+2}$ suffices. These are the two extension bounds used in C4. For the complex seam norm, (S6) gives
$$
         \sup_{(S1)} |u|^{-2}|\mathcal U_r^\tau v|
                   \le C_r\tau^{r-2}\|v\|_{C^2}\qquad (r>2).
                                                                    \tag{S9}
$$
On previously fixed extensions this is continuous in $C^2$. The estimates are on the positive reference chart, before taking its physical graph parameter.

## S4. A rapidly decaying pulse in place of the compact annulus

Let $m=6,10,\ldots$. Use a real profile on $s>0$
$$
             \chi(s)=(a_0+a_2s^2)e^{-\sqrt s-1/\sqrt s}
$$
with the two moments of (P.1), integrated on $(0,\infty)$. They determine $a_0,a_2$ because the moment matrix is the positive definite Gram matrix of $1,s^2$ for the weight $s^{-m}e^{-\sqrt s-1/\sqrt s}$. The profile is holomorphic in the same sectors as $\zeta_*$ with rapid decay at both ends, including after fixed scaled differentiations.

For a real trigonometric polynomial $D(\theta)=\sum d_l e^{il\theta}$ take the positive reference scalar
$$
            P_\delta=\delta^{m-3}\chi(U_*/\delta)
                                           \sum_l d_l T_l .    \tag{S10}
$$
Use zero on the negative side. The pulse is flat at the seam. Its $C_u^k C_\theta^j$ norm is $O_j(\delta^{m-3-k})$ for fixed $k,j$. On (S1) the supremum of $|u|^{-2}|P_\delta|$ is $O(\delta^{m-5})$, and its complex bounds on the compact remainder decay faster than any power of $\delta$. Finitely many such columns with parameters on a bounded set are allowed.

**Pulse assertion.** With (S10) in the reference chart, the conclusion of Lemma P including (P.3) and (P.4) is unchanged. In (P.11) use the present $\chi$ on the half-line. This also holds for the varying baselines required for C4 and its nonsymmetric version.

We give the estimates for transferring P. For the current baseline use physical meridian variables and its flattened coordinates $(U,A)$ as in E. On its positive arm, the displacement per pulse amplitude has $u$ component flat and $a$ component equal to
$\delta^{m-3}\chi(u/\delta)D(\theta)$
up to a flat remainder. More precisely for every fixed integer $N$, on dyadic shells of radius $r$ near zero the error in either component, including the entire $u$ component, is at most
$$
 C_N\delta^{m-3} r^N
                     \min\{(r/\delta)^N,(\delta/r)^N\}          \tag{S11}
$$
in any required finite number of scaled meridian and unscaled angular derivatives. Indeed $U_*$, the original $u$ on the reference and the current physical $u$ differ by flat terms from (S2)–(S3), and $T_l-e^{il\theta}$ is flat for each of the finitely many modes. All arguments compared are positive and comparable. Use the mean-value formula in their logarithms together with rapid decay of the profile and its scaled derivatives. This proof uses only finitely many baseline bounds and persists under the indicated two parameter derivatives when the earlier chart varies. For the whole displacement rather than its error the bound is (S11) without the factor $r^N$.

In the flattened collar extend the positive-face displacement by multiplication by $\beta(A/U)$, where $\beta$ is smooth, one near zero and supported in $[0,1/2)$, using the face values at $u=U$. Add the reflected term. Outside a smaller collar join to a fixed smooth extension of the rapidly small displacements. This is the exact linear displacement of the faces at the baseline, including its tangential component. It is smooth and flat at the seam. Write
$$
     M_N(s)=\min(s^N,s^{-N}).
$$
The displacement $V$ is bounded on the shells by $C_N\delta^{m-3} M_N(r/\delta)$ and its first derivatives by $C_N\delta^{m-4}M_N(r/\delta)$, with all the fixed scaled derivative versions by increasing the initial $N$ as needed. All subsequent estimates can use any fixed $N$ in this decay factor. In particular each finite upper bound is uniform as $\delta\to0$ on the specified families.

### Energy and coefficient bounds

Use a complex amplitude $z_0$ in $|z_0|\le\epsilon_0\delta^{4-m}$ in the exterior pullback, as in P2. The principal changes remain small for the fixed outgoing inverse at small $\epsilon_0$. On a shell $r$ the changed form minus the baseline has coefficients, including their angular derivatives, bounded by $C_N M_N(r/\delta)$ in the collar, and the baseline field has $H^1$ size $O(r^2)$ there with the required angular derivatives by E. The sum of $r^2 M_N(r/\delta)$ over dyadic shells is $O(\delta^2)$ for $N>2$. Outside the collar the change is rapidly small. Thus the pulled-back field difference has global energy norm $O(\delta^2)$, also with fixed angular derivatives on a smaller collar by (E10) as in P2. The shell estimates are valid for every dyadic radius in this collar. In particular the difference is $O(\delta^2)$ on each such shell in fixed scaled $C^k$ norms. Indeed its zero-trace transverse $L^2$ bound on a scaled shell follows from the energy by angular-section Poincaré. The source in the scaled equation has size $O(r^2 M_N(r/\delta))$ in every needed scaled norm. The uniformly elliptic transverse estimates (E11) and their higher versions apply since all scaled coefficient derivatives are bounded and angular derivatives were estimated in energy. By Cauchy estimates, the material coefficient of order $j\ge1$ has energy and scaled shell bounds
$$
                       C(C'\delta^{m-4})^j\delta^2 .            \tag{S12}
$$
For the first two Eulerian coefficients these bounds persist by the explicit pullback correction of P2. For instance $V\cdot\nabla W$ is controlled on shell $r$ by $C_N\delta^{m-3}r M_N(r/\delta)$ in scaled norms, and the similar terms $V\cdot\nabla Y_1$ and $\nabla^2 W[V,V]$ have size bounded by $C\delta^{2m-6}$ with rapid decay in $r/\delta$ or its reciprocal. The scaled bounds sum for energy since the correction terms have that rapid decay.

There is one change to the proof of (P.7). The motion need not vanish anywhere on $0<r<c\delta$. Instead consider the **entire analytic pullback family** at transverse scale $\delta$ there. The scaled flattening differs from the scaled baseline flattening by $z_0 V/\delta$ with all scaled derivatives uniformly bounded, and this additional term is flat at zero. These statements follow from (S11) for the error and its bound without $r^N$ for the whole term. The scaled transverse Jacobian stays uniformly close to the identity for $\epsilon_0$ small. The tangential energies on the amplitude disk in this inner tube are $O(\delta^2)$ for the full pulled-back field, by the preceding bound and the same bound for the baseline. The proof of E applies in this scaled chart to the full family. In detail the scaled operator of (E1) has lower operator $\delta^2 L(\delta T)$ in physical scaled coordinates. The energy input with angular derivatives has already been obtained, and (E11) onward uses only transverse ellipticity and upper coefficient bounds. The extra smooth flattening term changes no physical wall or coordinate jet, and its uniform scaled bounds control all the remainders in (E14). The two face traces of the pulled-back total are exactly zero. Hence the extracted scaled coefficients are analytic on the disk with bounds $C\delta^2$. This argument also applies to the complex pullbacks since they have the same elliptic estimates after taking real parts.

Undo the radial scaling and $\log r=\log\delta+\log(r/\delta)$ and take the Cauchy coefficient at order $j$. For each free degree $l\le m$ we get the bound
$$
         C\delta^{2-l}(C'\delta^{m-4})^j (1+|\log\delta|)^{N_0}
                                                               \tag{S13}
$$
in each required finite angular norm. This gives all the small lower terms and all the Taylor tail estimates in P2. For the first two Eulerian coefficients, flatness of the displacement at the seam means that their edge series equal the differentiated physical ones for each fixed $\delta$. To see this, in the material expansion differentiate using the analytic parameter estimates of E. Every coordinate correction contains a factor of $V$ or its derivatives and is flat to arbitrary finite order by the bounds on the field derivatives on small annuli. There is therefore no extra term at any fixed order. At $l=m$ the terms of order at least two for $m>6$ are $O(\delta^{m-6}(1+|\log\delta|)^{N_0})$ on bounded parameter sets. The terms of order at least three for every $m$ are $O(\delta^{2m-10}(1+|\log\delta|)^{N_0})$ there.

### Linear and quadratic terms

The Green identity of P3 uses the Eulerian solutions, which still solve the baseline equation in the open collar. Their traces are obtained by differentiating the zero value at the displaced points of the fixed reference wall, namely
$$
 Y_1=-V\cdot\nabla W,\qquad
 Y_2=-V\cdot\nabla Y_1-\tfrac12\nabla^2 W[V,V].
$$
All gradients in this display are in the meridian variables. By (S11) these have the leading expressions of (P.6) with $F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta)$, up to terms negligible to every algebraic order of $\delta$ after integration against the finite singular test. In fact each error factor from (S11) affords an arbitrary power of $u$ times rapid decay in $u/\delta$ and its reciprocal. Differentiated fields have at worst fixed inverse powers of $u$ in any of the needed norms by (S12) and E. This proves the assertion by the change of variables $u=\delta s$. The singular test construction and the inner-cylinder constant term of P3 use just the unchanged edge jets and the expansions above. Lower and bulk errors tend to zero by (S12)–(S13). Hence (P.9) holds. Substituting (P.10) and using the two exact half-line moments gives the same linear term as in (P.3), since truncation at the outer collar radius costs $O(\delta^N)$ for every fixed $N$. The wall expansion errors are $O(\delta(1+|\log\delta|)^{N_1})$ by integrability against $|\chi(s)|$ with arbitrary fixed powers and log powers of $s$. Angular derivatives are handled by the same integrations by parts in the test as in P3.

At $m=6$ the scaled first coefficient $\delta^{-4}Y_1$ converges on every compact annular range to $c(\theta)D(\theta)\mathcal U(s,v)$ exactly as in P4. The uniform estimates needed there are (S12). The limiting real harmonic profile has finite energy and trace $-2s\chi(s)$ on one face and its reflection on the other. It exists and is unique by the strip argument of P4, since the trace and its logarithmic derivative decay rapidly at both ends, so the constant-in-angle lift has finite strip $H^1$ norm. For passage under the singular integral, (S12) gives
$$
            |(Y_1)_a|\le C\delta^4/u
$$
on the wall in the whole smaller collar, also in any fixed number of angular derivatives. The resulting term after $u=\delta s$ is dominated by $C s^{-8}|\chi(s)|$, integrable at both ends. The $W_{aa}$ term is $O(\delta^2)$ in that integral by (P.10). Thus the same real $\kappa$ formula (P.11) holds with this profile and the new $\chi$. In particular the quadratic term is a real multiple of $cD^2$ and has zero imaginary projection against $\bar c$.

The varying-baseline argument uses separate baseline and pulse parameters. For finite lists of previously fixed controls converging in the required smooth norms with two parameter derivatives, the shell estimates (S11)–(S13) hold also with those derivatives. In fact (S3) is linear in the controls and the inverse change to the baseline meridian parameter is uniformly smooth with the finitely many additional derivatives needed in (S11). Differentiation of the inverse change introduces only flat factors at the seam because the parameter change in $u$ is flat. Thus the differentiated form differences still have the shell weight. Differentiating the inverse equation as in P4 preserves the $O(\delta^2)$ energy bounds, and the parameter-differentiated chart estimates of E yield the same bounds after extraction. One may also use bounded complex variations of the scaled chart coefficients for the local estimates after taking these finite real derivatives. The Green formulas are used on real baselines, where the lower, bulk and rapidly small terms just estimated retain their bounds. Compactness on each scaled annulus with two parameter derivatives gives convergence with one derivative by uniqueness of the limit profile. The integrable bound $C s^{-8}|\chi(s)|$ persists for those derivatives. This proves (P.3)–(P.4) for (S10), including one derivative in the actual parameter. A fixed finite vector of amplitudes obeys the same proof on a complex polydisk after decreasing $\epsilon_0$, with quadratic term at $m=6$ obtained by using the combined trigonometric polynomial.

## S5. Using the finite charts and taking the limit

We verify that the correction argument C2–C5 and its nonsymmetric variant apply without inserting any nonanalytic patch on the open positive face.

1. At the start of step $m$ the actual graph is described in one fixed reference chart by previously chosen coefficients, annular amplitudes and possibly a fixed initial analytic adjustment. The physical unknowns still represent $\Delta h_{m+1}=f$ and $\Delta h_{m+3}=g$ in the formal trace equation (C.5). Each new extension (S5) produces exactly its named jet and each pulse (S10) changes none. Older extensions retain their own labels, even after changing amplitudes, by the flatness in (S3). The reference coefficients of $H_0$ must be included at each degree.
2. The missing scalar functional in C3, or the finite vector in the nonsymmetric calibration, can use trigonometric polynomials $D_j$ of the required parity. The limiting nonzero scalar or invertible matrix constructed there depends continuously on the $D_j$ in a fixed finite $C^k$ norm, by the finite-part formulas and their derivative orders at that step. Approximate the finite list of smooth functions by trigonometric polynomials in this norm. Full rank persists. The pulse assertion now gives exactly the same limiting affine residual with these polynomials. At step $m>6$ the pulse is $O(\delta)$ in $C_u^{m-4} C_\theta^s$ for every fixed $s$, also in the additional norm away from the collar. The previously fixed correction chart therefore tends to zero on this input with the two parameter derivatives in every required finite norm. This supplies the varying baseline in S4. Consequently at zero extension scale the same small finite $\delta$ argument gives a true finite pulse with a simple residual root. The projection uses the two real phases of the newly computed pressure throughout.
3. Use the mixed norms and controls of C4, adding an ordinary $C^1$ bound on the compact remainder of the positive face at all steps. Norms can be taken as sums on a closed collar and overlapping compact remainder. The shape variable for the correction chart is an additive displacement on the reference arm. As in C4, an extra input with zero jets through $m$ is assigned no higher direct labels in the auxiliary Banach equations. The outgoing field is always computed with the whole displaced surface. For the actual smooth recorrection inputs these higher jets through $m+3$ also vanish. This holds because the next step uses extensions at higher degrees and flat pulses. The lower controlled labels are entered explicitly. The dependence estimate following (S4) gives the input to the regularity estimate (C.13). In particular for $n=m+4$ the free amplitudes can still be estimated in $C^{s+4+2n}$ by using $s+4+2n+2m+6$ angular derivatives of the graph and $m$ radial derivatives in the collar. Each previously fixed extension has only fixed further loss by (S7), independent of $s$. Use the additional angular derivatives in the nonsymmetric variant there as well.
4. At the new step choose $B>\max(3,L_m+2)$ in (S5), where $L_m$ is the fixed loss in (C.13) including the old charts. Then (S8) makes the two physical extension operators small from the new function spaces to the input graph norm as $\tau\downarrow0$. For the direct labels they still act as identities. Hence the implicit system at zero extension scale has the same invertible finite block and identity function blocks as in C4. Treating the small operators as parameters gives a solution for finite $\tau$ by the base implicit function theorem. The higher-order bootstrap of C4 applies with the same estimate (C.13), since it only uses the one-derivative gain of the solved right sides, the same composition estimates and the finite-loss bounds. In detail, a solution continuous at angular index $s$ is inserted into those right sides to obtain one at $s+1$. The right sides depend on the new unknown functions only via their small physical extensions within the data, with their direct appearances already isolated on the left sides. Thus the output at $s+1$ is continuous in the previous solution and the input at the higher index. Repeating gives all fixed higher orders and the corresponding parameter derivatives, using the two-derivative chart version in the nonsymmetric case. This proves the new correction chart on smooth physical inputs with the indicated vanishing jets.
5. At each step first choose the pulse radius small, then the extension scale small. Require the increment of the whole graph in $C^{m-4}$, the change of $c$ in the prescribed finite angular norms including $C^2$, the increment in the complex norm $\sup_{(S1)}|P|/|u|^2$ and the complex suprema on the fixed compact remainder all to fit any assigned small allowance. For the pulse this follows from S4 and $m-5>0$, with the small change in $c$ given by (P.3) for the lower coefficients. The previous corrections converge to zero in each of these norms by the finite control list, the continuity in (S9) and the compact chart bounds. Once $\delta$ is fixed the new extension amplitudes are bounded in $C^2$ as $\tau\downarrow0$, so the new extensions fit the same allowances by (S8)–(S9), their damping away from the seam and E. No uniform estimate on the sizes of the highest new jets is needed.

With summable small allowances the real $A$-wall converges in $C^\infty$ since $m-4$ tends to infinity. The negative smooth extensions can be confined to a small negative collar by the original cutoff construction (C.9). The whole positive arm converges also in the stated complex norms of the reference charts. To pass to the actual graph parameter in (S1), note that $u_{\rm new}-u=\ell P$ is uniformly bounded there by a constant times $|u|^2\exp(-c_0/\sqrt{|u|})$, using slightly larger sectors and narrowing them now. Its first $u$ derivative is uniformly small on a smaller sector by Cauchy's estimate. For $u_{\rm new}$ on a still smaller sector the inverse lies in a disk about it of radius a small fixed fraction of $|u_{\rm new}|$, by the analytic implicit equation or contraction. The disk stays inside the former sector and strip by taking a smaller $c$ in (S1). Formula (S3) now proves (S1) and the stated bound for $H$ itself. Compact cap comparison in ordinary graph coordinates follows by the same local implicit principle with fixed positive chart margins. Since the initial cap change and subsequent complex perturbations may all be made arbitrarily small, one retains convergence on a common smaller complex cap whenever the initial sequence has such a cap as in S2.

For each fixed degree the physical coefficients converge by the exterior pullback and E. Every finite obstruction has been zero since its correction step. It therefore vanishes for the actual limit field. To get a prescribed first nonzero degree instead, use the finite-order alternative of C5 with the last single change $\mathcal U_{m+3}^\tau \lambda$ for a constant $\lambda=0$ or $1$. The estimates above imply the same asymptotic row $T_n^{\rm old}+2\lambda c^{\rm old}+o(1)$ at small finite $\tau$, so one of these two changes gives a nonzero row.

## S6. Physical checks

Use small total $C^2$ cost, preserving the leading pressure margins and the two simple zeros condition on the Wronskian by small $C^2$ cost for $c$. Away from the seam, $x>0$ on the positive arm remains strict by compactness and smallness there. Near it, (S3) is tangent to the reference to high order and the two full arms remain attached in a single smooth embedding at the prescribed angle. The changes can be taken as a small isotopy of the two original surfaces respecting the crossing. In the seam chart interpolate the graphs with identity derivative at the circle and use the simultaneous flattening on both sides. Away from that collar there is positive clearance between the walls and ordinary tubular adjustments apply. Equivalently the velocities of the two interpolating surfaces extend to a single time-dependent ambient velocity near the crossing by the chart map and away from it by separate tubular maps, joined by a partition of unity. Thus connectivity, exposure, the two domains and the chamber topology persist. A strict witness of asymmetric volume away from the seam persists too.

Since the connected open positive arm is now analytic, absence of any rotational open patch follows directly from the unchanged sixth angular coefficient. An affine rotation field tangent on a patch is tangent throughout the arm. Write it as $(\alpha+w\cdot Y,\beta-xw+K Y)$ with skew $K$. At the edge $\rho=b+x+O(x^3)$ and the angular variation starts in degree six. Tangency and its $x$ derivative on approaching the edge give $\alpha=0$, $\beta=bw$ and $-w\cdot n=w\cdot n$ for every $n=n(\theta)$. Thus $w=0$, leaving only rotation about the axis, excluded by the nonconstant sixth coefficient. Reflection proves the same for the other open face.

Finally take the buried derivative tests in O8, or their winding version without $J$, away from the chosen negative collar. These neighborhoods and the separate buried correction patches can be kept unchanged throughout the positive calibration. The smallness in $C^1$ of the pair keeps the isolated full cluster in its retuning neighborhood. Energy continuity of the spectral projections and ordinary local regularity at the unchanged negative test circle preserve the needed strict derivative tests. Restore the doublet by the buried controls of O5 and use O8 or the nonsymmetric argument on the recomputed true pressure to arrange (O.11). These last changes affect no part of the exterior. If starting with the parity refinement of O, one may perform the entire positive construction with $J$ symmetry and a $J$-symmetric negative wall first, as in C6, and drop the negative symmetry at the last buried step. This proves the claims without a continuity assertion for a wall pressure computed on some different final geometry.

The construction provides analytic continuation of the exposed wall into a sector and physical smoothness of the field at the edge. Neither property identifies a common interior nodal face for the two real phases of the field continued into the chamber. That is an additional requirement for an exact mirror example.


# An obstruction from the full half of the envelope

## Statement and proof

Use the single-room setup, $p=e^{iz}$, frequency one, $M$ reversing $x$ and $J$ reversing $y$. The bounded housing
$$
 D=O\cap\{x<0\}
$$
depends only on the envelope. Use Dirichlet gradient energy on $H^1_0(D)$, with eigenvalues counted with multiplicity by the minimax principle. When $JO=O$ write $\lambda_j^+(D)$ for the eigenvalues restricted to real $J$-even functions. Suppose $D$ is connected. A necessary test for *any* matching completion is
$$
 \lambda_3(D)<1,\qquad
             \lambda_3^+(D)<1\quad\text{if } JO=O .
 \tag{HOU1}
$$
The second condition makes no symmetry assumption on the buried face or on $A$. It applies even if the comparison between $A$ and $JA$ creates hidden common fluid.

Indeed $Q$ is contained in $D$ and omits a nonempty open subset, by the common-material sector in $x<0$ next to the seam. The two material half-spaces at a crossing overlap on the mirror plane and on both sides. In case of equality of far fields $U=U_A$ agrees with the actual $Z$ in $E$. Its restrictions to the chamber have zero trace on both faces by the physical boundary condition and the trace of $Z$. For the unrestricted test use $D'=Q$ below.

If $JO=O$, uniqueness for the fixed plane gives $Z\circ J=Z$. Moreover $J\Sigma=\Sigma$ since $\Sigma$ is the negative open exposed face. Let $H$ be the component of $G_A\cap G_{JA}$ containing $E$. The field $U\circ J$ is the physical solution in $G_{JA}$ and agrees with $U$ in $E$, hence in $H$. Now $JH=H$ by uniqueness of the component. Use
$$
                          D'=H\cap D.
$$
This is $J$-invariant and nonempty, since any interior point of $\Sigma$ has a fluid neighborhood common to $A,JA$ meeting $E$ and $D$. It is contained in $Q$ by the chamber partition. On every boundary point of $D'$ the continuous field from $G_A$ has value zero. Indeed a point on $\partial Q$ has this property already. A boundary point interior to $Q$ must lie on $\partial H$ and in $\partial(JA)$, since $H$ is relatively closed in the common open fluid. Approach through $H$ and use the equality there. This uses no identification of fields on any other component.

In either test take a nonempty connected component $D_1$ of $D'$. Both real components of $U$ belong to $H^1_0(D_1)$. For instance for either component $w$, truncate to $\operatorname{sgn}(w)(|w|-\epsilon)_+$. This has compact support in $D_1$ by continuity on the closure and zero value on the boundary. The truncations converge in $H^1$ by the chain rule, since the gradient is zero almost everywhere on the zero set. Interior mollification gives the assertion. The same argument works for any reflected component. The two functions are independent on $D_1$ by continuation in the whole connected fluid and the unit incident wave (a real combination of $\cos z,\sin z$ cannot decay at infinity unless zero). They are Dirichlet eigenfunctions at one by interior testing and density.

The first eigenfunction on $D_1$ can be taken strictly positive and is simple. Indeed compactness follows by zero extension into a ball. Absolute value preserves a minimizing Rayleigh quotient, and interior positivity for the nonnegative eigenfunction follows by the strong minimum principle since its Laplacian is nonpositive. Thus a real ground state cannot change sign, and simplicity follows by orthogonality. The first eigenvalue is strictly below one. In the even test, if $D_1$ is invariant it has an even ground state, and the two restrictions are even. Otherwise take the union with the disjoint component $JD_1$ and extend all three functions there by reflection. In either case, including the unrestricted test on $D_1$ alone, we obtain after extension by zero to $D$ a space of dimension three with all Rayleigh quotients at most one in the asserted symmetry class. In fact the third level in that class is strictly below one. If there were at most two levels strictly below one, a nonzero member of this space could be chosen orthogonal to them. It would then be an eigenfunction at one on all of $D$ by the spectral decomposition. In the even case the weak equation holds also against odd tests by symmetry. But it vanishes on the omitted open subset, impossible by continuation on $D$. This proves (HOU1).

## The full half of the constructed envelope

In O2–O4 take $b$ sufficiently small and then the necks sufficiently narrow. For the resulting $J$-symmetric envelope one has
$$
                         \lambda_3^+(D)>1.                         \tag{HOU2}
$$
To see it, in the limit of zero neck width the negative half consists, up to the segments of measure zero, of the central negative half of the small radial envelope and the three balls. The central part is Lipschitz including at the rim of its plane cut, is contained in a ball of radius $C b$, and has first level greater than two by shrinking $b$. The three ball ground states have the common level $\pi^2/s^2$ near one, with every excited level bounded away above one on a fixed small radius interval around $\pi$. One ball is fixed by $J$ and the other two are interchanged, so the even subspace of the three ground states has dimension two.

If there were three orthonormal even functions spanning a subspace of Rayleigh quotients bounded by $1+\delta$ for arbitrarily small neck widths, take a convergent subsequence of the radii and weak $H^1$, strong $L^2$ limits of the three zero extensions in one fixed large ball. They remain orthonormal and even and vanish almost everywhere outside the closed limiting pieces. Hence they belong to the Dirichlet space of those disjoint Lipschitz pieces by the trace theorem (the trace from the zero side is zero). Lower semicontinuity on each linear combination preserves the upper bound. This is impossible for fixed sufficiently small $\delta>0$ by the limiting even gap. This proves (HOU2) with a fixed strict margin. The choice can be made before tuning the radius in O4. The half is connected by its central part, negative tubes and balls.

The margin persists through sufficiently small $J$-equivariant $C^1$ changes of the envelope. Indeed the Rayleigh quotients change by multiplicative factors tending uniformly to one under pulled-back small diffeomorphisms respecting the plane cut and $J$. In the seam chart one may use the symmetric quadrant map of E on either side of the edge by extending $h$ smoothly to negative arguments. It respects $x=0$, since the diagonal is preserved. Relative maps, cut off transversely as in O2, carry the entire housing. Away from the seam one can use equivariant tubular motions, or extend face velocities and average over the two commuting reflections before taking their flow. The construction uses only changes with uniform small $C^1$ size. Changes of a buried wall alone have no effect on $D$.

Thus in particular the construction in C6 with all actual exterior logarithms removed still excludes **every** legal smooth completion of that fixed exterior. Its nonsymmetric buried face with an invertible pressure projection does not escape (HOU1). A $J$-symmetric exterior model seeking to avoid this obstruction must provide three strictly lower even levels on the entire half, regardless of the chamber's full multiplicity. Breaking $J$ on the exterior removes the even test. The unrestricted test remains.


## N1. Fixed problems, signs and the pressure residual

All volume norms in the exterior are taken in a fixed large truncation when needed. The following details also apply when there are finitely many separate smooth closed Dirichlet components in the room, as a temporary intermediate step.

We recall the boundary estimates used here and give their proofs below in G2. With $T$ the exterior outgoing Dirichlet to Neumann operator on the whole $\partial E$ in the direction into $E$, an outgoing field $W$ with trace $\tilde f$ (zero extension of $f$ to the other face) has
$$
 \|W\|_{L^2(E\cap B_R)}\le K_R\|f\|_2,\qquad
 \Re\langle\tilde f,T\tilde f\rangle
      \le -\|\nabla W\|_{L^2(E\cap B_R)}^2+K_R^2\|f\|_2^2.           \tag{N4}
$$
Initially $\tilde f\in H^{1/2}(\partial E)$. For the first estimate solve the zero-trace exterior outgoing problem with arbitrary $L^2$ volume source supported in the truncation. Green's bilinear identity and symmetry on the sphere give the estimate by the $L^2$ normal derivative bound from G2. The real part estimate is integration of the energy identity, since the real part of the outer sphere map is nonpositive. Local $H^2$ up to the right edge gives $q\in L^2$. The far-field map is bounded from the $L^2$ boundary norm to the uniform norm by (N4), interior estimates on a surrounding sphere and outgoing Green representation. The map for both faces together is injective in the $L^2$ extension. Indeed approximating solutions converge in local $L^2$ up to the boundary by the first estimate, and smoothly on compact interior sets. Green representation outside a sphere passes to the limit. Zero far field gives zero solution by Rellich and continuation. Pairing the approximants with compactly supported smooth tests vanishing on the boundary, whose normal derivative on either open face is an arbitrary compactly supported smooth function there, gives zero limiting data by Green's identity. This proves injectivity, including for merely $L^2$ data.

In the room use the Hermitian form
$$
   b(w,u)=\int(\nabla\bar w\cdot\nabla u-\bar w u).
$$
It acts on tests zero on the buried wall. The bounded Robin trace perturbation of this form is Fredholm of index zero by compact trace into $L^2$ and the coercive shift by twice the mass. Homogeneous solutions have zero trace on $\Sigma$ by the imaginary part and then zero normal derivative there, hence vanish by Cauchy uniqueness. This proves solvability. The same imaginary part gives $\Phi=\sum_j\langle t_j,Ht_j\rangle$. Every Dirichlet mode at one has a nontrivial normal trace on the open face unless it is zero, by the same Cauchy argument. If both $g_j$ are in the real trace space, combine the two real modes with those normal derivatives as real and imaginary parts, and join to $Z$ on $\Sigma$. Values and same-direction normal derivatives agree. This is an $H^1_{\rm loc}$ solution on the entire exterior of $A$ with zero wall trace and the original outgoing scattered field. The seam is on the physical boundary and no interior source is introduced. By uniqueness and reflection through $M$ the far fields agree. Conversely equality implies, by Rellich, equality of the two physical totals on $E$, where the common total has zero trace on both faces and is $Z$. Restriction to the room gives two real modes with the indicated pressures. This proves the assertion about $d$, independent of weight. It also proves the zero interpretation of $\Phi$ by uniqueness of the two auxiliary problems.



## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).


## Z1. Housing and an interior reservoir

We use below the three-lobe construction of O with its analytic-open-face version S and the obstruction (HOU1)–(HOU2). In particular choose the $J$-symmetric envelope version, with $J$ reversing $y$, and take the subsequent changes of the exposed graph sufficiently small in $C^1$ to retain $\lambda_3^+(O\cap\{x<0\})>1$. This is possible by the last part of the housing proof. This fixes the envelope once for all. The housing argument excludes **every** matching completion irrespective of the independent changes below.

Here are useful properties of the **reference** chamber $Q^0$ in this example. It is a topological ball with two disk faces. For the original radial central piece, radial coordinates give the closed interval between the two graphs over a disk, collapsed to a point in each fiber over its boundary. This is a ball, as is seen by parametrizing the corresponding intervals of a round ball over its equatorial disk by the same fractional heights. The three tree attachments of O4 preserve this description up to homeomorphism, replacing a disk of the exposed face by another disk. The small diffeomorphic controls preserve the topology. In particular $\overline{Q^0}$ meets the plane $x=0$ only on the seam.

We need a smooth closed reservoir inside $D=O\cap\{x<0\}$, separated from $\partial D$. It is constructed from a room with the complete isolated first excited doublet at one. On a compact circle of the buried face the real pair of mode conormals never vanishes and winds once around zero, as proved in A4 for the underlying dihedral room. All later changes can preserve this property on a transported circle by continuity of the modes and local regularity away from the seam, as in A4. Therefore three points can be chosen on this face where the **negatives** of the two-component conormals span the plane as a positive cone, for example with successive direction increments $2\pi/3$. Use small disjoint neighborhoods at these points. Elsewhere on that face reserve three independent shape controls by O8, supported in one additional small patch. Their symmetric two-by-two differential is invertible.

We specify how to move the reference chamber off the exposed face without needing a comparison between its new clearance and the cost of restoring the spectrum. First take a small inward parallel copy, rounding the edge inward. Away from the edge the changes can be taken smooth and tending to zero in every local smooth norm. For example use a smooth flow pointing strictly into both faces near the edge and into the single face elsewhere, for short positive time, then round the shifted angle in fixed smooth quadrant charts by a smooth quarter bend of vanishing radius. The flows exist by the inward bisector and partitions of unity. The resulting smooth balls are inside $Q^0$ and contain every compact subset eventually. Their Dirichlet spectra converge by min-max, using zero extension for the lower bound and compactly supported smooth tests for recovery. Normalized eigenvectors converge along subsequences strongly in energy after zero extension by interior testing, compactness and equality of gradient norms with eigenvalues. The two-dimensional frames can be taken convergent by projecting the limiting basis and orthonormalizing.

The same three controls restore the exact full doublet with parameters tending to zero. We record details of the argument used repeatedly below. On a fixed circle isolating the two levels the Dirichlet resolvent from the dual energy space to $H^1_0$ has a uniform bound from the spectral ratio $(1+\lambda)/|\lambda-z|$. Under the control diffeomorphisms, pulled-back mass and energy forms have uniform bounds for two derivatives, by their first-spatial-derivative formulas on fixed supports. Thus a common small parameter ball suffices by Neumann series. Contour projection with the mass operator transports the frames, with uniform derivatives through order two after mass orthonormalization by inverse square root. In the differential of the two-by-two restricted energy matrix minus identity, the frame terms are paired with energy minus mass on a cluster tending to one, hence tend to zero. The form derivatives converge by strong energy convergence, giving the invertible limiting Hadamard matrix of O8. Iterating subtraction of the residual multiplied by the inverse initial derivative is a contraction with norm below $1/2$ on a sufficiently small ball of fixed radius with center drift tending to zero. Thus there are zeros tending to the origin. The controls act inside $D$ at fixed positive distance from its boundary. They may move the new wall through the old **buried** wall, which is allowed. They preserve strict separation of the reservoir from $\partial D$.

The selected three directions persist by local smooth convergence. Make the wall flat on small disks near these points if necessary. Removing the tangent-plane error of a smooth graph on disks of radius $\delta$ by a cutoff costs $O(\delta^2)$ in height and $O(\delta)$ in first derivatives with bounded second derivatives. Retune by the same three controls away from those disks. The normal derivatives still converge uniformly there. Indeed the transported eigenfunctions have bounded local $H^2$ norms by uniform $C^{1,1}$ charts, hence bounded $C^{0,1/2}$ norms. In flattened divergence form the coefficients are uniformly Lipschitz. Boundary $C^{1,\gamma}$ estimates for any fixed $0<\gamma<1/2$ on smaller charts give precompact first derivatives, and the energy limit identifies them. Equivalently one may apply local Dirichlet $W^{2,4}$ estimates in these charts with bounded first order coefficients, using $H^2$ first to put gradients in $L^4$. Such estimates follow on small patches by freezing the continuous principal coefficients, using the constant half-space Dirichlet estimate and absorbing the small second-order perturbation. We can ensure flat disks around three centers $y_l$ with the stated strict cone property, spectral controls clear of all the disks, and the complete doublet restored. Freeze this smooth domain $\Omega$, its orthonormal real basis $u_1,u_2$ and the controls. Write
$$
       \beta=(\partial_\nu u_1,\partial_\nu u_2),\qquad
                         p_l=-\beta(y_l),\quad l=1,2,3.
$$
In particular $\Omega$ is a topological ball with connected smooth boundary.

## Z2. A fixed collar and boundary controllability

Inside $Q^0$ take a thin **fixed** layer $S$ covering the entire exposed face, extending to and retaining the original right-angle seam. The layer is separated from $\bar\Omega$. Use a smooth inward collar of $\bar\Sigma$, with transverse parameter $v\ge0$ and boundary starting at $v=0$. It can be chosen so that the fibers from the seam run along the original buried face. In the smooth quadrant chart take the exact coordinate fibers there and extend the transverse vector field by the inward normal away from the edge. The flow gives this collar by compactness, transversality and the local model.

Take $0<v<h$ and round the corner of the inner end with the old buried arm away from $v=0$, on scale $h$, retaining the whole layer through $h/2$. In the collar coordinates the bend can be chosen monotone as a section joining the vertical side and inner end with constant tangents near the ends. Thus fibers run through intervals. Choose $h$ small enough that the first Dirichlet level exceeds $3$, by integrating along fibers from the zero face. Make a small interior patch of the inner end flat by a local change away from all other boundaries, retaining the gap, product topology and coverage to depth $h/3$. Denote a smaller open flat patch by $U$. All this is at fixed positive distance from $\bar\Omega$ and the layer will not change in a neighborhood of the exposed face. The buried boundary of $S$ is a disk.

The region between $S$ and $\Omega$ inside $D$ is connected. For the layer alone this follows by detouring over its connected inner boundary inside $D$, since its ends reach $\partial D$ only along the rim of that inner disk. The same detour works around the separated interior ball. More explicitly, an interior path can be chosen transverse to the smooth inner boundary pieces it meets, away from the seam, and each excursion replaced by a path close to a compact arc on the connected face, on the desired side. Each of these detours can avoid the other body. The same argument lets us reserve a small patch and neighborhood at the spectral controls.

Define $T_S f$ to be the outward normal derivative on $\Sigma$ of the solution of $(\Delta+1)w=0$ in $S$ with Dirichlet values $f$ supported on $U$ and zero elsewhere. For **every nonempty open subdisk** $U'\Subset U$,
$$
       \overline{T_S(C^\infty_c(U';\mathbb R))}^{\,L^2(\Sigma)}
                                = L^2(\Sigma;\mathbb R).            \tag{Z3}
$$
The proof does not require continuation of the target through this layer. Approximate an orthogonal test $v\in L^2(\Sigma)$ by smooth compactly supported data on the open face. Solve the homogeneous Dirichlet extension problem from these approximants, with zero trace elsewhere.

The solutions converge in $L^2(S)$ by transposition against the Dirichlet volume inverse. This inverse maps $L^2$ to $H^2$ by the gap and the right-angle estimate G2, hence its normal trace is bounded in $L^2$. The convergence of the extensions is smooth up to compact subsets of $U$ by local homogeneous estimates (also by odd reflection there). By Green's identity the normal derivative of the limit is zero on $U'$, with zero Dirichlet values there. Cauchy uniqueness forces a zero limit on $S$. Green's identity with zero-value tests realizing arbitrary smooth compactly supported normal derivatives on the open face $\Sigma$ gives $v=0$. This proves (Z3).

This argument gives a real kernel $K_S(\cdot,z)$ of $T_S$ that is smooth in $z$ on $U$ with values in $L^2(\Sigma)$. Indeed the transposed map takes $L^2(\Sigma)$ to functions bounded with every derivative on compact subsets of $U$. Use Riesz representation of evaluation, with derivative estimates and Taylor remainders to verify norm smoothness. Throughout the argument the estimate at a right edge can be obtained by flattening a face by normal coordinates and reflecting its zero Dirichlet solution oddly across that face. Normal-tangential principal coefficients vanish there and the reflected coefficients are Lipschitz. Orthogonality makes the other face $C^{1,1}$ after reflection. The local Dirichlet $H^2$ estimate on this smoothness class follows by testing tangential difference quotients in flattened charts and solving for the remaining second derivative. Thus none of the remote-kernel arguments requires smoothness at the edge beyond the hypotheses.

## Z3. A one-patch version of the positive port construction

This and the next two sections rederive the needed small-window mechanism of R848 (R2476, Appendix IV) for the crossing geometry. In place of a preassigned continued collar trace use (Z3). At stage $j$ take a subdisk $U_j\Subset U$ of radius tending to zero. Choose a real pair $f$ supported smoothly in it with $\|T_S f-g\|_2<1/j$, acting componentwise. All magnitudes and derivatives of $f$ may depend on $j$. There are smooth positive weights $w_l$ on a compact disk in $U_j$ containing its support with $\sum_l p_l w_l=f$ there.

Use a fixed real right inverse of the two-by-three matrix of the $p_l$, adding a sufficiently large positive multiple of a strictly positive kernel vector. By quadrature and norm continuity, choose finitely many distinct pairs of sites $(Y_i,Z_i)$ on the three flat reservoir disks and on the receiving subdisk respectively, with all sites distinct on each side, and weights $b_i>0$ such that
$$
 \left\|g-\sum_i b_i[-\beta(Y_i)] K_S(\cdot,Z_i)\right\|_2<2/j .     \tag{Z4}
$$
Indeed at each quadrature node use three sites arbitrarily near that node with weights equal to its positive area weight times $w_l$. Place their partner sites arbitrarily near the corresponding $y_l$. For this finite step the large total mass is fixed before the displacements are chosen.

We specify a routing that will permit the entire family to have genus zero. There is a smooth embedded product of a closed two-disk with a closed interval, between a disk patch of $\partial\Omega$ containing the entry sites and a disk patch within the flat part of the inner wall of $S$ containing the receiving sites. Its interior is in the intervening region, away from the controls, plane and seam. To construct it, enclose the three small entry patches in a larger disk in the reservoir boundary disjoint from the control patch. Such a disk is obtained by joining the three patches by a simple tree on the sphere, avoiding the control disk, and taking a narrow smooth neighborhood. Push off the disk along a short normal collar, then shrink the parameter disk smoothly to a small one in this collar. More precisely in collar levels use embeddings of the parameter disk in the original disk that start at identity, then become contraction in a fixed disk parametrization. At the other end do the same. Join the two small ends along a smooth simple interior arc normal near both ends. This arc exists by connectedness and polygonal perturbation off the collar parts, which can be chosen short after the arc has been selected. A sufficiently thin normal tube along the arc and a smooth choice of disk frames join the ends. One can pass from the contracted charts to round disks by interpolation on still shorter collars, since rescaled very small disks are close in $C^1$ to their invertible linear charts and those can be joined to round ones with consistent orientation. This constructs the product, with normal straight end coordinates near the flat patches.

Arrange small parameter disks centered on a common diameter, in any chosen order, so that their ends at time zero and one are centered at the specified $Y_i,Z_i$. This is obtained by changing the product parametrization through a path of disk diffeomorphisms constant near both ends. To see this, move a finite configuration by interior bump flows, one point at a time on arcs missing all stationary points, via auxiliary locations if necessary. At each site a flow linear near the site can prescribe any positive-determinant correction of the frame by following a matrix path from identity. After that the required local change to make the end parametrization an exact isometry in the flat site chart is identity to first order there. A cutoff interpolation on sufficiently small disks gives a diffeomorphism isotopic to identity. The end patch outside the flat sites only needs a normal collar. Use one common small parameter radius $\eta$ and straight round ends in physical space. The resulting separate smooth tubes have fixed product charts prior to shrinking their sections.

Let $B_\eta$ denote $S$ with those tubes attached through the receiving disks, still closed at the reservoir ends. Corners away from the seam in this intermediate step need only be Lipschitz. Its first Dirichlet eigenvalue is greater than two for small $\eta$, by compactness. Indeed normalized zero extensions bounded in $H^1$ converge subsequentially strongly in $L^2$ in a fixed ball. Vanishing added volume implies a limit supported on $\bar S$, hence in $H^1_0(S)$ by the Lipschitz boundary. Use the Rayleigh bound. Let $K_{B,i}$ denote the conormal on $\Sigma$ for Dirichlet input a unit point at the flat sealed center $Y_i$. It is the value there of a kernel smooth in the input variable with values in $L^2(\Sigma)$. This follows for this Lipschitz body by the same transposition argument as in Z2 using **local** edge and smooth estimates near the closed face and the inlet. In detail the inverse of the volume problem is bounded into energy, and the local $H^2$ estimates applied with cutoffs bound its conormal near these observation sets. Data mollified at the inlet give smooth convergence off the input on smooth patches and convergence in energy away from it by a local cutoff and the weak equation. For the point distribution itself, subtract the singularity with a cutoff of the flat half-space Poisson kernel of $-\Delta+1$. In the interior where the cutoff equals one its residual for $-\Delta-1$ is twice this kernel up to sign. The kernel is $O(r^{-2})$, hence locally in $L^{6/5}$, and its mollifications in the boundary variables converge in that space. The remaining residual from cutoff derivatives converges smoothly. The Dirichlet volume inverse is bounded from $H^{-1}$ to energy, proving the asserted convergence away from the point. The nontrivial limit is nonnegative by the ground-state bound applied to negative parts for nonnegative approximants. The local singularity cannot be canceled by an energy correction since the Poisson singularity is not in $L^2$. Interior strong positivity follows.

Write $d_l$ for its nonnegative traces on the receiving mouths, $m_i=\sum_l\int d_l>0$. We have, at this fixed layout,
$$
                    K_{B,i}/m_i \to K_S(\cdot,Z_i)
                               \quad\text{in }L^2(\Sigma).          \tag{Z5}
$$
Here $m_i$ can be as small as the geometry requires. At a passive mouth $l\ne i$ balance the conormals of $S$ and the tube, testing against $d_l$. The passive tube form is nonnegative by transverse Poincaré with side trace zero, since the product is smoothly embedded with fixed metric bounds. On $S$ the diagonal form with input $d_l$ controls the whole $H^1$ norm squared of its extension by the same fiber bound from the zero face used in Z2 (take the layer that thin). Its lower bound is $c\eta^{-1}\|d_l\|_2^2$ by the $H^1$ trace into $L^4$ on the fixed layer and the disk area. Traces extended by zero off a mouth are legitimate, by localization of the trace on $S$. The other mouths give a cross term bounded in modulus by $C m_i\|d_l\|_1$ by smoothness of the off-diagonal kernels on separated flat patches, which follows by the local estimates just used. Hence $\int d_l\le C\eta^3 m_i$. The restriction to $S$ has exactly the mouth inputs. Norm continuity of its kernel and concentration of normalized mass now prove (Z5). Choose $\eta$ small enough for error below $1/j$ on replacing all $K_S$ in (Z4) by these normalized kernels, with the indicated weights. Also require added volume below $1/j$ and the further small section bound in Z5 below. Freeze $\eta$ and the resulting positive masses.

## Z4. Small windows with the cluster removed

At each entry open a round disk of radius $a_i=\epsilon r_i$ between reservoir and tube. For now the remainder of the common cut is a closed zero-thickness Dirichlet screen. The multipliers $r_i>0$ will be fixed at this layout before $\epsilon$ is sent to zero. Call the connected intermediate room $W$. Its Dirichlet spaces converge to the separated sum on $\Omega,B_\eta$. In fact bounded zero extensions have weak limits with zero trace on each screen away from its center, thus zero trace almost everywhere on the cut on either side. Elsewhere the zero-boundary condition passes by the unchanged local Lipschitz charts. Conversely smooth compactly supported functions in either summand supply recovery. This proves spectral and frame convergence by min-max and compactness as in Z1. For the non-Lipschitz screen itself use the closure definition of $H^1_0(W)$. Near a smooth rim curve the trace description is justified by deleting its neighborhood with logarithmic radial cutoffs with Dirichlet energy tending to zero, initially truncating the function to be bounded. Away from these curves it is just the two flat trace conditions on the cut, or ordinary Sobolev matching on the open disk. In particular traces of members on the windows belong to the spaces of $H^{1/2}$ functions zero extended from these disks, and arbitrary such traces may be tested by simultaneous lifts on both sides. Equivalently approximate the zero-extended disk functions by inward dilation and mollification.

The control argument of Z1 again restores the full doublet at one, with parameters tending to zero. Write $\Omega_t$ for this retuned reservoir. For a normalized eigenfunction $\phi$ from the converging frame let $a$ be the projection of $\phi|_{\Omega_t}$ on the **two-dimensional cluster of the isolated reservoir** $\Omega_t$ near one. With $\gamma$ the common window trace extended by zero, the exact interface equation is
$$
 (\Lambda_{\Omega_t}^{\perp}+\Lambda_{B_\eta})\gamma
                        =-\partial_\nu a\quad\text{on the windows}.  \tag{Z6}
$$
Both normals are outward from their own parts. The first operator returns the conormal of the extension orthogonal to the reservoir cluster with interior residual in that cluster. Such an extension is unique by the complementary Dirichlet gap. It is precisely $\phi-a$ on that side. The other operator is the usual nonresonant one. This derives (Z6) also when the isolated room is resonant.

On the flat entry patches this sum compressed to the windows is the direct sum of the compressed plane multipliers $2|D|$ plus a jointly $L^2$-bounded remainder uniform in $\epsilon,t$ for the fixed layout. To verify it, start with the negative-energy Poisson extension. In a half-space its Fourier solution is $e^{-v\sqrt{1+|\xi|^2}}\widehat\gamma$, with $v$ inward distance. It maps $L^2$ to $L^2$ on the volume and has boundary multiplier differing from $|D|$ by a bounded one. Cut off in protected flat charts, using smaller concentric patches for the data. Errors of localization are bounded into $L^2$ of the volume by off-diagonal smoothness, directly from the decaying Fourier formula by integration by parts, and the volume correction has $L^2$ conormals on all the window patches by the fixed local $H^2$ estimates. From this extension subtract the selected spectral projection on the reservoir side, then add the complementary volume inverse of $-\Delta-1$ applied to twice the projected-off extension. On the other side use the full inverse. These operations change the conormals by bounded $L^2$ operators by the gaps and the same local estimates. The change of $t$ is supported away from all entries.

The compression of $2|D|$ on the unit plane disk with zero extension has bounded inverse on $L^2$, by the fractional difference form integrated against points outside twice the disk. Put $c_*=\langle 1,(2|D|_{\rm disk})^{-1}1\rangle>0$. Scaling its inverse to radius $a_i$ costs $O(a_i)$ in $L^2$. Thus the bounded remainder in (Z6) is absorbed, and $\|\gamma\|_2=O(\epsilon^2)$ since the right hand side has norm $O(\epsilon)$. Rescale $\gamma(Y_i+a_i v)=a_i G_i(v)$. The remainder in the equation for $G_i$ is $O(\epsilon)$ in unit-disk $L^2$ because all $r_i$ are fixed and positive. The conormal of $a$ converges smoothly on the patches by the cluster convergence and local boundary estimates. Therefore for frame component $k$,
$$
 \epsilon^{-3}\int_{i}\gamma\to-c_*r_i^3\beta_k(Y_i),
                \qquad \|\gamma\|_1=O(\epsilon^3).
$$
The remote $L^2(\Sigma)$ kernel is smooth in the entry variable. Applying it on $B_\eta$ gives convergence of the pair of modal conormals divided by $\epsilon^3$ to $\sum_i c_*r_i^3[-\beta(Y_i)]K_{B,i}$. Set
$$
                    r_i^3=b_i/(c_*m_i).
$$
Now choose $\epsilon=\epsilon_j$ sufficiently small for an additional error below $1/j$, for strictly embedded windows well inside the entry disks, and for control parameters and energy frame errors relative to the original reservoir below $1/j$. We may require $\epsilon_j<1/j$. Put $\alpha_j=\epsilon_j^3$.

## Z5. Removing the screens and all the handles

We detail this step because keeping a growing number of handles would not yield the claimed fixed topology. All limits in this paragraph are taken with the finite layout, tubes and windows fixed. Use product coordinate $\tau$ from 0 at the reservoir to 1 at the layer, exactly physical distance near the entry disks. First decrease each entry radius to $a_i-\delta$ and keep that section on $0\le\tau\le\delta$, stepping out to the full tube radius $\eta$ thereafter. Take interiors at step edges, with the ordinary smaller open disk continuing through the interface. The result has positive material in place of every residual screen, with piecewise smooth Lipschitz walls. It is a subdomain of the screened room and contains every compact subset eventually. Dirichlet convergence follows by the closure definition and compact tests. Restore the two-by-two system at each stage by Z1. More precisely before retuning one uses these convergence arguments with the previous controls frozen, then applies small additional changes on the same remote patch. The differential stays uniformly invertible, since in the initial window limit it tends to the reservoir differential and all subsequent changes can be as small as desired in their effect on that matrix.

Next add a thin **fluid** strip in every section covering the line segment from the first center to the last. Use in the small section width $\kappa$, in the large section width $2\kappa$, much smaller than every disk radius. Thus in each region the joint section is one disk topologically, the closure of the smaller inside the larger. Indeed the sections along the diameter have positive transverse interval lengths between the two extremities and piecewise smooth upper and lower boundaries with only transverse corners. Round these two-dimensional corners outwards by arbitrarily little preserving compact inclusion. This changes the geometry only within the product. The new room is still Lipschitz. At a step or terminal there is a plane and a transverse side, with corners of the section already rounded. It consists topologically of two balls joined by **one** product handle along one disk at each end. The step merely joins two solid cylinders along one disk, with a surrounding annular shoulder. The union is a ball. This follows also by taking each gluing disk on the boundary sphere to a hemisphere by a boundary homeomorphism, extended radially into the ball. Its remaining buried boundary is a disk.

As $\kappa\downarrow0$, with vanishing rounding, the added volume tends to zero. A bounded weak limit of the zero extensions vanishes outside the previous Lipschitz room almost everywhere by strong $L^2$ compactness and vanishing extra volume. It therefore belongs to the old zero-trace space. Recovery uses compact interior tests. Thus the spectrum and frames converge again and the same controls retune. Finally smooth the remaining buried edges away from the fixed collar and the control patch. Here are details ensuring that this last operation is allowed. On each compact collection of such corners there is a smooth vector field strictly transverse into the domain throughout a neighborhood of the nonsmooth set. Use inward directions of graph charts, restricted to smaller neighborhoods where each has uniformly negative product with every limiting exterior normal. Patch by a partition of unity, preserving the strict inequalities. Short flow lines make the boundary a Lipschitz graph locally. Use finitely many local positive-inside Lipschitz defining graphs and their partition sum, whose cutoff derivative errors vanish at the wall. The field derivative is bounded below on a smaller tube. Convolution preserves a positive lower bound by uniform continuity of the field and bounded gradients. Blend into the smooth defining functions away from the corners by a fixed cutoff, with arbitrarily small derivative error there. The zero sets move along the short flow lines by uniformly vanishing distances, giving homeomorphic rooms. Compact interior tests and weak support give Dirichlet convergence as before. Retune once more.

During each of these convergence arguments the domains coincide near the closed exposed face. For converging frames the conormals there converge in $L^2$ by the local $H^2$ estimate of Z2 on differences, since both modes and their equations converge in energy and $L^2$ respectively. Thus take the errors in these conormals over all replacements below $\alpha_j/j$, the additional volume and energy frame errors below $1/j$ and the control changes small enough for convergence to the original reservoir geometry on its fixed patches. This proves (Z1) and the asserted uniform adjacent gaps. The resulting rooms contain every compact subset of $S$ and $\Omega$ eventually, have extra volume outside those two parts tending to zero, and agree with $Q^0$ in a common neighborhood of $\bar\Sigma$ relative to the envelope.

For clarity the material $A_j$ is the open part of $O$ left after removing the closed room. The interior of the room lies in $x<0$, and its closure touches the mirror plane only at the seam. The remaining wall is its buried disk joined to $M\Sigma$, smooth including the seam by the fixed collar. These disks make a connected embedded sphere. The material is its bounded side. Its only boundary is this sphere, the open remainder is nonempty, bounded and locally on the correct side, so separation gives the assertion. Its exterior consists of the room, the exterior of the envelope and the shared open interface, hence is connected. The reflected body is legal, fills the entire room and has the corresponding disjoint room on the other side. There is no hidden common fluid. The two room volumes have a fixed positive lower bound. This verifies the physical geometry and both genus assertions.

There is a cross section in the middle of the product through which any interior path from a fixed ball of $\Omega$ to a fixed ball of $S$ must pass. Before the final smoothing it has a neighborhood with straight product coordinates, and the corners of the sections can be rounded there in exactly the same way for a whole interval of times. Leave that part unchanged in the last smoothing. Every point on the section is within $C_j\eta$ of the boundary, by the transverse widths and the Lipschitz constant of the product map fixed before $\eta$. This conclusion holds also at the added web. At the choice of $\eta$ impose $C_j\eta<\exp(-3M_j-j)$.

Let a flow from a fixed bounded connected Lipschitz reference room have length $L$ in the specified norm. Its endpoint and inverse are $e^L$-Lipschitz by the differential inequality for distances. The preimages of the two ball centers have distance at least $c e^{-L}$ from the reference boundary. They can be joined in the reference room with clearance at least $c' e^{-L}$. In finitely many smaller boundary graph charts move inward along the graph vertical to a fixed positive depth, with clearance bounded below by a fixed multiple of the starting clearance up to that depth. Cover the remaining compact core by finitely many interior balls and connect their centers by finitely many fixed interior paths. The transported path has clearance at least $c'e^{-2L}$. Comparison with the section proves the claimed lower bound eventually for every such fixed reference, including any fixed earlier member.

## Z6. Physical fields, including the actual interior blowup

Let $d_j$ be the unweighted distance to the trace pair space, comparable to $\sqrt{\Psi_j}$. By (Z1), $d_j\to0$ and the two-by-two matrix pairing the conormals with the data, divided by $\alpha_j$, tends to the positive definite Gram matrix of the two data. Independence follows also by Cauchy uniqueness on an open patch for any real projection of $Z$ vanishing there with derivative, since a nonzero real projection of $e^{iz}$ cannot decay at infinity. Exact zero of either loss is excluded by N1 and the housing test.

In each case take $u$ to be one of the two Robin solutions or the restriction of the actual total $U_{A_j}$. Write $t=u|_\Sigma$ and let $w$ be $u$ with its $L^2(Q_j)$ projection onto the entire doublet removed. Then $t$ is orthogonal to both real conormals by testing the equation with the two modes, and $w$ has the same trace and still solves the interior equation. Write $G$ for $g_1,g_2$ or $q$ respectively. The outward derivative of $u$ is
$$
 G+L t,\qquad L t=-Ct\quad\text{or}\quad L t=T\tilde t|_\Sigma .
$$
The latter follows by subtracting the actual envelope total and using the outgoing exterior solution, not an approximation to the exterior condition. In particular for the physical choice the zero-extended trace is in $H^{1/2}(\partial E)$ and its norm is bounded uniformly by $C\|w\|_{H^1(Q_j)}$. Indeed use the fixed collar and the zero trace on the buried arm. In quadrant coordinates straighten the two arms of $\partial Q_j$ into the two halves of a plane by a bi-Lipschitz change, use the ordinary full trace, and identify the zero half with the other exterior face in the corresponding straightened coordinates. Away from the edge only the usual trace estimate is needed.

Orthogonality of $t$ kills the omitted conormal terms, giving
$$
  b(w,w)=\langle t,G+Lt\rangle,\qquad
  \|\nabla w\|_2^2\le\|w\|_2^2+d_j\|t\|_2+C\|t\|_2^2.              \tag{Z7}
$$
Here N1 supplies the outgoing sign. The imaginary part gives $\langle t,Ht\rangle\le d_j\|t\|_2$ for the Robin choice. For the physical choice it bounds the outgoing flux of $U_{A_j}-Z$ by $d_j\|t\|_2$. This flux equals the squared $L^2(S^2)$ norm of the far-field difference divided by $16\pi^2$, by the radiation law and Green's identity.

We claim $\|w\|_{H^1(Q_j)}\le C d_j$. Otherwise normalize by its energy-space norm on a violating subsequence, writing again $w,t$ for the normalized quantities. In (Z7) and the flux bounds replace $d_j$ by a number tending to zero. Extend by zero within the fixed housing, which is allowed across the buried zero wall. These extensions are bounded in $H^1(D)$ with strong subsequential convergence in $L^2(D)$ and strong convergence of the traces in $L^2(\Sigma)$ by the fixed layer. The housing has Lipschitz charts, including the sector cut at the rim. In either case the limiting trace is zero by coercivity or by N1 injectivity for the fixed exterior. The weak limit is supported on $\bar S\cup\bar\Omega$ by vanishing extra volume. It has zero trace on the housing boundary (also on the plane since each extension does). Thus the limit restricts to $H^1_0$ on each of these two separated Lipschitz domains. Interior testing there gives the Helmholtz equation since compact subsets eventually lie in the rooms. Orthogonality to the reservoir doublet passes by strong convergence of the frames. Hence the limit is zero on both components by their complete spectra. Equation (Z7) now contradicts the normalization. This proves the claim.

It gives the Robin bound for $\Phi_j$, the asserted physical trace estimate and by N1 and mirror symmetry of $Z$ both far-field estimates. Finally let $a_k$ denote the coefficients of the removed physical projection. For any fixed smooth real test on the open exposed face, use a fixed smooth lift supported in the common collar. The conormal of $w$ paired with this test is $O(d_j)$ by its equation and the energy estimate. The exterior correction paired with it is also $O(d_j)$ by the full zero-extended trace estimate and bounded exterior map. Consequently
$$
       \sum_{k=1}^2\alpha_j a_k
            \big\langle f,\alpha_j^{-1}\partial_\nu e_{k,j}\big\rangle
                         =\langle f,q\rangle+O_f(d_j).
$$
Choose two such tests giving an invertible limiting matrix by independence. This proves $\alpha_j(a_1,a_2)\to(1,i)$. The real projections of this limiting pair all have length one as phase varies. Orthogonality to the real basis gives the lower bound in (Z2). Positivity and convergence of both losses permit successive simultaneous halvings by subselection. This completes the proof.

## Z7. Uniform variant of the conormal approximation

One further assertion concerns (Z1) and the geometry and spectral conclusions of Z1–Z5 only. Let $s$ be a smooth positive weight on the open face agreeing near the seam with the distance to it. Fix $0\le\sigma<1/2$ and put $X=L^2(\Sigma,s^{-\sigma}dS)$. For any real pair $p(c)$ in $X^2$ depending affinely on a parameter $c$ in a finite-dimensional compact closed ball, replace $g$ in (Z1) by $p(c)$. The approximation in $X^2$ can then be made uniform with $\alpha_j$ independent of $c$, with continuous families of smooth rooms and continuous orthonormal eigenframes at each $j$. This variant does not assert (Z2) for a changed target.

Here are the details. Local $H^2$ bounds used for conormals give $H^{1/2}$ on the smooth closed face with boundary, hence $L^4$, which embeds in $X$ by $2\sigma<1$. All the remote kernel estimates and convergence of conormals therefore apply in $X$. In the transposition proof of density, an annihilator in the dual of $X$ is approximated by smooth compactly supported data in that dual with respect to the unweighted pairing. The volume inverse now has conormal bounded into $X$, sufficient for the same $L^2$ volume convergence, and the test at the end still identifies the annihilator on the open face. Likewise evaluation and derivatives on the flat remote patches of the transposed extension are continuous linear functionals on this dual. Reflexivity gives the asserted kernel smoothness into $X$.

Apply density separately to all the finitely many affine coefficients of $p$, with the same receiving disk, and use a common positive offset in the kernel direction for the entire parameter ball. The finite quadrature weights are continuous and strictly positive with uniform lower and upper bounds at each fixed step. This uses the same reference sites for the whole ball and the finite sum of the kernel continuity estimates on the coefficients. All chart and tube choices through (Z5) are then common. The $r_i$ at a fixed step range over compact positive intervals. The spectral convergence for shrinking windows is uniform by the same weak-limit argument along arbitrary parameters, and the estimates after (Z6) are uniform on these intervals. At fixed small $\epsilon$ the dependence on radii is continuous, by radial diffeomorphisms on the protected flat charts moving the rims identically on both sides and interpolated to identity before the tube sides. The frames throughout can be chosen by projection of the two fixed reservoir vectors and mass Gram normalization. The uniform contraction of Z1 in the three controls gives continuous roots.

For the remaining approximations uniformity follows again by taking a subsequence of the parameters converging in their compact ball. At fixed $\epsilon$ the varying limiting screened rooms can first be identified by the local radial maps tending to identity for converging radii, so the weak-limit and recovery proof with $\delta\to0$ still applies. For the web limit at fixed positive $\delta$, the previous Lipschitz rooms vary by smooth changes of the small radii (supported clear of the larger tube sides), and the vanishing extra volume proof applies unchanged. At fixed $\kappa$ the strip-disk crossings are transverse throughout the parameter ball. One can round them continuously and smoothly in the spatial variables by using a fixed small smooth rounding of a quadrant in the two defining coordinates of each crossing, translated with the intersection. The final step and end edges are disjoint smooth closed curves with smooth transverse charts varying continuously. Use common sufficiently small rounding sizes by compactness. In particular for these edges one may simply round the quadrant or its complement in the product of signed section distance and axial distance, with one fixed smooth bend equal to the straight arms outside the rounding interval. This produces continuous smooth boundaries at each fixed final scale, and the same compact-interior and weak-support proof for shrinking that scale along parameter subsequences. At each positive scale continuity of projections and controls follows from the local charts (or transport by nearby graph maps of the rounded curves), and limiting differential invertibility is uniform by the same energy convergence. The estimates through the collar are uniform. These choices prove the stated variant.


# Auxiliary four-power statement and proof

Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$
Prove well-posedness, independence of the two real inputs, $V^t=V$, $-\Im V\ge0$ and $\Phi=0$ exactly for equality of the two complete complex far fields, without restrictions on multiplicity. Give the shape derivative with $O$ fixed.

Use the following one fixed operator for descent. In a face geodesic collar of $\Sigma$ let $s$ be distance from the seam, $\theta$ arclength on it, $\chi$ a real smooth cutoff supported in the collar and equal to one near zero. Put
$$
 a_p=\chi s^{\alpha_p},\quad
 128\alpha=(34,35,38,44),\quad i(p)=(1,2,1,2)_p,\quad
 \zeta=(1,1,i,i),\quad
 C=i\,\mathrm{Id}+\epsilon\sum_{p=1}^4
 \zeta_p(a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p).
$$
Here $(a\otimes g)w=a\int_\Sigma gw$ and $0<\epsilon$ is sufficiently small as specified below. Show that every $\Phi>0$ admits a strict descent by a real smooth normal velocity compactly supported in $I$, preserving legality, and derive quantitative lower bounds in each $C^m$ velocity norm. Prove the actual curved-edge expansion through the powers $1+\alpha_p$ in $\partial_\nu v$ and a stronger bound near small mismatch if the leading real pressure vectors at the seam span $\mathbb R^2$. Give a nonlinear step with a second step on the updated body and specify what the resulting level estimates do and do not pay for. No existence of a zero or decision of general uniqueness is asserted.


### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. We prove below that $g=sG(\theta)+O(s^{2-1/16})$ with smooth coefficients and differentiated estimates. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.

### First variation and admissible graphs

Use normal speed $h\in C_c^\infty(I;\mathbb R)$ with the $Q$ sign, extend $h\nu$ smoothly by a vector field $Y$ supported near that compact set off $\Sigma$ and the seam, and use $\mathrm{Id}+\tau Y$. Near $I$ it changes the boundary of $A$, and its reflection changes $B$ on $MI$. Both are diffeomorphic motions preserving their exteriors. Supports can be taken inside $B\cap\{x<0\}$ and respectively $A\cap\{x>0\}$. This leaves $O,\Sigma$ fixed, preserving the partition, connectedness and the smooth joins. Pullback keeps the load and boundary form fixed. In the volume it replaces the identity by $J D^{-1}D^{-t}$ and mass by $J$, $D=\mathrm{Id}+\tau DY,\ J=\det D$. Inversion in bounded operators is analytic for small $\tau$. Thus $DV_{ij}=-a'(v_i,v_j)$ by symmetry. The differentiated form is the integral of the divergence of
$$
 Y(\nabla v_i\cdot\nabla v_j-v_i v_j)
  -(Y\cdot\nabla v_i)\nabla v_j-(Y\cdot\nabla v_j)\nabla v_i .
$$
This identity follows by differentiation and the equation on the support, where smoothness up to $I$ is local. The only flux is $-h b_i b_j$, $b_j=\partial_\nu v_j|_I$. Therefore with $b=(b_1,b_2)^t$,
$$
 DV_{ij}[h]=\int_I h b_i b_j,\qquad
 D\Phi[h]=-\int_I h\,\Im(b^t b).
 \tag{R2}
$$
The full nonlocal transpose has already been used in $a$. There is no Hermitian factor in (R2). For the specified finite sum it suffices to fix
$$0<\epsilon\le [4(1+\sum_{p=3,4}\|a_p\|_2\|g_{i(p)}\|_2)]^{-1}$$
since each rank-two summand has norm at most $2\|a_p\|_2\|g_{i(p)}\|_2$. This gives $H\ge\mathrm{Id}/2$. From here on we use that same fixed choice.

### Right angles with an edge variable

Here are details for the estimates used in the power extraction. Work on a small edge collar of either domain, with coordinates $(s,y,\theta)$ and $s=r\cos\varphi,\ y=r\sin\varphi,\ 0<\varphi<L=\pi/2$. The edge parametrization is denoted $P(\theta)$. Add the two face geodesic parametrizations and subtract $P(\theta)$ to get the collar map. In the chamber the positive $s$ axis lies in $\Sigma$ and the positive $y$ axis in $I$. In the exterior use $\Sigma,M\Sigma$ respectively. The differential is orthonormal at the edge. By smoothness, compactness and transversality these are valid charts for small $r$. In each such chart write $O_*(r^\lambda)$ for a bound by a constant times $r^\lambda$ also after any fixed number of $r\partial_r,\partial_\varphi,\partial_\theta$ differentiations (on faces use the tangential ones). Bounds at a given finite derivative order below only need finitely many smooth norms of the data. The leading transverse operator is $\Delta_\perp=\partial_s^2+\partial_y^2$. The difference $\mathcal D=\Delta+1-\Delta_\perp$ has smooth coefficients with pure transverse second order coefficients $O(r)$. It maps $O_*(r^\lambda)$ to $O_*(r^{\lambda-1})$. The outer derivatives on the two axes are respectively $-\partial_y$ and $-\partial_s$, each plus a first order smooth operator with coefficients $O(r)$. Thus these corrections take $O_*(r^\lambda)$ to $O_*(r^\lambda)$.

First, the local fields $u=Z$ or $u=v_j$ satisfy $O_*(1)$. We give the regularity argument for $Z$ first, and use the resulting estimates on $g$ before applying it to $v_j$. In the mixed case write the finite rank feedback as prescribed scalar multiples of functions on $\Sigma$, leaving only the local $i\gamma$ on the left. Each scalar is bounded by a fixed multiple of the $H^1$ solution norm. All edge-tangential derivatives of the resulting Neumann data are locally $L^2$ up to the edge and $O_*(1)$ off it. The DD case has zero data.

In the weak equation on the collar, local tangential differences in $\theta$ give $\partial_\theta^j u$ locally in $H^1$ up to the edge for every $j$. Explicitly one translates in the periodic coordinate, subtracts and divides by the increment, and tests by the conjugate difference times a squared radial cutoff. The principal form bounds the cut-off gradient by ellipticity, up to a multiple of the $L^2$ norm of the difference, bounded by the previous $H^1$ norm. The leading boundary term $i$ times the real translated density has zero real part in this test. Coefficient differences are bounded times earlier $H^1$ norms in the volume and earlier trace norms on the face. The data differences are bounded in $L^2$. Cauchy's inequality with absorption and the trace inequality $\|w\|^2_{L^2(\partial)}\le\eta\|\nabla w\|_2^2+C_\eta\|w\|_2^2$ bound the cut-off $H^1$ norm independently of the increment. Dirichlet conditions are preserved throughout. Passing to weak limits and iterating the differentiated equation with nested cutoffs gives the claim.

By one-dimensional Sobolev embedding this gives, uniformly at each $\theta$, bounded transverse $H^1$ norms of $\partial_\theta^j u$. Poincaré in the transverse angle, using at least one zero face, bounds the transverse integral of $|\partial_\theta^j u|^2/r^2$. On any physical coordinate box of side comparable to $r$ in a dyadic annulus the three-dimensional $L^2$ norm of each such derivative is therefore $O(r^{3/2})$. After isotropic scaling the $L^2$ norms are bounded. Cover by smaller boxes meeting at most one face and use ordinary local elliptic estimates there. For clarity, the estimates used on nested boxes for a smooth uniformly elliptic scalar equation bound the smaller $H^{l+2}$ norm by a multiple of the larger $L^2$ norm, the $H^l$ norm of its right side and, on a flat face, the $H^{l+1/2}$ conormal or $H^{l+3/2}$ Dirichlet data norm. A smooth bounded zeroth order term on a conormal face is allowed. Scaled coefficients have uniform smooth bounds and the conormal data acquire a factor $r$. For tangential derivatives the differentiated volume and boundary terms involve only lower tangential derivatives with bounded scaled coefficients applied to at most two and one scaled derivatives respectively. Induction in $j$, with all finite orders available for the preceding $j$, and Sobolev embedding give $O_*(1)$.

Use the following elementary improvement. If $u=O_*(1)$, $\Delta_\perp u=O_*(r^{\lambda-2})$ with zero upper Dirichlet and either zero lower Dirichlet or $-\partial_yu|_{y=0}=O_*(s^{\lambda-1})$, then for positive $\lambda$ outside the angular spectrum of degrees,
$$
 u=\sum_{0<\mu<\lambda} d_\mu(\theta)r^\mu e_\mu(\varphi)+O_*(r^\lambda).
 \tag{R3}
$$
The pairs are $(2j,\sin(2j\varphi))$ for DD, $j\ge1$, or $(2j+1,\cos((2j+1)\varphi))$ for ND, $j\ge0$. To prove this write $t=\log(r/r_0)\le0$. In the mixed case subtract a smooth angular multiple of $r$ times the given conormal on the lower axis, choosing the angular multiplier with derivative $-1$ there and zero near $L$. This subtracts $O_*(r^\lambda)$. Now $\partial_t^2+\partial_\varphi^2$ has right side $f=O_*(e^{\lambda t})$ and homogeneous boundary conditions. For a normalized angular component a bounded particular solution on $t<0$ is
$$
 -\int_{-\infty}^0 e^{-\mu|t-\tau|}f_\mu(\tau)\,\frac{d\tau}{2\mu}.
$$
The remaining bounded homogeneous solution is a multiple of $e^{\mu t}$. For $\mu<\lambda$ extract the $e^{\mu t}$ coefficient of the integral by extending the part with $\tau>t$ down to $-\infty$. The difference is $O(e^{\lambda t})$. For all higher modes together the angular $L^2$ bound follows by Minkowski, with kernel dominated by $e^{-\mu_+|t-\tau|}/(2\mu_+)$ for the least degree $\mu_+>\lambda$. Homogeneous coefficients at $0$ are square summable by the trace there and the integral bound. All these estimates hold also for each $\theta$ derivative. The local elliptic estimates on unit substrips with homogeneous Dirichlet or Neumann data recover all $t,\varphi$ derivatives of the remainder, including at the endpoints in $\varphi$. This proves (R3).

Set $\delta=1/16$. Apply (R3) to the exterior total with $\Delta_\perp Z=-\mathcal D Z$ successively at $1-\delta,2-\delta,3-\delta$. This gives
$$
 Z=d_2(\theta)r^2\sin(2\varphi)+O_*(r^{3-\delta}),\qquad
 g=sG(\theta)+O_*(s^{2-\delta}).
 \tag{R4}
$$
The direction into $E$ here gives $G=2(\Re d_2,\Im d_2)^t$. In particular the open-face derivative is $L^2$ and agrees with the full weak flux on the face (use the same edge cutoff or the vanishing first derivative bound). This justifies all uses of data regularity above.

### Two layers of nonintegral powers

Use $v=(v_1,v_2)^t$, $A_p=\int_\Sigma a_p\gamma v$, $W_p=\epsilon\zeta_p V_{i(p),:}^t$ and
$$
 D=G-\epsilon\sum_p\zeta_p G_{i(p)} A_p .
$$
The conormal of $v$ on $\Sigma$ near the seam is
$$
 -i\gamma v-\sum_p s^{\alpha_p} W_p+sD+O_*(s^{2-\delta}).
 \tag{R5}
$$
Here $|D-G|\le C\sqrt\Phi$ by (R1), as also for fixed numbers of $\theta$ derivatives of this difference. The transpose term in the operator contributes to $D$.

The estimate $O_*(1)$ and (R3) first give $v=O_*(r^{1-\delta})$. Put $\lambda_p=1+\alpha_p$ and
$$
 P_p=-\frac{r^{\lambda_p}\sin(\lambda_p(L-\varphi))}
                {\lambda_p\cos(\lambda_p L)},\qquad
 c_p=\frac1{\cos(\lambda_p L)}<0 .
$$
Then $P_p$ vanishes on $I$, its flat lower outer derivative is $-s^{\alpha_p}$, and its flat upper outer derivative is $c_p y^{\alpha_p}$. In fact those derivatives are $-r^{-1}\partial_\varphi$ and $+r^{-1}\partial_\varphi$ respectively. Subtract $\sum_p P_p W_p$. In the flat equation the right side is $O_*(r^{-\delta})$, and the remaining flat Neumann data are $O_*(s^{1-\delta})$, including the metric corrections. Use (R3) at $2-\delta$ to obtain
$$
 v=sB(\theta)+\sum_p P_p W_p+O_*(r^{2-\delta}).
 \tag{R6}
$$
For the next step expand the smooth coefficients of $\mathcal D$ and of the lower conormal correction. Keep their leading actions of degrees $d-1,d$ respectively on each displayed degree-$d$ term of (R6). These actions use only linear transverse Taylor coefficients times pure transverse second derivatives and constant coefficients times transverse first derivatives in the volume, and linear coefficients times transverse first derivatives on the face. Mixed transverse-edge second derivatives have coefficients zero at the edge, so cost an extra power. Include also $-i$ times each displayed trace and $sD$ in the lower data. For each degree $d=1,\lambda_p$ the correction $r^{d+1}F(\varphi,\theta)$ has zero upper value, prescribed lower $-F'(0)$ equal to the coefficient of the residual flat datum, and $F''+(d+1)^2F$ equal to the coefficient in $-\mathcal D v$. This angular ODE is uniquely solvable since $\cos((d+1)L)\ne0$. Its contribution from $D$ alone is $-sy D$, with flat upper derivative $yD$. The other contributions are smooth linear multiples of $B$ or of the respective $W_p$. After subtraction the volume and boundary errors are $O_*(r^{1-\delta})$ and $O_*(s^{2-\delta})$. Apply (R3) at $3-\delta$, noting that the old degree one has already been removed. In particular there is no resonant logarithm at any of the extracted degrees. Taking the true upper normal and including its leading metric corrections proves
$$
 \begin{split}
 b(y,\theta)&=b_0+\sum_p c_p W_p y^{\alpha_p}
           +y b_1 +\sum_p d_p W_p y^{1+\alpha_p}
           +O_*(y^{2-\delta}),\\
 b_0&=-B,\qquad b_1=D+d_0 B .
 \end{split}\tag{R7}
$$
Here $d_0,d_p$ denote smooth complex scalar multipliers from these linear operations, identical for the two components. These symbols are local to (R7). This derivation uses the actual metric and only drops terms after estimating their orders.

### Descent and the size of the signal

Use $f_T=\Im(b^t T b)$ for a real symmetric matrix $T$. The degree list for (R7) squared below $2-\delta$ is contained in
$$
 \mathcal S_0=\{0,\alpha_p,\alpha_p+\alpha_q: p\le q\}
 \quad\text{and}\quad 1+\mathcal S_0 ,
$$
where all four single exponents are included. The ten sums multiplied by $128$ are $68,69,70,72,73,76,78,79,82,88$, all distinct. At $\alpha_p+\alpha_q$ the coefficient is exactly
$$
 (2-\mathbf1_{p=q})\epsilon^2 c_p c_q\,
 \Im\big(\zeta_p\zeta_q (V T V^t)_{i(p)i(q)}\big).
 \tag{R8}
$$
Both quadratures are seen for every entry, also for equal indices by using the pair of copies of that row. Thus stationarity for $T=\mathrm{Id}$ gives $V^2=0$ and $\mathrm{tr}\,V=0$, hence $\Phi=0$. More quantitatively
$$
 \|V^2\|_2\ge\rho(V)^2\ge|\mathrm{tr}\,V|^2/4\ge\Phi^2/4,
$$
where $\rho$ is spectral radius. No conclusion about general symmetric nilpotents is needed. Even for any nonzero real positive semidefinite $T$, $f_T\equiv0$ implies $\mathrm{tr}(TK)=0$ by squaring $T^{1/2}VT^{1/2}$. In particular there exists a single velocity strictly decreasing the compression of $K$ to its positive spectral space when that space is nonempty. Otherwise the linear image of the velocities in the symmetric matrices of that space would miss the negative definite cone, so a nonzero positive semidefinite functional supported on the space would annihilate the image by finite-dimensional separation, a contradiction. This also strictly lowers the largest eigenvalue to first order when positive, by the variational characterization. Only the interpretation, the provenance of $G$ and the far-field equivalence use the incident plane. The local stationary test works for real loads satisfying the same expansion and regularity.

For uniform estimates consider any compact smooth family of the indicated geometries with the same $O,\Sigma$ and a fixed collar convention, with no limiting loss of the hypotheses. A single geometry is allowed. The estimates through (R7) are uniform, by finite charts, continuity of the mixed inverse under pullback, and the estimates just proved. The same bounds hold on families where the finitely many norms, inverse bounds and chart margins used at a given order are uniform.

For a fixed $m\ge0$, write $\mathfrak s_m$ for the supremum of $-D\Phi[h]$ over the indicated compactly supported speeds of $C^m$ norm at most one. For a selected exponent $e$ choose $\psi_e\in C_c^\infty(1,2)$ with moments $\int\psi_e(t)t^d\,dt=\mathbf1_{e=d}$ for the full finite list. Indeed the Gram matrix with a nonnegative bump weight positive on an interval is positive definite by independence of distinct exponentials after $t=\exp x$. Take a smooth real angular test $l$ from a finite list. Use velocities
$$
 h=\pm c_m r^m\psi_e(y/r)l(\theta)/J_I(y,\theta),
 \qquad dS_I=J_I\,dy\,d\theta ,
$$
where $c_m>0$ is uniformly small for the norm. The resulting maximum over signs is bounded below by
$$
 c_m r^{m+1+e}\left(\left|\int l(\theta)[y^e] f_{\mathrm{Id}}\,d\theta\right|-C r^{2-\delta-e}\right).
 \tag{R9}
$$
The Jacobian division is exact and the tests are supported a positive distance from the seam. Using (R8), $l$ of integral one, $E_0=88/128$ and $D_0=2-\delta$, one obtains for $0<\Phi\le1$
$$
 \mathfrak s_m\ge c'_m\Phi^2 r^{m+1+E_0},
 \qquad r=c'\Phi^{2/(D_0-E_0)}
 \tag{R10}
$$
with the constants chosen small. Indeed some entry has absolute value at least half the matrix operator norm, and some real or imaginary part at least $1/\sqrt2$ times its modulus. For $\Phi>1$ one can freeze the radius at $c'$ and use the same signal estimate. All constants may depend on the fixed impedance, including $\epsilon$.

If $G$ spans $\mathbb R^2$, take two real bump averages $l_1,l_2$ of unit integral on sufficiently small arcs around two independent values. The matrix with rows $\int l_a G^t$ has least singular value $\sigma>0$. For example it is enough to keep the norm of its difference from the two point matrix below half that matrix's least singular value. By (R6), $B$ tends to zero in $L^2(d\theta)$ as $\Phi$ tends to zero. Indeed on $s\in[r,2r]$, (R1) and (R6) give
$$
 \|B\|_{L^2}\le C\left(r^{-3/2}\sqrt\Phi+
                   \sqrt\Phi r^{\alpha_1}+r^{1-\delta}\right).
$$
Take $r=\Phi^{1/(5-2\delta)}$ for small $\Phi$. At order $1+\alpha_p$ the coefficient in $f_{\mathrm{Id}}$ is
$$
 2\Im\left(W_p^t(c_p b_1+d_p b_0)\right).
 \tag{R11}
$$
In either average this differs from $2c_p\Im(W_p^t G)$ averaged there by at most $C\epsilon\|V\|_2(\|B\|_{L^2}+\sqrt\Phi)$. Thus for small $\Phi$ one of these eight tests has signal at least $c\epsilon\sigma\|V\|_2$, by the two phases and the two independent rows. With $E_1=1+44/128$, (R9) now gives
$$
 \mathfrak s_m\ge c''_m\|V\|_2 r^{m+1+E_1},
 \qquad r=c''\|V\|_2^{1/(D_0-E_1)} .
 \tag{R12}
$$
One always has $\|V\|_2\ge\Phi/2$. This need not furnish a signal of order $\sqrt\Phi$.

There is a useful arbitrary-order form of these bounds. For every fixed $\eta>0$ on compact smooth families and $0<\Phi$ small,
$$
 \mathfrak s_m\ge c_{m,\eta}\Phi^{2+\eta},
 \qquad
 \mathfrak s_m\ge c^*_{m,\eta}\|V\|_2^{1+\eta}
 \quad\text{in the spanning case}.
 \tag{R13}
$$
Here are details ensuring that high orders in this assertion require no absence of logarithms. Iterate (R3) for $Z$ first. At a cutoff $N-\delta$ keep the sum of terms of degrees below it and the remainder $O_*(r^{N-\delta})$. Taylor expansion of smooth coefficients in the moved-to-right terms gives finite sums of powers times polynomials in $\log r$ through the next cutoff $N+1-\delta$ (subtract two in the equation and one at a Neumann boundary). The old remainder has precisely the required bounds at the new cutoff in these right sides, since the operators there lose at most one and zero degrees respectively. Degrees for $Z$ are integers, those for $g$ are reduced by one. For the chamber the same induction starts at (R6), with the additional degree classes $\alpha_p+\mathbb Z$, since (R5) exactly has the local trace term, fixed powers, and constant linear combinations of $g$ with its full expansion. The scalar multipliers are uniformly bounded. No products of unknown powers enter the linear equation.

To solve for a source $r^{d-2}P(\log r,\varphi)$ with corresponding conormal polynomial times $r^{d-1}$ if present, lift the latter as in (R3) and use the angular basis there. On the orthogonal complement of the possible degree $d$ eigenfunction solve downwards in polynomial order by inverting $\partial_\varphi^2+d^2$ and compensating $2d\partial_{\log r}+\partial_{\log r}^2$ at lower orders. This is the ordinary smooth two-point ODE on that complement. On the exceptional line solve the polynomial equation with operator $2d\partial_{\log r}+\partial_{\log r}^2$ by one extra degree, fixing its free constant at zero ($d>0$). Subtraction and (R3) recover the homogeneous terms and the new error. Coefficients at previous levels agree by uniqueness of finite power-log asymptotics. The same procedure gives uniform bounds at each fixed order. Thus the product has a finite power-log list below any sufficiently large integer minus $\delta$ with an $O_*$ error at that cutoff. Here the fractional parts of all exponents used are $0$, single $\alpha_p$ or their sums, so the cutoff avoids them. Use the entire list for the moments, including $t^d(\log t)^j$ down to $j=0$ for each degree. These functions are independent by the exponential polynomial identity (or successive constant-coefficient differentiation), and $\log(rt)=\log r+\log t$ kills every unwanted polynomial. The selected old coefficients carry no logarithms. Replace $D_0$ by the new cutoff in the corresponding proof of (R10) or (R12), choosing it large enough that the extra exponent is at most $\eta$. No assertion of uniformity as $\eta\downarrow0$ is made.

### Paying for actual motions

Start on a smooth wall with $\Phi_0>0$. Use a fixed tubular coordinate $X=P+n\nu(P)$ of the complete starting wall, with $P\in\bar I$ on its buried side. Fix a smooth positive $\ell(P)$ on $I$ equal to $y$ near the seam and comparable to the distance to the edge elsewhere. For some $a>0$ the normal interval $|n|<2a\ell(P)$ stays in $B\cap\{x<0\}$ and the tubular chart. Indeed at the seam the tangent into $I$ points strictly into $B$ and has strictly negative $x$ component by orthogonality and the two reflected faces (its $x$ component is $-1/\sqrt2$). Compactness suffices off the seam. Take $2a$ strictly below the infimum of the ratio of the smaller of tubular radius and distance to the complement of this open region, to $\ell$.

For $w$ smooth compactly supported in $I$ extend $w\nu$ by $Y_w=w(P)\nu(P)\beta(n/(a\ell(P)))$ with $\beta$ smooth supported in $(-1,1)$ and one at zero, and by zero beyond this tube. The maps use one reference graph, with norms on the original wall. There is a fixed $L\ge1$ with $\|Y_w\|_{W^{1,\infty}}\le L\|w\|_{C^1}$ by $|w|\le C\ell\|w\|_{C^1}$. For $L\|w\|_{C^1}<1/4$ the resulting identity plus extension is a global diffeomorphism by contraction of the inverse equation, and all the geometric checks in the setup of (R2) hold. In particular the image chamber has volume at least $(3/4)^3|Q|$. For fixed $m$ the graph-to-wall conversion of a reference increment to normal speed at $w$ is composition with the base projection times the dot product of the two normals, uniformly positive after shrinking the ball if necessary. On any smooth compact family this conversion and its inverse have bounded $C^m$ norms. Supports remain compact off the seam.

For an explicit operator budget let $N=\|a(0)^{-1}\|$ on the fixed space ($a(w)$ denotes the pulled-back operator). Choose $D_1,D_2\ge1$ bounding the first two derivatives of $a(w)$ with respect to the reference $C^1$ norm for $L\|w\|_{C^1}\le1/4$. One can take $1+L^j$ times the sum of supremum norms of the $j$-th derivatives of $\det D$ and $(\det D)D^{-1}D^{-t}$ on $\|D-\mathrm{Id}\|\le1/4$, enlarged by one. The form includes no moving face terms. Choose an open radius $R_*>0$ below $\min\{1/(4L),1/(2ND_1)\}$ and within the above chart margins. Then $\|a(w)^{-1}\|\le2N$. Twice differentiating the inverse gives a second derivative bound for $\Phi$ by
$$
 L_2=1+\sum_j\|\ell_j\|_{X^*}^2
 (2(2N)^3D_1^2+(2N)^2D_2).
$$
Let $L_1=1+\sum_j\|\ell_j\|_{X^*}^2(2N)^2D_1$. In a reference direction $h$ normalized to $\|h\|_{C^1}\le1$ with $u=-D\Phi(w)[h]>0$, the exact new value for
$$
 t=\tfrac12\min\{R_*-\|w\|_{C^1},u/L_2,\Phi(w)/(2L_1)\}
$$
lies between $\Phi(w)-L_1t>0$ and $\Phi(w)-ut+L_2t^2/2\le\Phi(w)-3ut/4$. The derivative stays negative along the segment. One may use the tests constructed above on the current chamber, transferring the speed and normalizing in the reference norm. In particular, starting at $w=0$, the updated smooth body is strictly inside the chart and still has positive error. Recompute $v,b,V$ there with precisely the same $C,g$ and use (R9) and this formula again. This proves two genuine successive descents, and by finite induction any prescribed finite number, with gain governed by the current signal and chart margin. Alternatively keep the first direction for two sufficiently short consecutive substeps inside the same derivative bound.

On a path inside a family giving uniform estimates, a bound by a slope $c\Phi^p$ would give a length allowance $\int_{\Phi/2}^\Phi x^{-p}\,dx/c$ for that level if one maintains that slope. With only $\|V\|_2\ge\Phi/2$, neither exponent in (R13) gives a summable sequence of such allowances. This says nothing about a lower bound on the necessary cost. In particular these step rules alone do not prove passage to every level, retention of a uniform chart or convergence to an admissible zero.


# A fixed level, arbitrarily many paid halvings and a sharp motion scale

## DT1. Physical assertion

We give the argument for either of the following sequences of **finite** anchors. A symbol used below refers to the selected sequence.

* The fixed log-free envelope with the internal reservoir, full isolated doublet and housing obstruction of Z. The envelope is the **same** for all the trajectories here, and it admits no exact matching completion by the housing test.
* The all-jet, analytic open arm and full pressure approximation of U. The envelopes can vary between trajectories. The chamber and the physical experiment at the resonant anchor are the ones in U. This version permits the additional selections in UC and BF when invoked.

At the anchor write $a=\alpha_j\downarrow0$ and $E_1,E_2$ for the real Dirichlet basis before the amplification by $1/a$ (we suppress $j$). Its mass Gram converges to identity. Put $N_k=a^{-1}\partial_\nu E_k$ on the entire exposed face and
$$
      d_j=\bigg(\sum_{k=1}^2\|N_k-g_k\|_2^2\bigg)^{1/2}\to0 .
$$
The two bases and the parameters in the two constructions are not to be identified. Use the impedance of the question with its four powers, keeping a single small positive $\epsilon$ and fixed collar cutoff throughout, or any bounded symmetric impedance prescription with uniform bounds and strictly positive uniform imaginary coercivity, **fixed for each whole trajectory**. These trajectories only move the buried arm. Write
$$
      X_1=\Phi,\qquad X_2=\|U_A|_\Sigma\|_2^2,\qquad
      X_3=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$

There is a fixed $\Phi_*>0$. For every prescribed finite number $n$ and all sufficiently late anchors there is a finite legal starting material at $\Phi=\Phi_*$ and a smooth path of actual materials with **strict decrease of all three $X_l$**, reaching successively
$$
                   \Phi=2^{-k}\Phi_*,\qquad k=1,\ldots,n .
                                                               \tag{DT.1}
$$
Only three fixed, real, smooth reservoir controls in a common safe patch are needed. The starting member and all the levels are on one path for the same actual exterior, unit plane and full Robin prescription. In the symmetric construction take the corresponding symmetric controls. At every point of this descending segment
$$
  X_2\asymp X_3\asymp\Phi,\qquad
   -\dot\Phi\ \ge\ c_m a^{-2}\sqrt\Phi\,
                 \|\dot I\|_{C^m}                              \tag{DT.2}
$$
for every fixed $m$ in the common chart, with constants independent of $j,k$. The movement in level $k$ costs at most $C_m a^2\sqrt{2^{1-k}\Phi_*}$, and the entire length at most $C'_m a^2$. The order of this cost for the first halving, and in fact for each attained halving in the Lipschitz metric, is sharp even among arbitrary bi-Lipschitz room changes fixing the exposed face pointwise: each such change from the corresponding level start to at most half its loss must have
$$
        \|T-\mathrm{Id}\|_{W^{1,\infty}}\ \ge\ c a^2\sqrt{\Phi_{\rm start}} .
                                                               \tag{DT.3}
$$
The graph motion and the inverse and forward maps on the closures can be taken within a uniform multiple of the stated upper costs of identity in Lipschitz norm (the last assertion is about these constructed paths).

More precisely the path from $\Phi_*$ reaches all dyadic levels down to a constant times $d_j^2$. In the full three-dimensional scaled parameter ball below each of the three squared losses is uniformly strictly convex, with a unique local minimum in the ball at parameter distance $O(d_j)$ from the anchor. Their minimizers need not coincide. Thus the three-parameter mechanism cannot simply be iterated towards a zero if its minimum is positive. We give no global existence inference from (DT.2). The quantifier in (DT.1) is arbitrary finite $n$ **before** the choice of a sufficiently late anchor.

## DT2. Uniform control at the exact spectral anchor

Use the physical Helmholtz equation as well as the auxiliary Robin problem. In both cases the field restricted to the room obeys, for $t$ its trace on the exposed face,
$$
            \partial_\nu u=G+Lt .
$$
For the two auxiliary solutions use $G=g_k$, $L=-C$. For the true total use $G=q$ and $L$ the actual outgoing exterior Dirichlet-to-normal map in the same direction, with zero extension of $t$ on the opposite face, restricted back to $\Sigma$. This identity follows by subtraction of $Z$ and the converse by transmission uniqueness, since the trace is continuous with zero opposite-arm data. The field outside the envelope is the sum of $Z$ and the corresponding outgoing correction. For its reflection the complete far field is reflected on the sphere, since $p=e^{iz}$.

The following are the precise inputs to the proof. In either construction the rooms lie inside a fixed or smoothly identified bounded Lipschitz housing, with the buried part available for zero extension into that housing. They have the common exposed collar up to the seam in quadrant coordinates. Smooth face charts and ambient corner identifications converge. The limiting layer $S$ has no Dirichlet eigenvalue one and the separated internal reservoir $\Omega$ has exactly its two-dimensional eigenspace at one. The support and compact interior convergence are those of Z5 or U10, and $E_k$ converge after zero extension to a mass-orthonormal basis there. In particular the energy norms are bounded. The three reserved buried controls are supported in fixed open neighborhoods on the smooth reservoir wall away from the passages. Their symmetric energy-minus-mass splitting derivative in the $E$ basis has a uniformly bounded inverse. Indeed the forms can be differentiated on the fixed supported charts and their integrals converge by the strong frame convergence; the limiting differential is the one selected on the interior reservoir. No other eigenspaces are omitted.

Use $X=\{u\in H^1(Q):u|_I=0\}$. The trace in $H^{1/2}$ with zero extension onto the other exterior face is uniformly bounded by the energy norm, by the fixed collar and the quadrant trace argument. The traces are compact into $L^2$ in the face identifications. We have
$$
 \Re\langle t,Lt\rangle\le C\|t\|_2^2,\qquad
 \Im\langle t,Lt\rangle=
 \begin{cases}
        -\langle t,Ht\rangle &\text{(Robin)},\\
        \|\mathcal F\tilde t\|_2^2/(16\pi^2)&\text{(physical)} .
 \end{cases}                                                    \tag{DT.4}
$$
The pairing conjugates the first argument, $\tilde t$ denotes zero extension and $\mathcal F$ the outgoing boundary-data to far-field operator on the exterior. These are the exterior pairing estimates in Z6 or U11. The exterior form and far-field maps are uniformly bounded and converge on the identified energy trace spaces by the truncated inverse on the fixed or converging exterior. In particular weak trace convergence suffices for weak convergence of the corresponding far fields.

Let $X_0$ be the $L^2$ orthogonal complement in $X$ of $\operatorname{span}\{E_1,E_2\}$. Decompose
$$
                    u=z+a^{-1}\sum_k c_k E_k,\qquad z\in X_0 .
$$
Use the same scaling on test vectors $(w,b)$, with $b\in\mathbb C^2$. The exact pulled weak form at the anchor, linear in the solution and conjugate-linear in the test, is
$$
 \begin{split}
 \mathcal A_0[(z,c);(w,b)]={}&
    B(z,w)-\langle\gamma w,L\gamma z\rangle
       +\langle\gamma w,Nc\rangle +\langle Nb,\gamma z\rangle,\\
 \ell[(w,b)]={}&\langle\gamma w,G\rangle,\\
 B(z,w)={}&\int_Q(\nabla z\cdot\nabla\bar w-z\bar w),\qquad
                 Nc=\sum_k c_k N_k .
 \end{split}                                                    \tag{DT.5}
$$
Both signs of the mixed terms follow from Green's formula with the same normal. No orthogonality of $\gamma z$ is imposed before solving. The equation in $b$ at the anchor imposes precisely $N^*\gamma z=0$.

We claim that $\mathcal A_0$ and its inverse have bounded norms on $X_0\oplus\mathbb C^2$ and the corresponding anti-dual with **uniform** constants. Boundedness follows from the displayed expression. Invertibility member by member also follows directly by undoing the scaling: (DT.4), the compactness of the individual $L^2$ trace and bulk embeddings, and a coercive shift including these two terms give Fredholm index zero. In the homogeneous case the imaginary part and either coercivity or the exterior flux and Rellich give zero trace. The remaining homogeneous equation gives zero derivative too on an open patch and hence zero solution.

To prove uniformity suppose normalized $(z,c)$ of product norm one have residuals tending to zero in the anti-dual. The imaginary part of testing with themselves gives $t=\gamma z\to0$ in $L^2$ for the Robin case. In the physical case pass to the weak limit on the identified exterior trace space, also strong in $L^2$. By (DT.4) its outgoing far field vanishes, so the trace is zero by Rellich and exterior uniqueness. In either case extend $z$ by zero into the housing. Extract a weak energy and strong mass limit. This limit has zero trace on the housing and is supported on the two closed, separated limiting pieces by the support convergence, so it belongs to $H^1_0(S\cup\Omega)$. In particular any bounded-energy mass in the disappearing passages vanishes, by volume convergence and the strong mass compactness on the housing. To see the limiting interior equation, take any smooth compact test $\varphi$ in either piece, available unchanged in the rooms eventually. Write it as $w+\sum \beta_k E_k$, with the coefficients from mass projection. Then $w$ and $b=a\beta$ stay bounded in the indicated norms. The full test in (DT.5) has zero trace and its bulk pairing with the resonant part vanishes, so $B(z,\varphi)\to0$. Thus the limit solves Helmholtz in both pieces, and vanishes by the complete spectra and orthogonality to the limiting doublet. Test (DT.5) with $(z,c)$ again. The real part bound in (DT.4), vanishing mass and $L^2$ trace, and bounded $N,c$ give $z\to0$ in energy. Finally take lifts of two smooth compactly supported patch tests giving invertible pairings with the limiting true pressure vector, as supplied by real independence on an open patch. They have bounded energy. Use the same decomposition into $(w,b)$; their projected parts have zero trace so the $Nc$ term uses the actual lifted tests. The other terms tend to zero, implying $c\to0$. This contradiction proves uniformity.

At the anchor choose $c^0=(1,0),(0,1)$ for the respective Robin inputs and $c^0=(1,i)$ for the true physical input. Substitution of $(0,c^0)$ into (DT.5) has residual norm at most $C d_j$. Thus for these three problems
$$
                \|z(0)\|_{H^1}+|c(0)-c^0|\le C d_j.             \tag{DT.6}
$$
This argument does not assume a bound on the unscaled inverse of the complete chamber.

## DT3. Actual graph coordinates at the resonant scale

Identify $\mathbb R^3$ with the space of real symmetric two-by-two matrices, with the Frobenius norm denoted by $|P|$. Use a linear combination of the three smooth reservoir speeds with bounded coefficients linear in $P$, chosen so the first variation of $B$ on the two real vectors $E_k$ is exactly $P$. Work in normal graph charts at the anchor and extend into the ambient space on the reserved supports. The speeds and all fixed-order derivatives of these extensions are bounded by $C_m|P|$, uniformly in $j$, since the nearby wall patches there have smooth convergence and remain separate from all other geometry. Make the displacement **$a^2$ times** this combination. For $|P|\le r_0$ this is an ambient diffeomorphism with displacement small in every fixed norm, identity on the exterior and near the rim. The reflected change on the other body is made simultaneously. The supports are away from other faces and the plane, so the outer envelope and its connected exterior are unchanged. The geometry stays legal by the ambient extension and the one-room description. The straight lines in $P$ are actual graph paths, including their entire intermediate points.

Pull back the solution and test to the **unchanged** decomposition in (DT.5). The load and boundary form do not move. In the bulk the pulled terms have the Jacobian and metric coefficients of these ambient maps. These coefficients have a convergent power series in $a^2 P$ for parameters in a fixed neighborhood, bounded with all derivatives there. In particular for the scaled weak form,
$$
 \mathcal A_P-\mathcal A_0=
 \begin{pmatrix}
  O(a^2|P|)& O(a|P|)\\
  O(a|P|)& P+O(a^2|P|^2)
 \end{pmatrix}.                                                \tag{DT.7}
$$
The lower right entry means the pairing $b^* P c$ plus the indicated error. The estimates are operator norm bounds. For example in this block the leading term is $a^{-2}a^2$ times the first variation, and the remaining terms are bounded by $C a^{-2}(a^2|P|)^2$. The mixed blocks each carry just one factor $a^{-1}$. Differentiation of these estimates through any fixed order holds by the same coefficient series (a power $|P|^k$ loses at most one degree per derivative until degree zero). This is a calculation at the original spectral basis, with no assumption of continued resonance for $P\ne0$.

By DT2 and Neumann inversion choose $r_0$ fixed sufficiently small. The solutions $(z(P),c(P))$ and their first three derivatives are uniformly bounded there, and obey Taylor estimates with uniform second and third remainder constants. The fixed physical trace is that of $z(P)$ because our pullback is the identity on the test face. In particular the *actual* far-field difference is the bounded real-linear image
$$
                   (1-\mathcal M)\mathcal F\,\widetilde{\gamma z(P)}
$$
for the physical load, with $\mathcal M f(\omega)=f(M\omega)$ and the exterior total $Z$ cancelling by its symmetry. All fields are therefore recomputed at each $P$; only the coordinate system for expressing them has been fixed.

## DT4. Nonvanishing in every direction of the real matrix

Differentiate at $P=0$ in a direction $D$ of unit Frobenius norm. The finite-dimensional row of (DT.5) and (DT.7) yields
$$
         N^*\gamma z'[D]=-D c^0+O(a+d_j).                        \tag{DT.8}
$$
For the first observable use the pair $Y_1(P)$ of traces of the two auxiliary solutions multiplied componentwise by $H^{1/2}$ (positive square root on the face). Then $X_1=\|Y_1\|^2$ by the exact energy law. For $Y_2$ use the physical trace, for $Y_3$ the true far-field difference. They have norms $O(d_j)$ at zero and uniformly bounded derivatives through order three. Moreover
$$
             \|Y_l'(0)[D]\|\ge c>0\qquad(l=1,2,3).                \tag{DT.9}
$$
Indeed for the two Robin columns (DT.8) tests the full real matrix, and the finite test maps and $H^{-1/2}$ (inverse square root) are uniformly bounded. For the physical load, $|D(1,i)^{\mathsf T}|=|D|$ precisely because $D$ is real. This proves the first two bounds.

For the third suppose a subsequence of unit directions makes the far-field derivative tend to zero. The derivative traces, extended by zero, have uniformly bounded $H^{1/2}$ norms, so have weak limits in that space in the face identifications and strong $L^2$ limits. The limiting outgoing field with the limiting trace has zero **antisymmetric** far field. By Rellich and continuation in the limiting connected symmetric exterior it equals its reflection there. Its trace is zero on the opposite open arm, hence is zero everywhere. This contradicts (DT.8) by the bounded $L^2$ norms of the scaled conormals. This proof gets the estimate only on the indicated finite set of parameter directions and uses no lower bound for the general far-field operator.

Since
$$
 D^2 X_l(P)[D,D]=
       2\|Y_l'(P)[D]\|^2+2\Re\langle Y_l(P),Y_l''(P)[D,D]\rangle ,
$$
by shrinking $r_0$ and taking $j$ large, (DT.9) gives uniform lower and upper bounds by fixed positive multiples of $|D|^2$. The gradients at zero are $O(d_j)$. On the closed ball the minimum therefore lies in the interior, is unique, and the strong monotonicity of the gradient puts it within $C d_j$ of zero. This proves the joint strict-convexity assertions separately for each loss. The variables here are the three actual controls only.

## DT5. Levels, cost and sharpness

Fix a unit $D$, for instance $\mathrm{Id}/\sqrt2$. Along $P=sD$, for $C_0 d_j\le s\le r_0$ and $C_0$ large, we have
$$
           c s\le dX_l/ds\le C s,\qquad
           c s^2\le X_l\le C s^2                               \tag{DT.10}
$$
by integrating the Hessian bounds starting at zero, using $X_l(0)=O(d_j^2)$ and the initial gradient bound. Choose $\Phi_*$ fixed below the uniform lower bound at $r_0$ and above zero. When $j$ is large the intermediate value theorem gives a unique start on this interval. Take $s$ decreasing to $C_0d_j$. Every level between a fixed multiple of $d_j^2$ and $\Phi_*$ is reached continuously. The motion has $C^m$ speed bounded by $C_m a^2$ per unit $s$ in the same reservoir graph coordinates, including in a fixed smooth ambient extension. This proves (DT.1)–(DT.2) and the length bounds. The straight motions remain in a uniform graph radius on their supports. On a dyadic interval the bounds of (DT.10) show explicitly that the slope estimate has the size required in (9) with $m_{k,r}\ge c_r a^{-2}\sqrt{2^{-k}\Phi_*}$ at its lower end. The corresponding finite sum is bounded by $C_r a^2$ independently of the number of retained levels.

For (DT.3) compose a Lipschitz change of size $\epsilon$ from a reached level start with the corresponding graph map from the anchor. For $\epsilon<1/4$ the additional change of the bulk coefficients in the anchor coordinates is at most $C\epsilon$ almost everywhere, by the chain rule and uniform Jacobian bounds. The boundary pairing and load are unchanged because the change fixes $\Sigma$ pointwise. Thus all additional blocks together have norm at most $C\epsilon/a^2$ on the scaled space. This estimate uses only the bounded norms of the original frame and the ambient extension, with no requirement that the additional change respect the supports of the controls. For $\epsilon\le c_0 a^2$ with small fixed $c_0$, the uniform inverse persists and the change of $Y_1$ has norm at most $C\epsilon/a^2$. A halving requires a change at least $(1-1/\sqrt2)\sqrt{\Phi_{\rm start}}$ by the reverse triangle inequality. For larger $\epsilon$ the claimed lower bound is automatic after decreasing the constant. This proves the sharpness assertion.

The construction therefore allows actual speed and actual error estimates at arbitrarily many successive levels at extremely low cost in one chart. It does not provide a single anchor reaching infinitely many levels. In the fixed-envelope sequence, at the interior minimum for $X_1$ in these parameters the physical error remains positive by housing, so the four-power theorem still gives an **additional** compactly supported buried direction with strict descent for its prescribed impedance. That additional direction is outside the three-parameter tangent space. Neither the strict convexity in the selected chart nor the slope estimate on this interval pays for its repetition below the remaining error.


## DT6. Interpretation and proof concerning the minima

All path estimates and the positive minima statements above hold for the four-power impedance in the specified geometry. Whether its three minimizers coincide is not used. The phrase "need not coincide" concerns **existence** of choices in the larger allowed class of fixed impedances. Here is that additional proof, using the obstruction for the relevant family.

Start with the four-power impedance and a sufficiently late fixed anchor. Let $P_2$ denote the minimizer of $X_2$. Its computation does not involve any impedance. At $P_2$ the full loss for the Robin experiment is positive by the housing exclusion in Z (or by BF on the indicated controlled U members). In the notation $V_{ij}=\int g_i\gamma v^{(j)}$ for the two actual Robin inputs, this implies $V\ne0$. It is complex symmetric by bilinear testing in the two solutions and transpose symmetry of $C$. For $D=\mathrm{Id}$ the non-normalized identity direction, put $A=\partial_D V$ at $P_2$. By (DT.8), replacing the tests $N_k$ by $g_k$ at cost $O(d_j)$, and DT3's derivative bounds between zero and $P_2$, we have
$$
                       A=-\mathrm{Id}+O(a+d_j).
$$
Indeed $|P_2|=O(d_j)$ by DT4. Hence $AV+VA\ne0$, as the error from $-2V$ in operator norm is at most $2\|A+\mathrm{Id}\|\|V\|$. Choose a real unit vector $x$ with $x^t(AV+VA)x\ne0$ by complex symmetry and polarization.

Consider the analytic comparison of fixed prescriptions $C_\epsilon=C+\epsilon\zeta(h\otimes h)$, $h=\sum x_i g_i$, with $\zeta=1$ or $i$ and small real $\epsilon$. This notation is local to DT6 and does not alter the four-power coefficient. The real and imaginary parts are symmetric with uniform operator bounds, and imaginary coercivity persists for small parameters by the uniform data bounds. The variation at zero is $\partial_\epsilon V=-\zeta Vx x^t V$ by differentiating the weak equation, or directly by expressing the new load as the old one plus a scalar times $h$. The actual inverse is smooth in the matrix controls and this parameter, so
$$
        \partial_\epsilon\partial_D\Phi=\Im\big(\zeta x^t(AV+VA)x\big)
$$
at zero and $P_2$. One of the two choices gives a nonzero number. Thus one can choose the fixed impedance arbitrarily close to the original one with $\partial_D\Phi(P_2)\ne0$. Its minimum differs from the physical trace minimum. The uniform estimates persist with a common possibly smaller ball and large-index threshold, since in DT2–DT5 bounds for this prescription use only the common operator and coercivity bounds. The prescription is chosen **before** the starting body and remains unchanged on its whole path. This proof uses no decrease caused by changing an impedance along the path.


Use AGENTS.md to verify the above proof for the statement.