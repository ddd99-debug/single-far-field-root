# Screening the true data while retaining both full normal traces

Use the following fixed one-room mirror geometry in three dimensions. A material is a nonempty bounded path-connected open set with compact connected embedded one-sided $C^\infty$ boundary and connected own exterior. Let $A$ be such a material, $B=MA$, $M(x,y,z)=(-x,y,z)$. Assume the envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$. Assume $G_A=\mathbb R^3\setminus\bar A$ consists of $E$, one connected room $Q=B\setminus\bar A$ in $x<0$ and the open interface $\Sigma$ between them. The two open faces of $Q$ are $\Sigma$ and $I=\partial A\cap B$. They are smooth up to a common smooth transverse closed seam $\Gamma$ of angle $\pi/2$. The walls of $A$ and $O$ consist of $I,M\Sigma,\Gamma$ and $\Sigma,M\Sigma,\Gamma$, respectively. Thus the only common fluid is $E$. Assume $\bar Q$ meets $x=0$ only on $\Gamma$. All references to a normal on $\Sigma$ use the one from $Q$ to $E$.

Use wave number one and only $p=e^{iz}$ with coefficient one, zero Dirichlet boundary values and the Sommerfeld condition for the scattered field. Write $U_A,Z$ for the actual total fields of $A,O$, and $F_D$ for the scattered coefficient of $e^{ir}/(4\pi r)$ at infinity. Put $q=\partial_\nu Z$ on $\Sigma$, $g_1=\Re q$, $g_2=\Im q$. For a fixed bounded $C=R+iH$ on $L^2(\Sigma)$ with $R,H$ complexifications of real symmetric operators, $H\ge c\,\mathrm{Id}>0$, solve the two auxiliary Helmholtz problems in $Q$ with zero on $I$ and $\partial_\nu v_j+C t_j=g_j$, $t_j=v_j|_\Sigma$. Put $V_{ij}=\int_\Sigma g_i t_j$, $\Phi=-\Im\operatorname{tr}V$.

Assume $1$ is an isolated double Dirichlet eigenvalue of the room, with no further modes at one. Use any real orthonormal basis $e_1,e_2$ at one, $n_j=\partial_\nu e_j|_\Sigma$, $N=\mathrm{span}_{\mathbb R}(n_1,n_2)$. For a continuous strictly positive weight $a$ on $\bar\Sigma$, let $\Pi^a$ be projection onto $N$ for the scalar product with area weight $a$, also acting by complexification. Put
$$
           d_j=g_j-\Pi^a g_j,\qquad d=d_1+i d_2 .
$$
Suppose $d\ne0$. This is precisely that the original pair does not match in this geometry.

There are legal pairs $A_h,B_h=MA_h$ for $h\downarrow0$, with the **same** envelope, the same genus as the respective original walls and no change of either wall in some neighborhood of the seam for each $h$. The following statements hold with $\sigma=\sqrt h$.

1. The materials converge in symmetric-difference volume to $A,B$ and their surface areas converge to the respective original areas. In particular $|A_h\triangle B_h|\to2|Q|>0$. Each fixed-index chamber Dirichlet eigenvalue converges, the entire doublet is exactly at one and is uniformly isolated, and bases may be chosen with
$$
                 n_{j,h}\longrightarrow n_j\quad\text{in }L^2(\Sigma).
                                                                    \tag{N1}
$$
In particular a nonsingular pressure projection matrix $(\int_\Sigma g_i n_j)$ stays uniformly nonsingular.
2. For the same fixed impedance and the **physical** solutions one has
$$
 \sigma^{-1} t_{j,h}\to a d_j,\qquad
 \sigma^{-1} U_{A_h}|_\Sigma\to a d
                      \quad\text{strongly in }L^2(\Sigma).          \tag{N2}
$$
Consequently
$$
 \begin{split}
 \sigma^{-2}\Phi_h&\to\sum_j \langle a d_j,H(a d_j)\rangle>0,\\
 \sigma^{-1} V_{ij,h}&\to\int_\Sigma a d_i d_j,\qquad
 \sigma^{-1}(F_{A_h}-F_{B_h})
      \to(\mathrm{Id}-M^*)\mathcal F_E(a d)\ne0\quad\text{uniformly}.
 \end{split}                                                       \tag{N3}
$$
Here $\mathcal F_E(f)$ is the far field of the outgoing solution on $E$ with boundary data $f$ on $\Sigma$ and zero on $M\Sigma$, extended by continuity in $L^2$. The involution on observation directions acts by composition. The Hermitian pairing is conjugate-linear in its first entry.
3. In particular this gives actual strictly decreasing dyadic subsequences, with $\|V_h\|\asymp\sqrt{\Phi_h}$, full pressure traces retaining their original positive distance from exact matching and no legitimate smooth limiting path from this construction. The physical far fields are strictly different for every sufficiently small member. The limiting pair in volume is the original nonmatching pair. No uniform wall regularity is asserted.
