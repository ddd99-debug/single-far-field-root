In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Use $\Phi=-\Im\operatorname{tr} V$. Prove LA1–LA5 including the simultaneous construction under the substitutions in LA5 and the actual inputs used in O, N, G and Z. In the reproduced port argument the old choice of a log-free envelope and the appeal to the old symmetric housing exclusion in the opening paragraph are superseded here by O9 and LA5. This theorem does not require that old choice, or the extra uniform variant Z7.
# Local field cost of the first true exterior logarithm

## LA1. The estimate

Keep the single right-angle circular room and the coefficient-one wave of Theorem E. Assume that the first nonzero logarithmic obstruction of the actual exterior occurs at an order $m=2\bmod4$ in (E5). Set $\ell=2m+1$. Only a small fixed neighborhood $V$ of **one** edge point where $T_m\ne0$ needs to be controlled. In it fix the physical wall, the crossing and the incident-side geometry. Allow arbitrary smooth legal buried completions elsewhere, keeping the same envelope. No a priori bound on a global inverse, on the geometry outside $V$, on the multiplicities, on the volume of the room, or on its eigenvalue gaps is required. Use any of the following triples $(e,L,w)$ with $L=2+\|w\|_{L^2(V\cap Q)}$.

* For the actual impedance problems take $w=v_1+i v_2$ and $e=\sqrt\Phi$. Bound $\|C\|$ above and $H$ below by a fixed positive multiple of identity.
* For **any** complex Dirichlet mode $w$ at one (allow zero), take $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$. In particular this applies to the optimal pressure approximation in the full eigenspace, with the usual norm-equivalence factors when a fixed positive invertible metric is used.
* For the actual physical total take $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$.

If the common fixed wall patch through the edge is real analytic, then
$$
             e\ \ge\ c(1+\log L)^{-\ell}.                         \tag{LA1}
$$
If it is $C^\infty$, for every $\gamma>0$ one has
$$
             e\ \ge\ c_\gamma L^{-\gamma}.                        \tag{LA2}
$$
The constants are strictly positive. In particular the tenth-order obstruction forces $L\ge\exp(c' e^{-1/21})$ for sufficiently small errors on an analytic patch. The result concerns local mass at the obstruction itself. Divergence of a single unobserved component in a remote resonator would not by itself pay this cost.



Every legal smooth one-room completion of this envelope has different complex far fields for the two materials. There is no restriction on the genus of a proposed replacement, nor a reflection requirement on it beyond the given mirror relation.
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


This gives one fixed exterior and a sequence of genuine legal finite completions for which **all three errors in LA1 tend to zero together** (take the optimal Dirichlet fit, or the explicit scaled pair of modes). The full isolated second and third levels remain exactly one, with common adjacent gaps. The pressures of the exterior are fixed. The three local field norms on **each** fixed neighborhood of a point with $T_{10}\ne0$ must obey their individual exponential lower bounds along this sequence. These may be paid by resonant amplification, without bound on the input-to-interior operator in the changing room. In particular (LA1) gives a logarithmic restriction on the port sizes:
$$
 \left\|q-\alpha_j^{-1}
       (\partial_\nu e_{1,j}+i\partial_\nu e_{2,j})\right\|_2
                  \ \ge\ c(1+|\log\alpha_j|)^{-21}
$$
for all late indices, by the global orthonormality of the two modes. No rate of the reverse inequality is assumed.
