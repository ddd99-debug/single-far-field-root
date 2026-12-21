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
