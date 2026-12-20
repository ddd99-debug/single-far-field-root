Run_id: 20261220T184146Z_24c0ec7b6650. Statement: Work in three dimensions at wavenumber one with $e=e_z$, $M(x,y,z)=(-x,y,z)$ and $J(x,y,z)=(x,-y,z)$. Use the entire incident field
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
. Proof:
# theorem thm:mirror-aperture

## statement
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

## proof
We first keep an exact real Dirichlet mode while changing a fold scale over a compact interval. An eigenvalue count forces extra $J$-even returns somewhere on this interval. We next construct an obstruction to any second real local solution in the actual own fluid, using a wall coefficient at an arbitrarily high finite order. The angular and radial interpolation steps give real physical families with this obstruction and with (2). A compactness argument retains the local conclusion as every finite-order diagnostic coefficient is eventually erased. The last steps identify the unrestricted pressure range and the positive wall from actual waves.

### 1. An analytic scalar fold with two genuine circles

Use coordinates relative to the future translation, so $r^2=y^2+z^2$, $(y,z)=r(\sin\phi,\cos\phi)$. Fix $s=\delta r^2$, with $\delta>0$ to be small, and the three levels $a_*=1,b_*=2,c_*=3$. In this section abbreviate $c_*$ by $c$. Define
$$
 D=4s\partial_s^2+4\partial_s,\qquad
 F_j(s)=(s-1)^2(s-2)^2(c-s)H_j(s),\quad j=0,2.
$$
Choose real polynomials with $H_0>0$ on $[0,c+1]$ and
$$
 DF_0(c)=D^2F_0(c)=0,\quad D^3F_0(c)=-48,\qquad DF_2(c)=2(3-\pi^2). \tag{4}
$$
For instance set $H_0(c)=1$. With the value and first derivative of $F_0$ fixed there, prescribe third and fifth derivatives zero. The leading coefficients $(4c)^j$ of $D^j$ determine successively its second, fourth and sixth derivatives by (4). Division by the simple factor at $c$ gives the jet of $H_0$ through order five. Add a large positive multiple of $(s-c)^6$ to its Taylor polynomial to get positivity by compactness. Take $H_2$ affine with value zero at $c$ and derivative chosen by (4).

Put $F_\delta=F_0+\delta^2 F_2$ and
$$
                \Phi_\delta(x,s)=\cos(x\sqrt{1+\delta D})F_\delta(s).
$$
The operator expression is a finite Taylor series in the nilpotent $\delta D$ on these polynomials. Since $\Delta_{y,z}F(s)=\delta DF(s)$, this is a real entire Helmholtz solution in the physical variables, even in $x$. On compact sets with every fixed number of derivatives,
$$
\begin{aligned}
 \Phi_\delta={}&F_\delta\cos x-\tfrac{\delta}2 x\sin x\,DF_\delta
 +\tfrac{\delta^2}8(x\sin x-x^2\cos x)D^2F_\delta\\
 &+\tfrac{\delta^3}{48}\big((x^3-3x)\sin x+3x^2\cos x\big)D^3F_\delta
    +O(\delta^4).
\end{aligned} \tag{5}
$$

**Two ordered roots.** Write $x_1=\pi/2,x_2=3\pi/2$. First work on $0\le s\le c-\ell$ for fixed small $\ell>0$. Away from fixed small neighborhoods of $1,2$, positivity and (5) give simple positive roots near $x_1,x_2$. In either neighborhood $DF_\delta$ has a fixed positive lower bound by the strict double minimum. There put
$$
    A_*=F_\delta,\quad B_*=\delta DF_\delta/2,\qquad
                            \theta=A_* /(A_*+B_*).
$$
Then $0\le\theta\le1$ and on $0\le x\le7\pi/4$,
$$
     \Phi_\delta/(A_*+B_*)=\theta\cos x-(1-\theta)x\sin x+O(\delta)
$$
with derivatives in $x^2$. The model has exactly two zeros as a function of $x^2$, one with $0\le x\le x_1$ and one with $\pi\le x\le x_2$. For $0<\theta<1$ this follows from strict increase of $x\tan x$ on both intervals up to the poles. The intervening signs exclude the gaps. At $\theta=0,1$ use the explicit expressions. Both roots are simple in $x^2$, including the lower one at zero when $\theta=0$. Compactness gives uniform simplicity. The actual normalized value at zero is exactly $\theta$, so the first perturbed root in $x^2$ remains nonnegative, and both selections agree with the previous ones away from the two neighborhoods.

Let $g$ be the larger positive root among these two and let $f$ be the signed square root of the lower root in $x^2$, with signs $+,-,+$ on the three intervals cut out by $1,2$. These are real analytic graphs, with $g>|f|$. Indeed at a crossing the derivative of $\Phi_\delta$ with respect to $x^2$ is $-\delta DF_\delta/2<0$, and the implicit solution for $x^2$ factors as $F_\delta$ times a positive analytic unit. At the physical radii
$$
                  R_i=1/\sqrt\delta,\qquad R_o=\sqrt{2/\delta}
$$
the radial first derivative of the plane trace vanishes, so $\delta DF_\delta$ there equals its second physical radial derivative. The leading field at either crossing is $C_R((r-R)^2-x^2)$ with $C_R>0$. Thus $f_r(R_i)=-1$ and $f_r(R_o)=1$.

**Closing the sheets.** At $s=c$ put $C_\delta(x)=\delta^{-3}\Phi_\delta(x,c)$ and
$$
     L_\delta(x,s)=\int_0^1\partial_s\Phi_\delta(x,c+t(s-c))\,dt.
$$
By (4)–(5) these extend analytically to $\delta=0$, with
$$
 C_\delta=x(\pi^2-x^2)\sin x-3x^2\cos x+O(\delta),\qquad
                   L_0=\frac{F_0(s)}{s-c}\cos x .
$$
On $[x_1,x_2]$ the first two terms of $C_\delta$ are nonnegative with disjoint zero sets. Thus it stays positive on a slightly larger fixed interval still in $x>0$. Put $S=c-s,\ X=L_\delta/C_\delta$. The zero equation there is exactly
$$
                             SX=\delta^3 .
$$
At $\delta=S=0$, $X$ is positive between $x_1,x_2$ with simple zeros at the endpoints. Choose small disjoint endpoint intervals with $X_x$ of fixed nonzero sign in each for small $0\le S\le\ell$ and small $\delta$. Choose $\tau>0$ small so that $X=\tau$ has exactly one root in each interval and $X\ge\tau$ in between. For $\delta^3/\tau\le S\le\ell$ follow $X=\delta^3/S$ in these two intervals. These are simple and join the two selected graphs at $S=\ell$. At $S=\delta^3/\tau$ they have $X=\tau$. For the remaining portion use $S$ as a function of $x$ in a neighborhood of the limiting central interval where $X\ge\tau/2$. The derivative $\partial_S(SX)$ is positive there for small $S$, hence there is a unique small solution $S(x)$. It has $X=\tau$ precisely at the two preceding joining points, and in between $X\ge\tau$ and $0<S\le\delta^3/\tau$. The descriptions agree on their analytic continuations near each join. Thus the closing arc is simple with nonvanishing level gradient. The enclosed part in $s\ge c-\ell$ remains in $x>0$.

**Material and rooms.** The signed lower sheet, upper sheet and this arc give a simple meridian between distinct points on the axis. The graphs at the axis are analytic in $r^2$. Rotation gives an embedded compact smooth sphere bounding the connected material $A$ with connected exterior, obtained by rotating the meridian interior completed by its axis segment. Set $B=MA$. In the graph region the material fibers are $f<x<g$. Their overlap with the reflected fibers is precisely $1<s<2,\ f<x<-f$. The bounded common fluid is
$$
                        H=\{s<1,\ -f<x<f\}.
$$
The other common-fluid pieces there are the outer fibers beyond $\pm g$ and the gap between $-f,f$ for $s>2$. To check the closure region, each positive closing arc and its reflection bounds a disk in its half-meridian with the corresponding segment on $s=c-\ell$. The complements of those attached disks toward increasing $s$ communicate with the free region $s\ge c$. Thus there is exactly one other component $E$, unbounded.

For $s<1$ the room $Q$ has fibers $-g<x<f$. For $1<s<2$ these are again $-g<x<f$, and beyond $2$ the negative part is the reflected material there. The positive room is $H\cap\{x>0\}$. The negative room consists of the parts just described with $x<0$, attached through their open sections. Its exposed face $\Sigma$ is the reflection of the upper graph, the closing arc and the lower graph beyond $2$. The annulus $\Gamma_-$ and the hidden wall $\Gamma_h$ are the portions of $x=f$ for $1<s<2$ and $s<1$. The boundary of $Q$ is smooth through $C_i$ and has a right-angle edge at $C_o$. All rooms are connected Lipschitz domains, with $\bar I$ at positive distance from $\bar\Sigma$. In a small whole tube of $C_o$ the own fluid is split into $E$ and the negative room by the interior sheet $\Sigma$. The same real field vanishes on the two entire walls. It gives a nonzero mode on $Q$, and is positive on $H$ by the first-root selection. It is even in $x$ and has zero $x$ derivative on $I$.

### 2. A forced $J$-even collision and angular distinctions

We now use a compact scale interval $\mathcal J=[\delta_0,\delta_1]$ of sufficiently small positive values. Choose $\delta_1$ in the preceding range. Let $M_1$ count the $J$-even Dirichlet eigenvalues of its $Q$ at most one, with multiplicity. For $\delta_0$ sufficiently small there are at least $M_1+1$ such eigenvalues **strictly below** one. Indeed on $s\le1/2$ one has $g\to3\pi/2,\ f\to\pi/2$ uniformly. Thus $(-4,1)$ times a centered square in $(y,z)$ of side going to infinity lies in $Q$. Use the first $x$ Dirichlet sine, the first even $y$ mode and the first $M_1+1$ modes in $z$. Their products, extended by zero, span a $J$-even subspace with quotients at most $\pi^2/25+o(1)<1$. This proves the assertion by the minimum principle. Fix the interval from now on.

We use small simultaneous $C^1$ deformations of the paired walls. Near a crossing the two signed heights are $f(r,\phi),-f(r,\phi)$, with $f_r$ bounded away from zero. Using the two signed defining functions $x-f,x+f$ in place of $(x,r)$ gives simultaneous local identifications tending to identity in $C^1$ for $C^1$-close heights. They can be taken on a smaller fixed crossing neighborhood and cut off outside it. Elsewhere the separated wall pieces are ordinary normal graphs. More explicitly the first near-identity changes can be cut off to zero in fixed transition bands away from both crossings. The remaining errors are small normal graphs over the already moved single wall pieces there and elsewhere, vanishing in the smaller crossing neighborhoods. Extend the normal shifts by tubular cutoffs. All changes may be taken $J$-equivariant and paired under $M$, by using symmetric charts, cutoffs and normals. The near-crossing map in these coordinates fixes $x$ and preserves the mirror plane. Off the circles the changes can be supported away from that plane. These constructions work also for changes of scale locally in $\delta$, first moving both circles by a smooth radial change when needed. Equivalently use smooth fixed reference wall charts for the separated pieces and their nearby graphs. All maps can be supported in a fixed large ball.

