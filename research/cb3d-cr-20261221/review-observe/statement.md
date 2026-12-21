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

Also prove the following simultaneous extension on the same sequence, including the entire port and exterior construction above. In F1 and F2 use the geometry of YP1, with intersection material called D there instead of $\mathcal D$ and $\nu=2/3$ denoting an indicial exponent. All observation lists refer to the single original unit incident plane.
# Exact cancellation of increasing finite lists of true reentrant coefficients on the resonant port sequence

This proof extends the one-room physical port construction using its parameter-uniform weighted approximation Z7. The same fixed envelope can retain the housing obstruction to every matching completion. Nevertheless on the very same finite geometries realizing both small losses and the exact Dirichlet doublet one can restore arbitrarily many exact complex edge conditions for the actual field of the intersection material. The proof includes the large resonant components hidden in the changing rooms.

## YP1. Claim and port input

Use \(k=1\), \(M(x,y,z)=(-x,y,z)\), \(p=e^{iz}\) and the one-room setting with the fixed envelope \(O\), common exterior \(E\), exposed face \(\Sigma\), seam \(\Gamma\), fixed layer at the closed face and actual load \(g=g_1+i g_2=\partial_\nu Z\) of the port theorem. Here \(\nu\) points from the room \(Q\) into \(E\). Write \(\mathcal D=A\cap MA\) for the intersection material, independently of the symbol for the housing in the port theorem. Its exterior is connected, with
\[
 G_{\mathcal D}=G_A\cup G_{MA}
           =E\cup Q\cup MQ\cup\Sigma\cup M\Sigma .
\]
Its boundary consists of \(I,MI\) and the seam, with exterior angle \(3\pi/2\). This follows from the partition and transverse crossing, which gives precisely one quadrant of intersection. Let \(Y\) be the actual Dirichlet total of \(\mathcal D\), an auxiliary Lipschitz obstacle. The physical materials remain \(A,MA\).

Use transverse signed-distance coordinates to the two true smooth walls as in F1, with radius \(r\), exterior angle \(0<\varphi<3\pi/2\) and seam arclength \(\theta\). These coordinates remain fixed on a common tube by the collar condition. The two test faces are at \(\pi/2,\pi\). Put \(\mu=2/3,\ t=-\log r\). For any smooth complex seam test \(\psi\) use the first projected coefficient of F1–F2,
\[
       \int_\Gamma Y(t,\varphi,\theta)\psi(\theta)\,d\theta
            = a_\psi(Y)e^{-\mu t}\sin(\mu\varphi)
                          +e^{-\gamma t}R(t,\varphi),\quad
        \mu<\gamma<1,\quad R\in H^1((T,\infty)\times(0,3\pi/2)).
\]
At genuine matching the physical fields agree on \(E\) and glue on the indicated union to \(Y\), by the outgoing Dirichlet uniqueness theorem. Then \(Y=O(r)\) by smoothness of the physical fields up to their own walls and the zero seam values. Thus all these coefficients would vanish.

**Additional assertion.** Given any countable list of smooth complex seam tests \(\psi_1,\psi_2,\ldots\), the simultaneous port sequence can be chosen to have
\[
                         a_{\psi_l}(Y_j)=0\qquad(1\le l\le j)            \tag{YP1}
\]
on the \(j\)-th member, for both real quadratures of each condition. In addition \(a_\psi(Y_j)\to0\) for **every** fixed smooth test \(\psi\), whether listed or not. The chosen conditions may exhaust the trigonometric system. They are attained in increasing finite lists across distinct physical geometries.

The needed port input is as follows. The exact full Dirichlet doublet of \(Q\) at one stays separated from the rest of the spectrum by a fixed positive gap. With its real orthonormal basis \(e_i\) and a small scale \(\alpha_*>0\), put
\[
       p_i=\alpha_*^{-1}\partial_\nu e_i|_\Sigma,\qquad
       X=L^2(\Sigma,\omega\,dS;\mathbb C),\quad
       \omega=r^{-\sigma}\text{ near the seam},\quad 1/3<\sigma<1/2 ,
\]
using a weight bounded above and below by positive constants elsewhere. Z7 gives uniform approximation in \(X\) by \(p_1+i p_2\) of any prescribed finite real-affine family \(g-\sum_l c_l f_l\) on a closed complex parameter ball, where \(f_l\) are smooth and compactly supported in the open face. We use this for arbitrary absolute tolerances with continuously parameterized rooms and frames, retaining the same collar, topology, gap and degeneration choices as in the port theorem. All the choices may depend on the ball, list and tolerance. The pressure \(g\) belongs to \(X\) by the right-angle \(H^2\) estimate, gradient trace in \(H^{1/2}\) on each smooth face, embedding into \(L^4\) there and \(\sigma<1/2\).

All the uniform estimates below use only the fixed collar, exterior, gap and the bound \(\|g-p_1-i p_2\|_X\) below a fixed sufficiently small threshold. They need no uniform inverse on the changing intersection exteriors.

# Finite complex observations of the actual far-field difference can vanish on the same port sequence

This author proof extends YP1–YP7 in the port coefficient calculation. It uses the finite-parameter weighted port construction Z7 and the actual room limit \(S\cup\Omega\) of Z1–Z6. It imposes finite observations on the **true physical pair**, simultaneously with the exact reentrant conditions and the exact room doublet. The envelope still has a strict obstruction to every matching completion.

## FO1. Assertion

In addition to the countable list of seam tests in YP1, specify

* any countable list of complex distributions \(\ell_j\) on the observation sphere \(S^2\),
* any countable list of smooth complex functions \(b_j\) compactly supported in the open test face \(\Sigma\).

Write \(\chi_j=U_{A_j}|_\Sigma\) and \(\Delta F_j=F_{A_j}-F_{MA_j}\) in the FF4 convention. The port sequence of YP1 can be chosen with
\[
            \ell_l(\Delta F_j)=0,\qquad
            \int_\Sigma b_l\chi_j\,dS=0
                          \qquad(1\le l\le j).                         \tag{FO1}
\]
For example the first list may prescribe values and all finite jets in a running sequence of observation charts, or arbitrary angular moments. The equalities are complex, with no free incident amplitudes. Each finite member still has \(\Delta F_j\not\equiv0\). The exact conditions increase along distinct finite geometries.

Fix a finite stage and reduce the two lists by complex-linear dependence, restricting the first list to odd functions under \(M\) on the observation sphere. Equivalently replace every \(\ell\) by the odd distribution \(\ell^-(h)=\ell((h-h\circ M)/2)\), deleting dependencies among these. This does not change the constraints since the true difference is odd. Denote by \(q\) the total number of remaining observations of these two kinds.

