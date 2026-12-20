Work in three dimensions at wavenumber one with $e=e_z$, $M(x,y,z)=(-x,y,z)$ and $J(x,y,z)=(x,-y,z)$. Use the entire incident field
$$
   \mathcal H\mu(X)=\int_{S^2}e^{i\omega\cdot X}\,d\mu(\omega)
$$
of a finite complex angular measure, area measure $d\omega$ for densities, zero Dirichlet trace on the complete physical wall, and the outgoing scattered field with asymptotic $e^{i|X|}F(\widehat X)/(4\pi|X|)+O(|X|^{-2})$. The original pure datum is $\delta_e$, giving exactly $e^{iz}$. Write $\Pi_L$ for all spherical polynomial moments through degree $L$ of the **incident measure**, at the fixed global origin.

**Theorem.** There is a fixed bounded housing in which, for each $0<\eta<1$ and integer $L\ge1$, one can choose a **single** pair $A,B=MA$ and a measure $\alpha$ with all the properties below.

1. The materials are distinct nonempty bounded path-connected open sets, $JA=A$, each with a connected compact embedded one-sided $C^\infty$ wall of spherical topology and connected own exterior $G_D=\mathbb R^3\setminus\overline D$. There is no open rotational patch on either wall. The common fluid consists of the unbounded component $E$ and one bounded component $H$. The overlap of the materials is a solid ring. The two wall crossings in the mirror are concentric circles $C_i,C_o$ of radii $R_i<R_o$, the outer exposed in $E$. At **both** crossings the infinite jets of the two walls are those of
$$
                 x=\pm (r^2-R^2)/(2R),\qquad R=R_i,R_o,            \tag{1}
$$
with $r$ measured in the mirror plane from a fixed translated center. The radii stay in fixed compact subintervals of $(0,\infty)$ with $R_o-R_i$ bounded below by a fixed positive number. Also $|A\triangle B|, |H|$ and the area of the mirror aperture $I=H\cap\{x=0\}$ have fixed positive lower bounds. At each circle two independent real analytic $M,J$-even Helmholtz germs vanish on both formal wall jets to all orders. For each finite order two independent real-valued Herglotz waves with smooth densities can satisfy the jets at **both** circles at once to that order.

2. Fill the bounded part of the complement of $E$ by putting $O=\mathbb R^3\setminus\overline E$, and set $Q=O\cap G_A$, $Q_\pm=Q\cap\{\pm x>0\}$. These are connected bounded Lipschitz rooms. The two parts communicate through the disk $I$. The wall of $Q_+$ off $I$ is the upper hidden cap $\Gamma_h$ of $A$. The wall of $Q_-$ off $I$ consists of the negative annulus $\Gamma_-$ of $A$ and the exposed negative face $\Sigma$ of $B$. The real Dirichlet eigenspace $\mathcal E$ of $Q$ at one has **at least two $J$-even directions**. Their pressures on $\Sigma$ are independent for independent modes. The Dirichlet eigenvalue one of $H$ is simple. Exactly one real direction of $\mathcal E$ has $\partial_x w|_I=0$. Every independent return involves a nonzero aperture derivative.

3. The actual matched input has
$$
 \alpha=\delta_e+\delta_{-e}+h\,d\omega,\qquad
 h\in C^\infty(S^2;\mathbb C),\quad
 \alpha|_{\{\omega_z>\eta\}}=\delta_e,\qquad \Pi_L\alpha=\Pi_L\delta_e . \tag{2}
$$
Both complete complex scattered patterns for $\alpha$ coincide and are nonzero. Both true total fields are restrictions of a real $M,J$-even expression $U_0$, including on the hidden chamber. Its restriction to $Q$ is the zero-aperture-derivative direction above. The space of **all** finite complex measures giving equal complete patterns on these bodies is exactly $\mathbb C\alpha$. In particular one forward unit atom forces the opposite unit atom and the entire nonzero smooth correction.

4. More strongly, for the sound-soft envelope total $Z[\mu]$ on $E$ put $\beta[\mu]=\partial_n Z[\mu]|_\Sigma$, where $n$ points from $Q_-$ into $E$. For any $a\in L^2(I)$ let $w_-[a]$ solve Helmholtz on $Q_-$ with zero data off $I$ and $(\partial_{\nu_-}-i)w_-=a$ on $I$, with outward normal $\nu_-=e_x$ there. Define $Ta=\partial_n w_-[a]|_\Sigma$ using the same $n$. For **every** measurable $S\subset\Sigma$ of positive area,
$$
          (Ta)|_S=\beta[\mu]|_S
    \quad\Longleftrightarrow\quad
          (\mu,a)\in\mathbb C(\alpha,a_0),\qquad a_0=-iU_0|_I .    \tag{3}
$$
No symmetry, a priori norm bound or returning equation is required of $a$. The range of $T_S:a\mapsto(Ta)|_S$ is dense in $L^2(S)$. The singular value series for the squared inverse norm of the **pure** pressure diverges on $S$.

5. Define $C_\pm b=b+2i w_\pm[b]|_I$ with the same outward impedance convention. The returning equation is $C_+ C_- a=a$. Keep $E,Q_-,I$ and the exposed and negative walls fixed. Among legal mirror completions with a connected positive chamber and a connected smooth positive cap attached to $C_i$ by smooth continuation of the negative annulus, with no other positive-chamber faces off $I$, the original cap is the only one allowing **both** pressure transfer and return for a nonzero incident measure. No smallness or graph assumption is made on the interior of the replacement cap.

The theorem is an obstruction on selected finite bodies. The mixed illumination in (2) is essential. The theorem does not decide uniqueness for general smooth obstacles under a single pure plane.