The coefficients of energy and mass on a pulled-back $H^1_0$ space then vary continuously in uniform norm, preserving $J$ parity. The ordered $J$-even eigenvalues vary continuously by min-max. In particular the strict endpoint inequalities on eigenvalue $M_1+1$ persist under sufficiently small changes. A continuous family this close, with an exact nonzero $J$-even mode at one everywhere, must have $\dim\mathcal E^+\ge2$ at some interior parameter, where the plus denotes $J$-even parity. Otherwise the number below one is locally constant throughout the interior, since a simple persistent eigenvalue at one stays isolated from its neighbors. Near $\delta_0$ the count is at least $M_1+1$ and near $\delta_1$ at most $M_1$, a contradiction.

We will keep the whole family in the indicated topology. The topology of the paired walls, the disk, the exposed face and the two passage regions then persists. There are fixed positive lower bounds for the aperture area, hidden volume, $|A\triangle B|$ and the separation of the two circles. For example in the unperturbed family on $s\le1/2$ the hidden half-height exceeds one and $g-f>2$. The interval is compact. All geometric estimates below may depend on it.

Introduce a small nonzero perturbation into the regular scalar solution by using plane data
$$
 P_\delta(y,z)=F_\delta(s)+\epsilon(s-1)^3(s-2)^3\,\delta z^2,\qquad
           W_\delta=\cos(x\sqrt{1+\Delta_{y,z}})\,P_\delta .       \tag{6}
$$
It is still a finite differential expression, real analytic, even in $x$ and $J$ invariant. The constant leading plane coefficients $C_R>0$ are unchanged, since the new term begins at degree three in $t=r-R$. Thus the two signed roots persist by the implicit equation in $x^2$ with the double plane factors. Away from the two crossings use ordinary implicit continuation on the regular compact pieces, including the fold. By compactness one choice of small $\epsilon\ne0$ works throughout $\mathcal J$. Strict positivity on $H$ persists on compact interiors, by the regular boundary roots elsewhere, and near $C_i$ by negativity of the second $x$ derivative between the roots. The full room still has this exact real mode.

The cubic plane coefficient $D_R(\phi)$ in (6) is nonconstant, with a nonzero $\cos^2\phi$ contribution at either circle. In the even extension the coefficient of $x^2$ equals $-C_R-(3D_R+C_R/R)t+O(t^2)$ by the PDE. The root with sign $\sigma_R$, where $\sigma_{R_i}=-1,\ \sigma_{R_o}=1$, is
$$
          x=\sigma_R t\big[1-(D_R/C_R+1/(2R))t+O(t^2)\big].
$$
Fix small nonzero $t$ on the inner, middle and outer lower-graph portions giving a strict angular distinction on each. This can be done uniformly on the compact interval by the nonzero coefficients, or in a finite cover. Keep all subsequent changes sufficiently small in $C^1$ to retain these three strict distinctions on the respective connected components of the wall after removing the two circles. Analyticity on those components and (1) will later exclude every open rotational patch. No such conclusion is drawn just from a small parameter being nonzero.

### 3. A local obstruction at arbitrarily high finite order

In a thin tube at $C_o$ set
$$
 \mathcal T_d=\{x^2+(r-R_o)^2<d^2\},\qquad D_d=G_A\cap\mathcal T_d .
$$
Let $\mathscr L_d$ be the real $H^1(D_d)$ solutions of Helmholtz vanishing on $\partial A\cap\mathcal T_d$ and on the internal sheet $\Sigma\cap\mathcal T_d$. There is no artificial tube boundary condition. For all the families below $D_d$ is connected when $0<d\le d_*$ with $d_*$ sufficiently small and fixed. Indeed $x=f$ there has $f(R_o,\phi)=0,\ 1/2<f_r<2$. In each normal disk it is a simple arc between two boundary points by strict growth away from zero of $t^2+f^2$ on either half. The side $x<f$ communicates in angle through the region at $x=0,\ t>0$. The local sheet $\Sigma$ is the reflection of the part with $t>0$.

We first recall why a nonzero such field has finite vanishing order at a point of the circle. It is smooth up to the smooth own wall locally by Dirichlet regularity. Lift a real solution to a harmonic function by multiplying by $e^\tau$ in one extra coordinate. In normal coordinates based on smooth wall coordinates orthonormal at the point, odd reflection of the solution and even reflection of the two metric-density blocks give a weak solution $v$ of $\operatorname{div}(G\nabla v)=0$ on a ball in dimension $d_0=4$. The normal-tangential blocks are zero and the reflected conormal is continuous. The coefficient is symmetric uniformly positive, Lipschitz and $G(0)=1_{\rm mat}$.

For clarity put $\nu=X/|X|$, $\mu_0=\nu\cdot G\nu,\ Z_0=GX/\mu_0$ in these coordinates. For small radii $s$ set
$$
 H_0(s)=\int_{\partial B_s}\mu_0 v^2,\qquad
 D_0(s)=\int_{B_s}\nabla v\cdot G\nabla v
                 =\int_{\partial B_s} v\,\nu\cdot G\nabla v .
$$
For a nonzero germ both are positive by the Dirichlet identity and oddness. For almost every small radius,
$$
 \begin{aligned}
 H_0'&=((d_0-1)/s+O(1))H_0+2D_0,\\
 D_0'&=((d_0-2)/s+O(1))D_0+
                   2\int_{\partial B_s}(\nu\cdot G\nabla v)^2/\mu_0 .
 \end{aligned}
$$
In the first identity integrate tangentially the error from $\mu_0\nu-G\nu$, which is tangent of size $O(s)$ with bounded surface divergence. The second follows by integrating the divergence of $Z_0(\nabla v\cdot G\nabla v)-2(Z_0\cdot\nabla v)G\nabla v$ using $Z_0\cdot\nu=s$ and $\nabla Z_0=1_{\rm mat}+O(s)$. Hessian terms cancel and the two traces of this vector agree across the reflection. Cauchy–Schwarz gives $(\log(sD_0/H_0))'\ge-C$. The frequency is thus bounded toward zero and the first equation gives a power lower bound on $H_0$. A flat jet is impossible for a nonzero local field by this bound and interior continuation.

**Separated variables at the rim.** In the rest of this calculation $R=R_o$. Put
$$
 u=\sqrt{x^2+r^2}-x,\qquad v=\sqrt{x^2+r^2}+x,\qquad
 \xi=2(\sqrt u-\sqrt R),\qquad \zeta=2(\sqrt v-\sqrt R),\qquad
                        \Lambda_*=2\sqrt R.
$$
The mirror interchanges $\xi,\zeta$. For the gauged field $V=(uv)^{1/4}U$ each angular order $n$ satisfies
$$
 (L_{n,\xi}+L_{n,\zeta})V_n=0,\qquad
  L_{n,t}=\partial_t^2+T_n(t),\qquad
  T_n(t)=\frac{(\Lambda_*+t)^2}{16}
                      +\frac{1/4-n^2}{(\Lambda_*+t)^2}.          \tag{7}
$$
Indeed $x=(v-u)/2,\ r=\sqrt{uv}$ give the Laplacian
$$
       \frac4{u+v}\big[\partial_u(u\partial_u)+\partial_v(v\partial_v)\big]
                                     +(uv)^{-1}\partial_\phi^2 .
$$
Multiplication of the Helmholtz equation by $(u+v)/4$ gives the sum of $\partial_u(u\partial_u)+u/4+\partial_\phi^2/(4u)$ and its partner at $v$. The square roots and gauge remove the first derivatives, giving (7).

Fix $p\ge6,\ p\equiv2\bmod4$. Suppose the two actual sheets have jets
$$
 \xi=F(\zeta)+O(\zeta^{p+4}),\quad \zeta=F(\xi)+O(\xi^{p+4}),\qquad
 F(t)=c t^p+d_1 t^{p+1}+e_1t^{p+2}+f_1t^{p+3},                  \tag{8}
$$
with coefficients independent of $\phi$, $c=1,\ d_1=2/\Lambda_*$. Suppose there is a known member of $\mathscr L_d$ with leading term after gauge $A_0\xi\zeta$ for a nonzero constant $A_0$. We claim that $\dim_{\mathbb R}\mathscr L_d=1$.

For any nonzero member the smooth jets at the rim satisfy the PDE and vanish on both formal sheets. The latter follows from the own zero trace and the zero on $\Sigma$ on the side $r>R$ where the field is smooth through it. There is a least transverse degree $m$ with coefficient not identically zero around the circle. Otherwise every full jet at an edge point would vanish, contrary to the preceding bound. The leading harmonic polynomial vanishes on the two axes, so $m=2l$ is positive and even. It is a multiple of $\operatorname{Im}[(\xi+i\zeta)^m]$ and its swap parity is $\varepsilon=(-1)^{l+1}$. Project the **formal jet** onto this swap parity and onto any real Fourier component of order $n$ with nonzero leading coefficient. These projections are valid through the required orders since (8) is exchanged by the swap and has constant displayed coefficients. No reflection of the actual field into a hidden region is needed.

Denote this series by $V$ and use $L=L_n$ just in this calculation. Put
$$
                  f(t)=V(0,t),\qquad g(t)=\partial_\xi V(0,t).
$$
Then $g=A t^{m-1}+\cdots$ with $A\ne0$ and
$$
             f(t)=-F(t)g(t)+O(t^{m+p+3}).                       \tag{9}
$$
Indeed the omitted sheet terms multiply a derivative of order at least $m-1$ in $t$. The quadratic correction costs order at least $2p+m-2\ge m+p+3$. This works before projection too.

The operators in (7) commute. At zero, apply $L_\zeta^j V=(-1)^j L_\xi^j V$ and the swap parity, also with one or both ordinary derivatives taken after the operator powers. This gives
$$
 \begin{aligned}
   L^j f&=\varepsilon(-1)^j L^j f,\\
   L^j g&=\varepsilon(-1)^j\partial_t L^j f,\\
   \partial_t L^j g&=\varepsilon(-1)^j\partial_t L^j g .
 \end{aligned}                                                     \tag{10}
$$
These are evaluations at zero. In particular $L^l g,\partial_t L^l g,L^{l+1}g$ vanish there since $f$ begins at order at least $m+p-1$. Induction gives
$$
    L^j=\partial_t^{2j}+jT_n\partial_t^{2j-2}
             +j(j-1)T_n'\partial_t^{2j-3}
               +\text{terms of derivative order at most }2j-4
$$
with nonexistent terms omitted. The three vanishings give
$$
    g=A t^{m-1}\left(1-\frac{T_n(0)t^2}{2(m+1)}
                        -\frac{T_n'(0)t^3}{4(m+1)}+O(t^4)\right).
$$
For instance the coefficient at $m+2$ comes from $(l+1)lT_n'(0)(m-1)!A$ divided by $-(m+2)!$, after the coefficient at degree $m$ has vanished.

Now $j=(m+p+2)/2$ has the parity of $l$, so $L^j f(0)=0$. In this row the top derivative uses the coefficient at degree $m+p+2$ in (9), the next uses $-d_1A$ and the next $-cA$. Dividing by $-(m+p+2)!A$ gives
$$
  0=f_1-\frac{2d_1 T_n(0)+c T_n'(0)}{4(m+1)}
           +\frac{2d_1 T_n(0)+c T_n'(0)}{4(m+p+1)} .
$$
Consequently
$$
           f_1=\frac{p\,[2d_1T_n(0)+cT_n'(0)]}
                           {4(m+1)(m+p+1)}.                      \tag{11}
$$
The known solution fixes this same number by $(m,n)=(2,0)$. The bracket equals $3\Lambda_*/8+2(1/4-n^2)/\Lambda_*^3$. Its initial value is positive and it decreases strictly with $n^2$. The denominator increases with $m$, so equality forces $m=2,n=0$. This applies to every nonzero component at the leading degree. Any independent member would give a nonzero combination canceling the whole leading coefficient, forcing a larger finite order, which is impossible. This proves the claim, without any angular cutoff.

### 4. Plane rows realizing both the obstruction and its erasure

For $R=R_i$ or $R_o$ define the normalized real analytic ODE solution
$$
 (\tau P')'+(\tau/4-n^2/(4\tau))P=0,\qquad
                  P_{n,R}(R)=0,\quad P_{n,R}'(R)=1.
$$
Here $P=P_{n,R}$. By the separated equation giving (7), the products
$$
              P_{n,R}(u)P_{n,R}(v)\cos(n\phi)                   \tag{12}
$$
are real analytic Helmholtz germs even under $M,J$, zero on the model sheets $u=R$ and $v=R$ of (1). In particular orders zero and one are independent. The normalized scalar model at each circle is
$$
                  U_{\rm mod}= C_R P_{0,R}(u)P_{0,R}(v).
$$
Its trace on $x=0$ agrees with (6) through order two in $r-R$. At the inner circle use this model trace at all finite stages. At the outer circle the following variant is used at order $p$.

The gauged scalar model in (7) begins with $A_0\xi\zeta,\ A_0=C_R R^{3/2}>0$. There is no cubic term since it would be harmonic and zero on both axes. On the diagonal $\xi=\zeta=t$ add to the gauged trace
$$
                       d_{p+1} t^{p+1}+d_{p+2} t^{p+2}
$$
and retain symmetry. These analytic Cauchy data give a symmetric analytic solution by the noncharacteristic plane problem with zero $x$ derivative. Equivalently we need only its recursive finite Taylor coefficients. The difference begins with the two harmonic homogeneous polynomials $d_j H_j$ at these degrees, since the potential is of order zero with no first derivatives. The symmetric harmonic polynomials normalized on the diagonal are
$$
      H_j(\xi,\zeta)=2^{-j/2}\operatorname{Re}
                   \big[(e^{-i\pi/4}(\xi+i\zeta))^j\big],
              \qquad H_j(0,1)=2^{-j/2}\cos(j\pi/4).
$$
The two axis values for $j=p+1,p+2$ are nonzero. With
$$
    d_{p+1}=-A_0c/H_{p+1}(0,1),\qquad
    d_{p+2}=-A_0d_1/H_{p+2}(0,1)
$$
the implicit root at $\xi=0$ is $\xi=c\zeta^p+d_1\zeta^{p+1}+O(\zeta^{p+2})$. Indeed divide the field at $\xi=\kappa\zeta$ by $\zeta^2$ and use the nonzero derivative $A_0$ in $\kappa$. The first derivative of the field on the axis is $A_0\zeta+O(\zeta^3)$, giving those first two coefficients. The partner is swapped. Take $e_1,f_1$ in (8) from this solution itself.

Use the resulting **ungauged** diagonal data as plane target at the outer circle, substituting $t=2(\sqrt r-\sqrt R)$ and dividing the gauged trace by $\sqrt r$. Call the resulting two targets $J_{p,R}(r)$. They are angularly constant and agree with the parabolic traces through order $p$. For an actual $x$-even solution, matching the plane rows through order $p+4$ at every angle matches every transverse coefficient through that degree. This follows from
$$
           \partial_x^{2j} U|_{x=0}
                           =(-1)^j(1+\Delta_{y,z})^j U|_{x=0},
$$
including all tangential derivatives of the data. The graph jets then agree through degree $p+3$. Indeed dividing by $\zeta^2$ in the preceding root formula makes the discrepancy $O(\zeta^{p+3})$ in the equation for $\kappa$, giving $O(\zeta^{p+4})$ in $\xi$. Thus the finite-stage actual field has (8). Later, prescribing the unchanged parabolic trace to every order gives the full jets (1).

### 5. Standing sources, radial interpolation and outgoing moments

Use a closed ball $\overline B_D$ about the relative center containing all the template bodies and rooms in its interior, with room for the small paired changes. All auxiliary source radii will be strictly between the two radii at the given scale. For now use the fixed relative interval
$$
  K_\delta=[\theta_- R_i,\theta_+ R_i],\qquad
                 1<\theta_-<2^{1/4}<\theta_+<\sqrt2 .
$$
The circles of these radii lie in the common material with uniform clearance. Call these the remote radii. For a finite list $\lambda$ of real smooth even angular densities on circles $Y_b(\psi)=(0,b\sin\psi,b\cos\psi)$, define
$$
\begin{aligned}
  S\lambda(X)&=\sum_b \int
        \frac{\cos |X-Y_b|}{|X-Y_b|}\lambda_b(\psi)\frac{d\psi}{2\pi},\\
  \mathcal A\lambda(\omega)&=\sum_b\int
                e^{-i\omega\cdot Y_b}\lambda_b(\psi)\frac{d\psi}{2\pi}.
\end{aligned}                                                        \tag{13}
$$
The list norm is the sum of $L^1(d\psi/(2\pi))$ norms. Use labeled lists also when some carriers coincide. The operators extend by the same formulas to summable lists, on open sets separated from the closed support for $S$. On the unit sphere every fixed derivative of $\mathcal A\lambda$ has norm bounded by a constant times the list norm since all radii are bounded.

A measure $q$ is Hermitian if it is unchanged by $q\mapsto\overline{q(-\,\cdot)}$. Then $\mathcal H q$ is real and $\mathcal A\lambda$ is Hermitian for real $\lambda$. Use the $M,J$-invariant Hermitian space for regular waves, and the indicated real even lists for sources. Write $v_\lambda$ for (13) with outgoing exponential in place of cosine. The plane-wave spherical average $4\pi\sin |X|/|X|$ gives
$$
                     S\lambda=v_\lambda-
            \frac{i}{4\pi}\mathcal H(\mathcal A\lambda\,d\omega).
$$
Translate everything by $T_* e$ with one $T_*\in2\pi\mathbb N$ to be fixed below. This preserves both reflections and $e^{iz}$. Thus a real field $\mathcal H q+S\lambda$ in relative coordinates has in global coordinates the incident measure and scattered amplitude
$$
   \mu=e^{-iT_*\omega_z}
          \left(q-\frac{i}{4\pi}\mathcal A\lambda\,d\omega\right),\qquad
             F_{\rm sc}=4\pi e^{-iT_*\omega_z}\mathcal A\lambda .   \tag{14}
$$
We will verify the full walls and source placement as well. Put $\mathcal M\mu=\Pi_L(e^{-iT_*\omega_z}\mu)$, identifying the moments with the projection onto spherical polynomials through degree $L$ using area measure. Use the same notation for densities. Denote by $\mathcal P$ the corresponding finite-dimensional real space of $M,J$-invariant Hermitian spherical polynomials.

**Radial inverse.** For any fixed integer $q_*\ge1$, let $\mathcal R$ be the values and radial derivatives of orders $0,\ldots,q_*$ on the plane $x=0$ at **both** $R_i,R_o$, in every angle. We construct a bounded linear solve $D_0$ from regular incident measures to lists at finitely many remote radii, satisfying
$$
                      \mathcal R(\mathcal H\mu+S D_0\mu)=0 .       \tag{15}
$$
We usually suppress the indices $\delta,q_*$. Each row is solved in every angular order, allowing exponential cost in that order.

In normalized cosine coefficients the radial kernel of (13) at order $m\ge0$ is
$$
  K_m(r,b)=\int e^{-im\phi}
       \frac{\cos\sqrt{r^2+b^2-2rb\cos\phi}}
            {\sqrt{r^2+b^2-2rb\cos\phi}}\frac{d\phi}{2\pi}.
$$
The complex Fourier formula here gives the multiplier for a cosine as well. At fixed $m$, at either endpoint $R$ and any fixed $d>0$, with inward signs,
$$
 \begin{aligned}
 K_m(R,R\pm h d)&=(\pi R)^{-1}\log(1/h)+O(1),\\
 h^j\partial_r^j K_m(R,R\pm h d)&\longrightarrow
                  \frac{(j-1)!}{\pi R(\pm d)^j},\quad j\ge1 .
 \end{aligned}                                                       \tag{16}
$$
To check this put $v=2\sin(\phi/2)$ near zero. The denominator becomes $\sqrt{(b-r)^2+rbv^2}$. The term with constant numerator and Jacobian is obtained by integrating its reciprocal, giving an inverse hyperbolic sine with singularity $-(\pi\sqrt{rb})^{-1}\log|b-r|$. The symmetrized weight including the Jacobian differs from that constant by $O(v^2+(b-r)^2)$ and is analytic there. Its contribution after $j$ derivatives is bounded by $C_{j,m}\int_0^{v_0}(|b-r|+v)^{1-j}\,dv$ on a small fixed arc, by the product rule for the analytic weight and inverse square root. The complementary arc stays smooth. These bounds are lower order and uniform on the compact range of radii. This proves (16).

The $2(q_*+1)$ row functions of $b$ at each $m$ are analytic in $(R_i,R_o)$ and independent by successively testing the highest singular power at each end, then the logarithm. Thus one can choose $q_*+1$ distinct remote radii on each side of $\sqrt{R_iR_o}$ giving an invertible square system, simultaneously at every $m$. Indeed the determinant is nonzero somewhere by independence, hence nonzero on a dense open subset of the connected product of the unrestricted intervals. Restriction to the indicated open ordered subregion and Baire's theorem give the assertion.

Here is the needed uniform cost at high $m$. Put $q=\min(r,b)/\max(r,b)$, $C_m=4^{-m}\binom{2m}{m}$. At separated pairs,
$$
         \frac{K_m(r,b)}{q^m C_m}
                       = |r^2-b^2|^{-1/2}+O(1/m),                \tag{17}
$$
including any fixed number of derivatives after the extraction. With $\zeta=q e^{i\phi}$ factor the kernel as $(1-\zeta)^{-1/2}B(\zeta)$, where
$$
 B(\zeta)=\frac{\cos\big(\max(r,b)\sqrt{(1-\zeta)(1-q^2/\zeta)}\big)}
                    {\max(r,b)\sqrt{1-q^2/\zeta}} .
$$
The branches for $r,b$ are chosen on their fixed ordered neighborhood. The cosine of the square root is entire in its argument squared. Thus $B$ is analytic on an annulus containing $|\zeta|=1$, with $B(1)=|r^2-b^2|^{-1/2}$. The Laurent coefficient at index $m$ of the product, expanded for $q^2<|\zeta|<1$, is $q^{-m}K_m$. Subtract $B(1)$, factor $1-\zeta$ from its difference and convolve the exponentially decreasing Laurent coefficients of the quotient with the coefficients of $(1-\zeta)^{1/2}$, which are $O((1+j)^{-3/2})$ at order $j$. The error is $O(m^{-3/2})$ before division by $C_m\asymp m^{-1/2}$. The same argument on small complex neighborhoods, keeping the ordering branches, gives the derivative assertion by Cauchy estimates.

Before evaluating the derivative rows multiply the kernel by $(r/R_i)^{-m}$ at $R_i$ and by $(r/R_o)^m$ at $R_o$. These triangular row changes cost a polynomial in $1+m$ for fixed $q_*$. Divide each column by
$$
                        C_m\max(R_i/b,b/R_o)^m .
$$
The limit is block diagonal by (17), with inner block the derivatives at $R_i$ of $(b^2-r^2)^{-1/2}$ for the smaller radii and outer block the derivatives at $R_o$ of $(r^2-b^2)^{-1/2}$ for the larger ones. Passing to derivatives in $r^2$ is an invertible triangular change. After factoring row constants and nonzero column values each block is a Vandermonde matrix in distinct inverse squared gaps. Thus each original inverse has norm at most
$$
     C_{q_*}(1+m)^{q_*+1}(\sqrt{R_o/R_i})^m
                       \ \le\ C'_{q_*}D_*^m                      \tag{18}
$$
for any one fixed $D_*>2^{1/4}$.

For uniform choices over $\mathcal J$, choose such radii at one scale and keep the ratios to $R_i$ fixed. The high-order limits above remain uniformly invertible locally, and all remaining finitely many determinants stay nonzero on a neighborhood. Take a finite cover and combine the **outputs** on the labeled lists with a continuous partition of unity supported in those neighborhoods. This still solves the prescribed rows and yields (18) uniformly at the given order $q_*$. This construction also gives an inverse on arbitrary finite-mode rows, or rows with sufficiently small high-order tails, applying (18) at each order separately.

For a complex vector $\omega\in\mathbb C^3$ apply the row solves complex linearly to the $M,J$ symmetrization of $e^{i\omega\cdot X}$. The angular coefficients on the plane, with derivatives through any fixed order $q_*$, have bounds
$$
       C_{q_*}(1+m+|\omega|)^{q_*}
                     e^{C|\omega|}\frac{(C|\omega|)^m}{m!}.
$$
For example expand the exponentials in $e^{i\phi}$ and $e^{-i\phi}$ and group powers with index difference $m$. The inequality $(m+j)!\ge m!j!$ gives this estimate, with extra polynomial factors from the radial derivatives, since the two radii lie in fixed positive compact ranges. The constant $C$ in the exponential and factorial base can be independent of derivative order. Equivalently one can use a fixed small complex disk in $r$ for the derivative estimates. Thus the solved densities depend holomorphically on $\omega$ with norm in every fixed angular $C^j$ bounded by $C_{q_*,j}e^{B_1|\omega|}$, using (18). One can take $B_1$ independent of $q_*,j$, absorbing fixed polynomial factors into a small extra exponential. Integrate these point solves against $\mu$ on the sphere to define $D_0\mu$ in (15). For Hermitian measures it has real values by the real rows, and its Fourier coefficients are bounded by $C^{m+1}/m!$ times the measure norm at each fixed row order. Norm continuity in $\delta$ of the solve from measures with total variation norm into the list norm follows by finite Fourier continuity and uniform tail summability.

**Independent outgoing moments.** For any fixed $T_*$ the map $\lambda\mapsto\mathcal M\mathcal A\lambda$ on arbitrary finite additional lists in $K_\delta$ with real cosine-polynomial densities and $\mathcal R S\lambda=0$ is onto $\mathcal P$. In particular it has a finite real right inverse $B_0$ with
$$
                 \mathcal R S B_0=0,\qquad
                 \mathcal M\mathcal A B_0=1_{\rm mat}.           \tag{19}
$$
Indeed let $g\in\mathcal P$ annihilate its range under the real part of the $L^2$ inner product. Then
$$
           Z_g(Y)=\int_{S^2}e^{-i\omega\cdot(Y+T_*e)}
                                    \overline{g(\omega)}\,d\omega
$$
is real on real arguments and even under both reflections. Its $m$th cosine coefficient on $Y=Y_b(\psi)$, as a function of $b\in K_\delta$, vanishes on all finite point combinations of radii annihilated by the $2(q_*+1)$ scalar rows at $m$. This follows by using just that mode in $\lambda$. Therefore the functional factors through those rows by linear algebra, so the coefficient is a linear combination of their row functions. Analyticity extends this to $(R_i,R_o)$. The coefficient of $Z_g$ is regular at both endpoints, and the separate power and logarithm tests (16) force every multiplier to vanish. This holds at every $m$. Consequently $Z_g$ vanishes on an open plane annulus with zero $x$ derivative by parity. Cauchy uniqueness and continuation give $Z_g=0$ identically. Differentiation at $-T_*e$ gives all polynomial moments of $\bar g$ zero, hence $g=0$. This proves surjectivity.

One may take a continuous $B_0$ on $\mathcal J$. At any one scale choose finite preimages of a basis. Move their radii by fixed ratios, then correct the small errors of their finitely many Fourier rows by the row inverse above. The outgoing moment columns vary continuously and their determinant stays nonzero on a neighborhood. Invert there and combine these exact preimages on a finite cover by a partition of unity. Only finitely many angular orders are used in $B_0$. All these continuity and boundedness statements are at the **given** $q_*,L$.

### 6. Prescribing the incident cap without spoiling the rows

For a fixed finite regular approximation order $k_0$ use the output norm of
$$
 \mathcal D\mu=(\mathcal H\mu|_{\overline B_D},D_0\mu)
     \quad\text{in}\quad C^{k_0}(\overline B_D)\times\bigoplus L^1(S^1).
$$
In the complexified $M,J$-invariant spaces, the output $b(\omega)$ of a symmetrized unit point mass has the entire extension of §5. Increase $B_1$ so that
$$
                       \|b(\omega)\|\le C_{q_*,k_0}e^{B_1|\omega|}
$$
also for the first component. This exponent may still be independent of $q_*,k_0$ since the spatial ball is fixed. **Fix** $T_*\in2\pi\mathbb N$ with $T_*>2B_1$ once for all choices of $\eta,L$ and all stages. This gives the common translated housing.

Let $\mathcal B=\{|\omega_z|<\eta/2\}$. Smooth symmetric densities supported compactly in $\mathcal B$ can approximate in the $\mathcal D$ norm every target generated by finite measures or finite directional derivatives of point masses, while matching arbitrary values of $\mathcal M$ exactly in the appropriate symmetry space. We prove the independence of the two prescriptions. For complex data a continuous functional on the first output pair and a moment functional annihilating all such band densities give
$$
                 \ell b(\omega)+e^{-iT_*\omega_z}P(\omega)=0       \tag{20}
$$
on the band for an invariant spherical polynomial $P$. This also follows for symmetrized inputs since the expression is invariant. The identity holds on the full real sphere by analyticity. If $P\ne0$ take a horizontal real unit vector $u$ such that $P$ is nonzero somewhere on its meridian. Continue on $\omega=u\cos w+e\sin w$ to $w=i t$. For large $t$ the complex vector has norm at most $2\sinh t$. The second term in (20) has modulus at least $c e^{T_*\sinh t-Ct}$ since $P$ restricts to a nonzero Laurent polynomial in $e^t$. This contradicts the type bound for $\ell b$. Thus $P=0$ and $\ell b$ vanishes on all real directions, including the resulting tangential derivatives. Hahn–Banach proves the stated density in the product of the closed output span and the moment space. The moment map alone is onto by finite dimensionality. Correct a small moment error with a small output error by a fixed right inverse using smooth band densities. Averaging with the Hermitian involution now gives the real assertion. Indeed all these maps commute with the corresponding real structures, including the translation multiplier.

The regular $W_\delta$ of (6) is an allowed target. Applying $P_\delta(i^{-1}\partial_\xi)$ at $\xi=0$ to
$$
             e^{i\xi\cdot(y,z)}\cos(x\sqrt{1-|\xi|^2})
$$
gives this field by the Cauchy data. These are derivatives of averages of sphere directions. Denote the corresponding solved list by $D_0 W_\delta$, a notation for applying the same differentiations to $D_0$. It is the row solve for $W_\delta$, continuous in $\delta$ since there are only finitely many angular orders. Its higher rows need not be zero.

We need also bounded linear approximation for a family of input measures. Given $\rho>0$ there is a real linear map $\mathcal B_0$ from the invariant Hermitian measures to a finite span of smooth Hermitian band densities such that
$$
          \mathcal M(\mu+\mathcal B_0\mu)=0,\qquad
       \|\mathcal D(\mu+\mathcal B_0\mu)\|\le\rho\|\mu\|_{\rm TV}. \tag{21}
$$
First use complex symmetrized point masses. Approximate the negatives of their output-moment pairs by the preceding result. The targets vary continuously with direction on a compact sphere, so finitely many approximants combined by a continuous partition of unity give uniformly small errors. Integrate the resulting combination against the input measure, then correct the remaining moment error by the fixed right inverse, taking the initial tolerances small enough for its norm. Finally impose the real structure. This proves (21). To make the maps continuous in scale, first use half the tolerance at each fixed scale. Norm continuity of $\mathcal D$ in $\delta$ gives the bound on a neighborhood and moment cancellation is independent of $\delta$. Patch finitely many such maps with a partition of unity. The same argument for continuous target output pairs on $\mathcal J$, including $(N W_\delta,N D_0 W_\delta)$ for fixed $N$, gives continuous choices of their band approximants with uniform errors and the same specified moments. Here and below the finite spans and the norms of the correction maps may depend on each fixed stage and its accuracy.

Include the main radii and those of $B_0$ in the common source list, allowing any additional radii in the permitted interval of bounded size. Set
$$
 \begin{aligned}
 D_1&=D_0-B_0\mathcal M\mathcal A D_0,\qquad
 P_H=(\delta_e+\delta_{-e})/2,\qquad P_A=(\delta_e-\delta_{-e})/2,\\
             \lambda_*&=B_0(4\pi i\,\Pi_L P_A).
 \end{aligned}
$$
Here $iP_A$ is Hermitian. We have
$$
 \mathcal R(\mathcal H\mu+S D_1\mu)=0,\qquad
 \mathcal M\mathcal A D_1=0,\qquad
 \mathcal R S\lambda_*=0,\qquad
                 \mathcal M\mathcal A\lambda_*=4\pi i\,\Pi_LP_A.   \tag{22}
$$
The norm of $D_1\mu$ is bounded by a fixed multiple of $\|D_0\mu\|$ at the present stage. Choose a smooth real odd function $\chi(\omega_z)$ equal to one for $\omega_z\ge\eta$ and define
$$
         K\lambda=\frac{i}{4\pi}\chi\mathcal A\lambda\,d\omega,\qquad
                       K_1\lambda=K\lambda+\mathcal B_0 K\lambda .
$$
These are invariant Hermitian smooth densities. We have $\mathcal M K_1\lambda=0$ and
$$
      \|\mathcal D K_1\lambda\|\le C\rho\|\lambda\|,\qquad
                       \|D_1 K_1\|\le C'\rho .                    \tag{23}
$$
On the open cap $\omega_z>\eta$, $K_1\lambda=i\mathcal A\lambda\,d\omega/(4\pi)$. The constants in (23) are uniform on the scale interval and over the positions of additional bounded source circles. At the fixed chosen tolerance the smooth norm of this correction in any prescribed finite order is bounded by a constant times $\|\lambda\|$, by the bounded kernel derivatives and the finite smooth span in (21). Choose $\rho$ sufficiently small to make the last operator norm in (23) less than $1/2$. These are estimates on the whole list space with its summed $L^1$ norm.

### 7. An exact finite-stage physical family

For clarity we specify a common region of estimates for all stages. Near each circle let $t=r-R$, $\sigma_{R_i}=-1,\ \sigma_{R_o}=1$. The open regions
$$
                  0<-\sigma_R t<\ell_0,\qquad |x|<|t|/4            \tag{24}
$$
lie in the common material of the templates and of all sufficiently $C^1$-close pairs with the same circles and slopes. This follows from the signed lower heights and clearance from the other graph for small fixed $\ell_0$. Also use a small open tubular neighborhood of the compact remote carrier annulus on $x=0$, with closure strictly inside the common material, disjoint from these edge neighborhoods. Remove these three open sets from $\overline B_D$, denoting the remaining compact set by $\mathcal D_{*,\delta}$. It contains the fluid closures within the ball and the required root charts on the fluid side, provided the paired deformations are sufficiently small. The new near carriers of radii $R-\sigma_R h d$ for $1\le d\le2$ and $0<h<\ell_0/4$ have distance at least $c h$ from this compact set by (24). Remote carriers have a fixed positive distance. All choices have uniform margins on $\mathcal J$.

Start with $p=10$ and $q_*=p+4$. Fix the operators of §§5–6 for these rows. We need the normalized plane prescription $J_{p,R}$ of §4 at both radii. The residual target minus the actual rows of $W_\delta$ vanishes in orders zero, one and two and uses only cosine frequencies zero and two. Put $q_*+1$ near circles at each end, with radii
$$
                      R_i+h d_l,\qquad R_o-h d_l
$$
for distinct fixed $d_l$ between one and two. For each of the two angular frequencies solve for near densities $\lambda_h$ to supply the exact residual by $S\lambda_h$. Divide the value rows by $\log(1/h)$ and multiply derivative rows of order $j$ by $h^j$. At $h=0$ the limiting matrices are block diagonal by (16), each block a Vandermonde matrix in $1/d_l$ up to nonzero row factors. They are uniformly invertible for all sufficiently small positive $h$ on $\mathcal J$. The scaled right sides are $O(h^3)$, hence so are the densities, with all fixed angular derivatives. They depend continuously on $\delta$. Put
$$
                   \lambda^0=\lambda_h-B_0\mathcal M\mathcal A\lambda_h .
$$
This preserves the exact radial rows, has $\mathcal M\mathcal A\lambda^0=0$ and changes the field only by remote terms of norm $O(h^3)$ beyond the near terms just solved.

**Stability of the moving roots.** We show that $W_\delta+S\lambda^0$ gives paired walls arbitrarily close in $C^1$ to those of $W_\delta$ as $h\downarrow0$. Off fixed neighborhoods of the two crossings this follows in smooth collars from regularity of the old level and separation from the carriers. Near either circle we have uniformly
$$
                   W_\delta=C_R(t^2-x^2)+O((|t|+|x|)^3).
$$
On the sector $|t|/2\le|x|\le2|t|$ the distance to each near circle is at least a constant times $h+|t|$. The absolute change of field there is at most $C h^3(1+|\log(h+|t|)|)$, and its meridian derivatives of orders $k=1,2$ cost at most $C h^3(h+|t|)^{-k}$. Indeed the distance squared in the kernel is $x^2+(r-b)^2+4rb\sin^2(\phi/2)$ in angular difference. A derivative of order $k$ costs at most a constant times distance to the power $-1-k$ locally. Integration in angle gives the bounds, also after fixed angular differentiations by shifting the angular derivatives to the finite Fourier densities.

For $|t|\le h/4,\ |x|\le2|t|$ the distance is still bounded below by a constant times $h$. The Hessian change is $O(h)$ there. The change and its first derivatives vanish at $t=x=0$ by the preserved rows and $x$ parity. Taylor's formula gives $O(h t^2)$ for the value and $O(h |t|)$ for the gradient on this region. Combining the two estimates on the root sector, the value error divided by $t^2$ and the meridian gradient error divided by $|t|$ tend uniformly to zero, also after fixed angular differentiations.

The signs of the field at $|x|=|t|/2,2|t|$ are opposite, and the derivative in $|x|$ throughout is negative of size at least $c_1|t|$. This gives unique roots with the original signed choice. They join analytically across $t=0$ for fixed $h$, by evenness and the preserved double factors. The root error is $o(1)|t|$ uniformly and the first derivative errors are $o(1)$ by the implicit first derivative formula, using the bounded old Hessian to compare gradients at the shifted root. These estimates give the claimed $C^1$ closeness, and the simultaneous maps of §2 preserve all components.

The hidden positivity persists too. On the short fibers between the two symmetric roots at $C_i$ on the aperture side, the distance to the near circles is comparable from below to $h+|t|$ even for $x=0$. The same integrated estimate keeps the $x$ second derivative negative. Hence the field is positive between the two zeros. Everywhere else in $H$ use uniform closeness on compact interiors and the simple root property by the wall. Fix $h>0$ sufficiently small for all these estimates, with the endpoint spectral inequalities and angular distinctions of §2 still strict.

**Exact incident correction.** Use $k_0\ge q_*+4$ in §6. Take a large positive scale $N$ and choose the band approximation
$$
 \begin{aligned}
 q_0&=\delta_e+\delta_{-e}+h_0\,d\omega,\qquad
    \operatorname{supp}h_0\subset\mathcal B,\qquad
                    \mathcal M q_0=\Pi_L P_H,\\
 \|\mathcal Hq_0-N W_\delta\|_{C^{k_0}(\overline B_D)}
           &+\|D_1 q_0-N D_1 W_\delta\|<1 .
 \end{aligned}                                                       \tag{25}
$$
This is approximation after subtracting the two point masses from the output target and prescribing the indicated moment independently. Use a small enough tolerance for the fixed map $D_0\to D_1$. The two atoms have exactly unit coefficients. The choices are continuous on $\mathcal J$.

On the finite labeled list including all near and remote radii solve
$$
 \lambda=N\lambda^0+\lambda_*+ D_1 q_0-N D_1 W_\delta
                       +D_1 K_1\lambda,\qquad q=q_0+K_1\lambda .   \tag{26}
$$
This is a uniform contraction by (23). It gives continuous solutions, with
$$
 \|\lambda/N-\lambda^0\|\le
          2\big[(1+\|\lambda_*\|)/N+C'\rho\|\lambda^0\|\big] .
$$
The list consists of smooth densities with angular coefficients bounded by $C^{m+1}/m!$ at order $m$, uniformly on the scale interval for these fixed choices. Indeed the initial and moment correction terms are finite Fourier sums and every infinite part on the right of (26) is an incident solve for a bounded measure. By (22) and the subtraction of the regular solved term, the exact equations are
$$
 \begin{aligned}
 \mathcal R[(\mathcal H q+S\lambda)/N]&=\mathcal R(W_\delta+S\lambda^0),\\
               \mathcal M q&=\Pi_L P_H,\qquad
                \mathcal M\mathcal A\lambda=4\pi i\,\Pi_L P_A .
 \end{aligned}                                                       \tag{27}
$$
In particular the higher nonzero rows on the first line are retained. They would not follow merely from enforcing double zeros.

At the already fixed $h$, the operator $S$ is bounded from the source norm into $C^{k_0}$ on $\mathcal D_{*,\delta}$, meaning the ambient derivatives there, uniformly in $\delta$. Use (23), (25) and (26), first making $\rho$ sufficiently small and then fixing $N$ sufficiently large, to make the normalized real field $(\mathcal H q+S\lambda)/N$ arbitrarily close there to $W_\delta+S\lambda^0$. In ordinary collars the roots remain regular. Near the crossings the same conclusion follows by division by $t^2$ on the signed charts as detailed below in (31). The known positive double coefficients, the roots and all strict geometric properties persist. The near and remote carriers are indeed in both materials. The plane and graph jets of §4 are exact. In particular the local dimension statement of §3 holds at this finite stage.

On the specified cap $h_0$ and the band part of $K_1$ vanish on the cap, and its remaining smooth density is $i\mathcal A\lambda/(4\pi)$. The translation leaves both atoms unchanged. The last line of (27) gives $\Pi_L\mu=\Pi_L P_H+\Pi_LP_A=\Pi_L\delta_e$ in (14). The degree-one part of $\Pi_LP_A$ is nonzero, so the physical scattered amplitude is nonzero. Thus the normalized field gives an exact mode with a fixed real scaling $N$, and the **unnormalized** one already has the required physical mixture. We will keep $N$ fixed and preserve both the cap and all these moments through the infinite construction.

### 8. Keeping the local exclusion while moving its diagnostic order

**An open condition for bounded local extensions.** At each stage let $w=(\mathcal H q+S\lambda)/N$ be the normalized distinguished real field. Use $d_i=d_*/i$ for $i\ge1$ with $d_*$ as in §3. For each scale let $K_i$ be the ball of radius $d_i/16$ about $(0,0,R_o+d_i/2)$ in relative coordinates. It lies compactly in $E\cap\mathcal T_{d_i}$ by the uniform bound $1/2<f_r<2$ at this collar. For $i,l$ positive integers consider the event that a real $v\in\mathscr L_{d_i}$ has
$$
      \|v\|_{L^2(K_i)}=1,\qquad \int_{K_i}vw=0,\qquad
                        \|v\|_{H^1(D_{d_i})}\le l .               \tag{28}
$$
Both indices are essential since normalization on a shrinking ball can have arbitrarily high cost.

Absence of this event is open in the paired $C^1$ topology with local $L^2$ convergence of the distinguished fields on the moving interior balls. Indeed suppose a sequence of events with converging data. On each tube extend the solution by zero into the own material. It is locally $H^1$ throughout that tube with the same bound by its zero own trace. Exhaust the limiting open tube by compactly contained subdomains. Each lies in the varying tubes eventually. Weak compactness and a diagonal extraction give a limit with $H^1$ norm at most $l$ by lower semicontinuity and exhaustion. It vanishes inside the limiting material, so has zero trace on the local own wall. It solves the equation on the limiting own fluid by interior testing. On every compactly contained piece of the limiting interior sheet $\Sigma\cap\mathcal T_{d_i}$ its trace is zero too. Indeed the sheets converge there and the fields converge locally uniformly along a subsequence by interior elliptic estimates in the own fluid. On a slightly larger ball than $K_i$ the same convergence preserves the unit norm and orthogonality. This gives the limiting event.

Consequently for a compact continuous scale family with no such event there is a common positive tolerance preserving absence. For comparisons at fixed $\delta$ use supremum $C^1$ distances in the common signed and ordinary graph charts of §2 about the preliminary family, and the supremum norm of changes in the fields on $\mathcal D_{*,\delta}$. These sets contain the balls. For the uniform tolerance claim, otherwise take sequences at distances tending to zero and pass to a converging subsequence in the compact family. The graph comparison and the interior ball comparisons just described give precisely the convergence used in the preceding paragraph.

**Increment at a new order.** Enumerate all pairs $(i,l)$, one at each stage $j\ge1$. Put $p_j=10+4(j-1)$. At the end of stage $j$ the normalized plane rows through $p_j+4$ will equal the prescribed targets $J_{p_j,R}$, and the finite lists and regular measures will have the continuity and factorial bounds of §7. Stage one was constructed there. By §3 the distinguished solution at this stage spans the local real space on every such tube. Thus the events (28) are absent at that stage. Reserve a tolerance for the event enumerated at $j$, uniformly on this stage's compact family.

The next required row order is $n=p_{j+1}+4=p_j+8$. Old and new targets agree with the parabolic model through order $p_j$. Let $\mathcal E_{\rm rows}$ denote the new **unnormalized** target through order $n$ minus the actual rows of the old field, using the same $N$. It is zero through order $p_j$. Its remaining Fourier coefficients at order $m$ have a bound $C^{m+1}/m!$ uniformly on the scale interval at this step. Indeed the regular wave has such bounds by §5. The radial derivatives of the kernel on each separated old source circle have bounded Fourier coefficients, with constants depending on the finite differentiated order and the old separation. These multiply the old factorially decreasing angular density coefficients. At each finite stage there are just finitely many old circles and their individual separations have positive minima on the compact interval. The target itself has only angular order zero.

Use the operators of §§5–6 now for row order $q_*=n$. First split $\mathcal E_{\rm rows}$ at a fixed angular cutoff $m_0$. Solve
$$
             \mathcal R S\lambda^{\rm hi}
                    =(\mathcal E_{\rm rows})_{m>m_0}
$$
exactly on the remote main lists. The cost $C_n D_*^m$ of (18) leaves a factorial tail, so this list is arbitrarily small uniformly by taking $m_0$ large. This solves the whole infinite tail.

For the remaining finite angular orders use $n+1$ near circles per end at distances $h$ times fixed distinct numbers between one and two. Solve
$$
             \mathcal R S\lambda^{\rm lo}
                    =(\mathcal E_{\rm rows})_{m\le m_0}
$$
on them. The scaled right sides for the Vandermonde solves of (16) are now $O(h^{p_j+1})$ since the first $p_j+1$ rows starting at the value vanish at each end. Choose $h$ small **after** $m_0$, avoiding all previous radii by taking the new distances sufficiently small. The limits remain uniformly invertible over $\mathcal J$ at this finite step. Consequently
$$
 \|\lambda^{\rm lo}\|\le C_{j,m_0}h^{p_j+1},\qquad
 \|S\lambda^{\rm lo}\|_{C^{p_j-1}(\mathcal D_{*,\delta})}
                                \le C'_{j,m_0} h .                \tag{29}
$$
The second bound uses just distance at least a fixed multiple of $h$ to $\mathcal D_{*,\delta}$ by (24), with derivative cost of order $k$ bounded by $C_k h^{-1-k}$ for the kernel.

Set $\ell_1=\lambda^{\rm hi}+\lambda^{\rm lo}$ and solve
$$
 \Delta\lambda=\ell_1-B_0\mathcal M\mathcal A\ell_1
                   +D_1 K_1\Delta\lambda,\qquad
                    \Delta q=K_1\Delta\lambda .                  \tag{30}
$$
All terms on the list side other than $\lambda^{\rm lo}$ are remote. The tolerance in (23) can be fixed for this step before choosing $m_0,h$, since only the remote $D_1$ follows $K_1$. The contraction yields $\|\Delta\lambda\|\le C_n\|\ell_1\|$ uniformly, and the $C^n(S^2)$ norm of the smooth correction $\Delta q$ has the same kind of bound. Substitution gives
$$
 \mathcal R(\mathcal H\Delta q+S\Delta\lambda)=\mathcal E_{\rm rows},
 \qquad \mathcal M\Delta q=\mathcal M\mathcal A\Delta\lambda=0,
 \qquad
  \left.(\Delta q-i\mathcal A\Delta\lambda\,d\omega/(4\pi))
                            \right|_{\omega_z>\eta}=0 .
$$
The corrected list has factorial angular bounds at this stage by the finite angular part and the incident solves in (30). Continuity follows by the continuous operators and uniform contraction, also for the finite smooth norms of the band correction. For the remote field the norm through order $p_j-1$ on $\mathcal D_{*,\delta}$ is bounded by a constant times $\|\ell_1\|$ because of fixed clearance. Together with (29) we can therefore make
$$
 \|\Delta\lambda\|+\|\Delta q\|_{C^n(S^2)}
 +\|\mathcal H\Delta q+S\Delta\lambda\|_{C^{p_j-1}(\mathcal D_{*,\delta})}
$$
arbitrarily small, uniformly. This uses successively the high-order tail cutoff and then the small near length. We require the near lengths to decrease by a factor of at least four at each step.

### 9. Limiting walls, exact illumination, and the surviving obstruction

We detail how these estimates give actual smooth zeros in the presence of carriers approaching both circles from the material side. For $t=r-R$ take a chart $x=t\zeta$ with $|\zeta-\sigma_R|\le1/4$. For any unnormalized finite-stage real field $U$ the first two rows vanish and so does the $x$ derivative at the circle. The integral Taylor remainder is
$$
 \frac{U(t\zeta,R+t,\phi)}{t^2}
    =\int_0^1 (1-u)(\zeta\partial_x+\partial_r)^2
                     U(ut\zeta,R+ut,\phi)\,du.                  \tag{31}
$$
All chart rays including their tips stay in $\mathcal D_{*,\delta}$. The identity gives uniform bounds on changes, in every fixed chart norm when two more ambient derivatives are controlled. At $t=0$ the value is $N C_R(1-\zeta^2)$ with nonzero $\zeta$ derivative at $\sigma_R$. Thus each sufficiently small step keeps the roots on this chart and its reflected partner smooth by the implicit function theorem, with arbitrarily small $C^1$ change of the two walls. On the remaining compact pieces use the ordinary regular charts. All chart choices can be made uniformly over the compact family at each finite step, and after the first step one may keep the total changes small enough on fixed charts. The roots agree on overlaps by their local uniqueness. The positivity in $H$ follows by the same interior, simple-wall and short-fiber arguments as in §7, since the short fibers at the inner circle stay in the compact region and the changes of the second derivatives are small. The first use of (31) in §7 occurs after the near lengths there have already been fixed.

Choose the changes in §8 summably small, with the total small enough for all the initial strict margins of §§2 and 7. After a tolerance $\epsilon_l>0$ for the event enumerated at stage $l$ is reserved, require every change from $j$ to $j+1$, $j\ge l$, to be smaller in the comparison metrics than $2^{-(j-l+2)}\epsilon_l$. There are only finitely many such requirements at each step. The available estimates and the charts give the next continuous family with arbitrarily small changes, and (8) holds afresh by its prescribed rows. Thus the limiting family has none of the events (28). This is a single limit for all aperture and local norm budgets.

For each fixed derivative order the ambient derivative changes are summable on $\mathcal D_{*,\delta}$ uniformly in $\delta$, since eventually $p_j-1$ exceeds that order. The sources converge as summable lists of total finite variation on bounded circles. The regular measures still consist of the two unit atoms and a smooth density, by convergence of the corrections in every fixed smooth norm. The transforms $\mathcal A\lambda$ of the source series converge in all such norms by bounded support. Away from the closed source support the expression $\mathcal H q+S\lambda$ is an analytic Helmholtz field by differentiation and interior regularity. At the two limiting circles the **closed support** may contain the circles themselves. They have zero source mass. There is no compactness assumption on the radii of analyticity reaching across this support.

Formula (31) now gives convergence with all fixed derivatives on the closed crossing charts. It defines the limiting quotient smoothly at $t=0$ and yields the signed smooth roots through each circle. The limiting walls are $C^\infty$ with the paired topology described in §1 and $C^1$-continuous in $\delta$. Elsewhere their analytic level gradients stay nonzero by construction, and on any smaller closed patch away from the circles the fields are analytic by separation from the closed source support. Both walls are therefore analytic off these circles. The removed sets in (24) and the remote tubular region are indeed inside the common material by the maintained $C^1$ margins. Thus both own fluid closures within the ball are included in the compact region of the estimates. The uniform ambient derivatives on these closures, together with ordinary differentiation in their interiors, give smoothness of the limiting field up to each own wall, also in smooth wall charts. For instance one may pull the finite-stage fields back to fixed charts on the final closed own domain, on which they are smooth, and use their uniform derivative convergence.

Every fixed plane row is eventually exactly that of the unperturbed parabolic germ at each circle. By the finite differential recurrence of §4 and the division in (31), the limiting physical walls have precisely (1) to all orders. They retain the three angular distinctions. If an infinitesimal nonzero rotation were tangent on an open patch, tangency would propagate on the corresponding connected analytic component off the circles, so would hold to every order at an adjacent bounding circle. The field of an affine infinitesimal rigid motion, written with $u=(y,z)$, has the form
$$
                (a_x+b\cdot u,\ a_u-bx+C u)
$$
with $C$ skew. Its pairing with $(1,-\sigma_R u/R)$ on (1) for the signed lower graph is a polynomial. The infinite-order tangency forces this polynomial to vanish identically. Its cubic term first gives $b=0$, then its linear and constant terms give $a_u=a_x=0$. Only rotation about the $x$ axis remains, impossible by the strict angular distinction on that component. The reflected wall has the same property. No open patch, including any meeting the circles, can rotate. In particular the infinite-order jets here do not imply any open patch of either model paraboloid.

For the two finite joint formal tests use (12) in orders $n=0,1$. At any prescribed finite accuracy choose plane polynomials of the form $r^n P_n(r^2)\cos(n\phi)$ interpolating the two germs $P_{n,R}(r)^2\cos(n\phi)$ through at least order two and at least one order beyond the prescription, at both positive radii. This is ordinary Hermite interpolation, since $r^n$ is a unit and $r\mapsto r^2$ is nonsingular there. The even $x$ evolutions give two independent entire solutions with the desired finite jets by the differential recurrence. They can also be taken as smooth-density Herglotz waves. Indeed the plane polynomials allow arbitrary values of the finitely many radial rows in each order. Their evolutions are the directional derivatives used in §6, so are limits in any fixed finite derivative norm on the ball of smooth Herglotz waves by mollifying the finite directional distributions. Impose the real form and even $x$ parity by averaging. Projecting onto the indicated cosine order by rotations and reflection preserves convergence, smoothness and symmetry. Approximating a finite basis of row preimages this way leaves the row matrix onto by finite dimensionality. Thus one can attain the exact nonzero rows in these two distinct angular orders. These formal tests do not assert vanishing on actual open wall pieces.

**Physical field.** In coordinates about the translated center let $U_0=\mathcal H q+S\lambda$ with the final lists. In the open own fluids every compact subset has positive distance to the closed support of the standing measure. Formula (14) is valid there and gives the outgoing correction by direct integration. At infinity the uniform outgoing expansion and Sommerfeld condition for a kernel with source in a bounded set integrate against this finite measure. Its incident measure $\alpha$ has (2) by (27) and the zero increments in (30). The scattering amplitude is nonzero by its degree-one moment. At both full walls the true zero traces and smoothness on the corresponding fluid side were verified above. In particular no layer was placed on the fluid, the aperture, or a physical wall. Exterior uniqueness gives the actual physical totals in both connected own fluids. The incident and outgoing parts need not be separately real, but their sum is real. Both restrictions use the same $M,J$-even expression, including in the hidden fluid. It is positive on $H$, and its derivative $\partial_x U_0$ is zero on $I$.

The restriction to $Q$ belongs to $H^1_0(Q)$ with eigenvalue one. All its boundary pieces have zero trace by the two full wall conditions. On $H$ the same field is a positive Dirichlet eigenfunction. Hence one is the simple first Dirichlet eigenvalue there. Indeed a first eigenfunction can be taken nonnegative by minimizing the Rayleigh quotient with absolute value, and is positive inside by the strong maximum principle. Orthogonality excludes any other eigenvalue for a positive eigenfunction. A sign-changing first eigenfunction would have an absolute value that is again a minimizer, contradicting its strict interior positivity and continuity. This proves simplicity on connected $H$. If a real mode on $Q$ has zero $x$ derivative on $I$, then its difference with its reflection vanishes on $H$ by the zero Cauchy data on that disk. It therefore vanishes on the other hidden face too, so its restriction is a mode of $H$. Restriction is injective by continuation in $Q$. The zero-aperture-derivative subspace is consequently exactly the line of $U_0|_Q$.

**What survives the limit.** For each $i$ the normalized distinguished field $w=U_0/N$ is not identically zero on $K_i$ by continuation, and belongs to $\mathscr L_{d_i}$. If there were an independent member, subtract its projection onto $w$ on $K_i$. The remainder is nonzero there by continuation in the connected $D_{d_i}$. Normalize on that ball. It has some finite $H^1(D_{d_i})$ norm, giving the forbidden event for some $l$ at this fixed $i$. Thus $\mathscr L_{d_i}$ is one-dimensional. For every other $0<d\le d_*$ restrict to a smaller $d_i$ and use continuation again. We have proved
$$
                  \mathscr L_d=\mathbb R\,U_0|_{D_d}
                            \quad(0<d\le d_*) .                  \tag{32}
$$
The final jets are all parabolic, so this conclusion does not come from applying (11) to the limiting wall.

By §2 take a member with $\dim\mathcal E^+\ge2$, which exists by continuity of this final family with the exact nonzero $J$-even mode everywhere. Use this same member for all remaining assertions. Independent real modes have independent conormal traces on $\Sigma$, since zero trace and zero conormal on an open face imply vanishing by Cauchy uniqueness and continuation in $Q$. By (32) only the distinguished line can extend even locally through a whole exposed collar to a solution of the own zero-trace problem.

### 10. The actual pressure and return operators

For the rest of the proof the physical geometry is fixed. We give the functional details so that the aperture and exterior identifications use the full operators.

**Dirichlet normal traces.** We use the following elementary estimate on a bounded Lipschitz domain $D$. For $u\in H^1_0(D)$ with $\Delta u\in L^2(D)$, its weak outward normal derivative belongs to $L^2(\partial D)$ with norm bounded by
$$
                         C_D(\|u\|_{H^1}+\|\Delta u\|_2).          \tag{33}
$$
Here are details of one proof. Use smooth inner approximants with uniformly Lipschitz boundary graphs exhausting all compact subsets. For instance smooth the signed distance, positive inside, at scale $\varepsilon$ with mollifier supported in a ball of radius $\varepsilon$ and cut at level $2\varepsilon$. Near a smaller boundary chart the signed distance has directional derivative at least a positive constant almost everywhere in the chart's upward direction. Indeed at differentiability points its gradient is the inward direction perpendicular to a ball tangent at a nearest boundary point. The cone above every graph point with slope larger than the Lipschitz bound is interior and its opposite exterior, giving the bound by comparison with the tangent plane of the ball, from either side. This also follows from the one-sided distance inequalities for translations of the local epigraph in that cone. The smoothed level sets are regular graphs in the smaller charts, with these uniform slope bounds and converging heights. A fixed smooth vector field $b$ formed by partition of unity from the outward chart directions satisfies $b\cdot\nu\ge c>0$ on the inner approximants for small $\varepsilon$.

Solve Poisson with the given restricted load $\Delta u$ and zero boundary values on each approximant. The zero extensions converge in $H^1_0(D)$ by energy projection and compactly supported smooth approximation, since all compact subsets are eventually included. For each solution $u_j$ integrate the divergence of
$$
     2\operatorname{Re}\big[(b\cdot\nabla\overline{u_j})\nabla u_j\big]
                                 -b|\nabla u_j|^2 .
$$
The boundary flux is $(b\cdot\nu)|\partial_\nu u_j|^2$ and the volume integral is bounded by $C(\|\nabla u_j\|_2^2+\|\nabla u_j\|_2\|\Delta u\|_2)$ by cancellation of the second derivatives. Smooth loads followed by a limit suffice for these identities. For any smooth ambient test the limsup of its squared boundary norm on the approximants is bounded by a fixed multiple of that on $\partial D$, by graph convergence and the uniform slopes. Green's formula and the volume limit now give (33) by $L^2$ duality. The same estimate applies with cutoffs supported near Dirichlet boundary pieces away from other boundary conditions.

**Impedance and envelope.** On either $Q_\pm$ put
$$
        V_\pm=\{v\in H^1(Q_\pm):v=0\text{ in trace off }I\}.
$$
With $a\in L^2(I)$ the variational problem is
$$
  \int_{Q_\pm}(\nabla w\cdot\nabla\bar v-w\bar v)
                  -i\int_I w\bar v=\int_I a\bar v\qquad(v\in V_\pm).
                                                                    \tag{34}
$$
Adding twice the volume mass gives coercivity in real part. Volume compactness gives Fredholm index zero. The imaginary part for homogeneous input forces zero aperture trace, then the weak normal derivative is also zero there. Extending by zero across a smaller open subdisk gives a weak homogeneous Helmholtz solution, hence zero by continuation. Thus the inverse is bounded and the same proof allows additional $L^2$ volume loads. The trace at the disk is a restriction of the $H^{1/2}$ boundary trace vanishing on the other faces. The weak outward derivative there is $a+iw|_I$.

The map $T$ of the statement is bounded into $L^2(\Sigma)$ by (33) applied with a cutoff near $\bar\Sigma$ away from $\bar I$, using (34). It is compact. Indeed for a bounded input sequence take a subsequence Cauchy in volume $L^2$. The differences solve the homogeneous equation away from $I$ with zero Dirichlet data on the adjacent faces. Testing against the difference times a squared cutoff gives $H^1$ convergence near $\bar\Sigma$. A further cutoff and (33) give convergence of the conormals in $L^2(\Sigma)$. The same boundedness with a volume load holds for the estimate without the compactness assertion.

For the envelope total $Z[\mu]$ use the exterior problem on $E$ with zero wall data and incident $\mathcal H\mu$. The usual truncated exterior variational problem gives a unique $H^1_{\rm loc}$ total up to this Lipschitz boundary. To recall the argument, truncate by a large sphere of radius $R$ containing the bodies. The outgoing sphere Dirichlet-to-Neumann operator is diagonal on spherical harmonics of degree $l$ with entries $h_l^{(1)\prime}(R)/h_l^{(1)}(R)$, where $h_l^{(1)}$ is the outgoing spherical Hankel function. Their imaginary parts are strictly positive by the Wronskian, and at fixed positive $R$ the entries are $-(l+1)/R+O(1)$ by the ordinary fixed-argument large-order Bessel expansion. Hence the form with the negative sphere operator differs from a coercive form by compact volume and trace terms. The sphere load is the normal derivative of the incident wave minus this sphere operator on its trace. For the homogeneous problem the imaginary part and then continuation give uniqueness, so the equation is solvable. Continuing the scattered part by the outgoing spherical expansion gives the exterior solution. This argument also applies on either smooth own exterior. Applying (33) with a cutoff at the distant sphere gives the claimed $L^2$ pressure $\beta[\mu]$.

**Dense transfer range.** Suppose $\psi\in L^2(\Sigma)$ annihilates $T$. For a volume load $F\in L^2(Q_-)$ solve $(\Delta+1)v=F$ with zero impedance input and the other conditions of (34). The functional
$$
                         F\longmapsto\int_\Sigma\partial_n v\,\bar\psi
$$
is bounded by the cutoff estimate. Let $g\in L^2(Q_-)$ represent it by $\int_{Q_-} F\bar g$. The representation also holds with arbitrary input on $I$ since the difference in pressure pairs to zero. Test first with compactly supported smooth interior functions $v$ using their actual loads. Thus $g$ solves Helmholtz. Next take restrictions of smooth ambient functions supported in a ball crossing only the interior of $I$, with their actual loads and inputs. Their pressure vanishes on $\Sigma$, so the zero extension of $g$ solves the equation across that disk. It follows that $g=0$. Take now smooth functions near any compact patch of the open face $\Sigma$ with zero value and prescribed compactly supported smooth normal derivative there, obtained directly in normal coordinates. Their loads show that $\psi=0$. Thus $T$ has dense range. So does $T_S$ by restriction, since a target can first be extended by zero to $\Sigma$.

**The actual return.** On $I$ the input and output of either room are $\partial_{\nu_\pm}w_\pm-iw_\pm$ and $\partial_{\nu_\pm}w_\pm+iw_\pm$. Give the rooms inputs $a,-C_-a$, respectively in the minus and plus rooms. If $C_+C_-a=a$ the positive-room output is $-a$. Both values are then $(C_-a-a)/(2i)$, and both derivatives in direction $+e_x$ are $(C_-a+a)/2$ since the outward normals are opposite. Therefore the pieces glue into an $H^1_0(Q)$ Helmholtz mode. Traces agree and weak conormals cancel on the internal disk, with the complete exterior zero trace. Conversely a mode restricts to these solves, since it is smooth up to the genuine smooth wall of $Q$ near $\bar I$ and its input belongs to $L^2(I)$. This identifies the full complexified room eigenspace with the returning inputs. The independent pressure columns in §9 are therefore actual chamber returns. In particular the distinguished unscaled solution has $a_0=-iU_0|_I$ and $C_-a_0=-a_0$.

### 11. The unrestricted pressure equation

Let $\Sigma_d=\Sigma\cap\mathcal T_d$ be a whole exposed collar as in §3. Suppose $Ta=\beta[\mu]$ on this collar for a finite complex angular measure $\mu$ and an arbitrary $a\in L^2(I)$. Glue the true $w_-[a]$ and $Z[\mu]$ across it. The pieces have zero trace there, and the common-normal derivatives agree. Within the open own fluid every compactly supported test at the interface sees a smooth open face, where the conormals cancel. The edge is on the physical boundary and is missed by such interior tests. Both pieces have finite $H^1$ norm on the local sets, so the glued function is $H^1$ on $D_d$ by the trace equality. Its trace on the smooth own wall vanishes off the edge, hence almost everywhere. The real and imaginary parts therefore belong to $\mathscr L_d$. By (32) the field is a single complex multiple of $U_0$ on that tube.

Continuation into connected $Q_-$ and $E$ identifies both fields with the same multiple throughout their respective domains. In $E$ the difference of the incident waves with that multiplier is then entire and outgoing. An entire outgoing Helmholtz wave is zero, for its imaginary flux is zero by the ball Green identity, hence the outgoing far field vanishes and Rellich and continuation apply. An identically zero $\mathcal H\nu$ for a finite angular measure $\nu$ gives zero polynomial moments by differentiating at the origin, so $\nu=0$ by polynomial density on the sphere. Thus $\mu$ is that multiple of $\alpha$. On the aperture we likewise have $a$ the same multiple of $a_0$. Conversely $U_0$ gives the true sound-soft envelope field in $E$ for $\alpha$, by its zero trace on the two exposed faces and (14). There is no jump at $\Sigma$ since its negative-room restriction and exterior restriction there are parts of the same own-fluid field. This proves (3) on the whole collar.

**From a positive-area measurement to the collar.** The open $\Sigma$ is connected and real analytic. It is the continuation of the reflected upper graph, fold and lower graph beyond the outer circle. Only the bounding circle can lose analyticity, and the open face is unchanged in its connectivity by the paired maps. On this open face both conormals in (3) are real analytic in the face variables. We give the regularity argument to distinguish it from any assumption of analyticity up to the edge.

At any open face point flatten an analytic graph on the relevant side by a vertical shear after rotation. With $y\in\mathbb R^2$ now denoting local graph coordinates and $t>0$ vertical distance in the chart, the equation is $\operatorname{div}(C(y)\nabla u)=-u$ on a half-ball, with Dirichlet trace on the flat side. The absolute Jacobian of the shear is one. The matrix is uniformly elliptic and analytic with tangential derivative bounds $H^{j+1}j!$ on a smaller half-ball. The field is smooth up to the flat boundary by ordinary local Dirichlet regularity. Let $N_m(r)$ be the largest $L^2$ norm of $\nabla\partial_y^\gamma u$ on the concentric half-ball of radius $r$ over $|\gamma|=m$. For $0<r<r'<R\le1$ in this chart and $m\ge1$,
$$
 N_m(r)\le C_0\left[
    (r'-r)^{-1}N_{m-1}(r')+
          \sum_{j=1}^m\binom mj H^{j+1}j!\,N_{m-j}(r')\right].    \tag{35}
$$
Indeed differentiate the weak equation tangentially and keep the leading divergence term. Test with the differentiated field times a squared cutoff, possible since the tangential derivatives have zero trace there. Cauchy's inequality absorbs half the gradient energy and the flux commutators give the sum. The undifferentiated field of order $m$ is bounded in norm by $N_{m-1}$.

Set $r'=r+(R-r)/(m+1)$. Induction gives $N_m(r)\le C_1 B^m m!/(R-r)^m$. The preceding smaller orders cost at most $(1+1/m)^m\le e$ from the change of radius. Relative to the proposed bound, the first term costs at most $2e C_0/B$ and the sum at most $e C_0H\sum_{j\ge1}(H/B)^j$. Choose $B$ large and $C_1\ge N_0(R)$. The product rule now gives factorial bounds for the tangential derivatives of $C\nabla u$ on a smaller half-ball. Its last component has a vertical derivative equal to $-u$ minus the tangential divergence of the remaining components. Thus its vertical derivative has the corresponding bounds with one extra order. Use the one-dimensional trace bound in $t$ on an interior half-cylinder and then two additional tangential orders for Sobolev embedding in $y$. This gives factorial bounds on all tangential derivatives of the boundary flux in sup norm, absorbing fixed polynomial factors into the exponential constant. The unit conormal differs by a nonzero analytic surface factor. This proves the needed real analyticity on either side.

A real analytic function on a connected surface vanishing on a set of positive area is identically zero. Indeed in a chart rectangle with positive-measure zero set apply one-variable uniqueness along lines in one coordinate and then in the other, followed by continuation. Apply this to both components of the pressure difference in (3). Equality on $S$ implies equality on the entire open face and hence on a whole collar. The preceding argument proves (3).

This gives the asserted infinite cost in the complete inverse problem. In fact the pure pressure $\beta[\delta_e]|_S$ cannot belong to the range by (3), since the positive unit incident atom would force an opposite atom. The compact operator $T_S$ is injective by (3) with $\mu=0$ and has dense range by §10. For any complete singular system $T_S u_j=s_j v_j$ it follows that
$$
              \sum_j\frac{|\langle\beta[\delta_e]|_S,v_j\rangle|^2}
                                 {s_j^2}=\infty .                \tag{36}
$$
Otherwise the series of the corresponding input coefficients on the $u_j$ would give an exact input. More directly every approximating sequence of inputs must have norm tending to infinity, since any bounded subsequence admits a weakly convergent subsequence yielding an exact input. This says nothing about a uniform rate as the measurement patches or bodies vary.

**The complete incident line.** For any finite measure giving identical complex far fields on the two bodies, Rellich and continuation give equality of the two physical totals on $E$. Their common exterior total vanishes in trace on both exposed faces and is the envelope solution there by uniqueness. This argument uses only equality on $E$. In particular the own solution on $G_A$ has zero trace on the interior open $\Sigma$ by its regularity across that face. On $Q_-$ it has zero trace also on $\Gamma_-$ and its actual aperture impedance datum belongs to $L^2(I)$ by own-wall smoothness. Its pressure equals that of the envelope on $\Sigma$. Formula (3) therefore forces the incident line $\mathbb C\alpha$ with no prior symmetry on the competing measure. Conversely all its multiples give equality by the actual construction. In (2) the smooth correction is nonzero, already by the degree-zero moment. Thus the prescribed pure plane gives genuinely different far fields. This conclusion does not make a hidden-fluid identification for arbitrary matching systems.

### 12. Uniqueness of the positive cap with the exterior and negative data fixed

Consider a replacement as in the statement. Keep the same $E,Q_-,I$, exposed walls and negative annulus, so $T,C_-$ and every $\beta[\mu]$ are fixed. The replacement positive chamber has the same disk and a connected smooth cap $\widehat\Gamma_h$ with boundary $C_i$, in $x>0$ off the circle, smoothly attached to the negative annulus. The original positive chamber is one possible completion. At any nonzero incident measure for which the two equations hold, (3) already forces $(\mu,a)$ to be a nonzero multiple of $(\alpha,a_0)$. Normalize out this multiplier. The return relations of §10 give both the value $U_0|_I$ and the derivative $\partial_x U_0|_I=0$ on the disk for the new solution.

The actual expression for $U_0$ in this construction, the regular wave plus the standing measure on circles in $x=0$, defines an analytic Helmholtz field throughout **all** of $x>0$ and across every compact subdisk of $I$. This continuation follows from the placement and summability of its sources. By Cauchy uniqueness on a subdisk and connectedness the new positive solution equals that expression everywhere in its chamber. In particular the expression vanishes on the entire open new wall.

At $C_i$ put $t=r-R_i$. The fixed negative annulus and smooth continuation force the new wall on the inner side to be locally of the form $x=t\zeta(t,\phi)$ with $\zeta(0,\phi)=-1$. In this sector (31) defines the smooth desingularized expression on the whole chart with value $N C_{R_i}(1-\zeta^2)$ at zero and nonzero $\zeta$ derivative at $-1$. Thus its unique root gives equality of the two caps on an open collar. At every interior point of the old cap the defining field has nonzero gradient by the regular level and signed root constructions. Its local zero set there is a single smooth surface. Therefore the intersection of the two open caps is relatively open in each by local equality of embedded surfaces of the same dimension. It is relatively closed in each by compactness of their closures, whose only boundary is on $C_i$. Connectedness of both gives equality of the entire caps. The chambers take the same side at the aperture, so they coincide as well.

This proves the fixed-data cap assertion and completes the theorem. The rank of the actual returning subspace and the dimension of the physically attainable incident line are different on the same body. A nonzero pure-wave match in a different geometry is not excluded by this construction.

For an arbitrary preassigned $k>0$ and unit direction $d$, choose an orthogonal $P$ with $Pe=d$ and put $\widetilde A=k^{-1}PA$, similarly for $B$. Use the field $\widetilde U(X)=U(kP^\top X)$ and the pushed-forward incident measure $P_\#\mu$. Then the equation is $(\Delta+k^2)\widetilde U=0$ and the pure plane is exactly $e^{ikd\cdot X}$. The outgoing asymptotic gives $\widetilde F(\omega)=k^{-1}F(P^\top\omega)$. The low spherical polynomial space is invariant under $P$, and the cap is transported with it. With impedance $\partial_\nu-ik$, both the pressure and input scale by $k$ after composition, so (3) is preserved in these transported conventions.


Use AGENTS.md to verify the above proof for the statement.