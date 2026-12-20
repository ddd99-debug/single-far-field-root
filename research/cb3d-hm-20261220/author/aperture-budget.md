# Budget of the two actual aperture traces from exterior pressure alone

HM author theorem. This applies to the graph closures of aperture-cone.md. Unlike a budget selected in advance of the experiment, the constants here cover **every** matching graph under the given upper height, without any lower thickness, slope or curvature bound. They give a quantitative test even when no uniform $L^2$ estimate at the lip has been proved. Use arbitrary $k>0$ and $x$ in physical length units.

## 1. Known quantities

Keep $\Sigma,\Gamma_-,I,Q_-$ fixed. Permit an arbitrary smooth returning graph with $0<f(u)\le H_0$ over $I$, with the same exterior envelope and the same chamber decomposition. Use $S,B,L$ from aperture-cone.md, and any one real projection of the prescribed $\beta$, or the full complex $\beta$. Use the same projection on $w,g,h$. Let
$$
 \mathcal Q=\overline{Q_-}\cup([0,H_0]\times\bar I),\quad
 V=|\mathcal Q|,\quad D=L+H_0,\quad
 H_1=\sqrt{(H_0 S-B)/2},\qquad
 H_2=D H_1/\pi .
$$
Failure of strict positivity in the radicand already excludes the physical return. By the integrated momentum with weight $H_0-x$ on the entire room,
$$
         \|w_x\|_2\le H_1,\qquad \|w\|_2\le H_2,                   \tag{B1}
$$
the latter by interval Poincaré on the zero extension in each vertical line. Here $n_x\ge0$ on all remaining faces and the room energy is zero after subtraction of the mass term. Also $\|g\|_2\le\sqrt L H_1$ by the same vertical line calculation as in (A3).

Use the Newton kernel $N(X)=1/(4\pi |X|)$ and the plane Poisson density
$$
              P_t(u)=t/(2\pi(t^2+|u|^2)^{3/2}),\qquad t>0.
$$
For a finite measure $m$ giving zero mass to the plane let $\mathcal P m$ denote integration against $P_{|x|}(u-v)$ at sources $(x,v)$. Let $q$ denote the complete outward conormal of $w$ on the room wall, equal to $\beta$ on $\Sigma$. The known function
$$
                  h_\Sigma=-\tfrac12\mathcal P(\beta\,dS_\Sigma)
$$
is defined on the whole plane. Extend $h,g$ by zero off $I$.

## 2. Absolute values from the actual mode

On all of $\mathbb R^3$,
$$
        (\Delta+k^2)|\widetilde w|\ge |q|\,dS_{\partial Q}.        \tag{B2}
$$
Indeed in the interior take the convex regularization $\sqrt{|w|^2+\epsilon^2}-\epsilon$. Its image is bounded below by $-k^2\epsilon$, by the equation. Extended by zero it has value and normal derivative zero at a smooth zero face. Passing to the limit yields a positive distribution for the left side, including at the edges by the same calculation on the whole bounded room. To recover the indicated part on each open face, the inward expansion is $w=t(-q)+O(t^2)$ at inward distance $t$, uniformly on compact subpatches. Test the positive distribution against a nonnegative function times a smooth layer cutoff equal to one on the face and narrowing to it. The second normal derivative of the cutoff paired with $t|q|$ gives $|q|$ since $\int_0^\infty t\chi''(t)\,dt=\chi(0)$. The first-derivative, mass and $O(t^2)$ terms vanish. This proves (B2) on all open faces, and positivity allows ignoring the edges.

The positive measure on the left has total mass $k^2\|w\|_1$. Convolving with the Newton kernel gives, with all functions taken in their continuous representatives,
$$
       \int_{\partial Q}|q|\le k^2\|w\|_1,\qquad
       N*(|q|dS)+|\widetilde w|\le k^2 N*|\widetilde w|.            \tag{B3}
$$
For this inequality the right side and the indicated left side are continuous by compactness, bounded densities and the local area bound on each fixed Lipschitz room. Thus the distribution inequality implies it at every point. No area constant occurs in (B3).

The actual signed equation is
$$
             -\Delta\widetilde w=k^2\widetilde w+q\,dS .
$$
It follows that
$$
             h=\tfrac12 \mathcal P\big(\operatorname{sgn}(x)
                              [k^2\widetilde w+q\,dS]\big).          \tag{B4}
$$

In fact differentiate the Newton representation at $x=0$ off the finitely many joining curves. The volume kernel is locally integrable, and the compact wall stays away at each such evaluation point. The right hand side is in $L^1$ by the unit mass of $P_t$. The Poisson kernel also satisfies
$$
 \int_{\mathbb R^2} \frac{P_t(u-v)}{4\pi|y-u|}\,du=N((t,v)-(0,y)).
$$
For instance the right side is the harmonic extension of the indicated trace. Directly integrate $P_s$ from $s=0$ to infinity to get twice the planar Newton kernel, and use $P_s*P_t=P_{s+t}$ from the horizontal Fourier transform $e^{-t|\xi|}$.

Consequently all of the following simultaneous tests hold with $\mathcal N l(y)=\int_{\mathbb R^2} l(u)/(4\pi|y-u|)\,du$:
$$
 \begin{split}
   \|h\|_1 &\le k^2\sqrt V\,H_2,\\
   \|h-h_\Sigma\|_1
             &\le k^2\sqrt V\,H_2-\tfrac12\|\beta\|_{L^1(\Sigma)},\\
   \mathcal N|h-h_\Sigma|(y)+\tfrac12 |g(y)|
          +\tfrac12 N*(|\beta|dS_\Sigma)(0,y)
             &\le k^2 H_2\left(\int_{\mathcal Q}N((0,y)-Y)^2\,dY\right)^{1/2},\\
   \mathcal N|h|(y)+\tfrac12|g(y)|
             &\le C_0,\qquad
        C_0=k^2 H_2\sqrt{\frac{(3V/(4\pi))^{1/3}}{4\pi}} .         \tag{B5}
 \end{split}
$$
For the shifted bounds delete exactly the known wall source in (B4) before taking absolute values. For the last bound use the unshifted source and maximize the integral of a radially decreasing function by the equal-volume ball. The aperture functions are zero off $I$, whereas $h_\Sigma$ must be retained there. These estimates also apply to $|g|$ in the representative given by the physical field. 

## 3. Full tests with no adjustable budget

For every compact $J_0\subset\bar I$,
$$
                    \int_{J_0}|h|\le C_0\operatorname{cap}_N(J_0).
                                                                    \tag{B6}
$$
Here capacity is three-dimensional. For the restriction $\mu=|h|{\bf1}_{J_0}\,du$ on the plane, the energy $\int|\nabla(N*\mu)|^2=\int(N*\mu)d\mu\le C_0\mu(J_0)$ by (B5). The identity follows by smoothing or the energy formula for the Newton kernel, which here also follows by testing the potential equation with the potential on large balls and letting the boundary term tend to zero. For smoothings one may use radial positive mollifiers: the Newton averages are bounded above by $N$ and converge off the diagonal, so finite energy suffices. Pair a capacity test against $\mu$ and use Cauchy–Schwarz in energy to obtain (B6).

For the complex total and the $L^2$ pairings of ports.md, any actual solution of both equations must therefore satisfy
$$
 |\langle\beta,\psi\rangle|
 \le \min(k^2\sqrt V H_2,\ C_0\operatorname{cap}_N(\bar I))
                    \,\|T^*\psi\|_\infty
       +\sqrt L H_1\|T^*\psi\|_2 .                                \tag{B7}
$$
This follows from $a=h-i g$. Use any test with finite right hand side, or allow an infinite bound. The $L^\infty$ factor is deliberate and cannot be silently changed to $L^2$. The local version (B6) allows integrating the capacities of superlevel sets by layer cake, taking suprema over compact subsets. The shifted bound of (B5) instead tests the known subtraction $\beta-T(h_\Sigma|_I)$. One subtracts from its available $L^1(I)$ budget the additional $\int_{\mathbb R^2\setminus I}|h_\Sigma|$.

For the annular geometry put $K=\bar A\cap\bar B$ and let $U_K[p_q]$ be the total on its true Dirichlet exterior for a mirror-even spherical superposition as in k-reentry.md. Bilinear testing gives the separate real-projection version
$$
  \left|\int_\Sigma \beta_\eta U_K[p_q]\right|
       \le C_{0,\eta}\operatorname{cap}_N(\bar I)
                            \sup_I|U_K[p_q]|,\qquad
        \beta_\eta=\Re(\eta\beta).                                  \tag{B8}
$$
Indeed reflect the negative chamber mode evenly across $I$ and extend by zero in $E$. Its trace is zero on $K$. Its source for $-\Delta-k^2$ is $\beta_\eta$ and its reflection on the two exposed faces and $2h_\eta$ on $I$. Testing against the Helmholtz solution with zero trace on $K$ gives $\int_\Sigma\beta_\eta U_K[p_q]=-\int_I h_\eta U_K[p_q]$ by the compact support of the mode. In this use it is the mode and its loads that are projected. No real projection of a far field is presumed outgoing.

For the complex total the even field equal to $Z$ on $E$ and to this reflected negative solution on the two sides has the single load $2h$ on $I$ against the true $K$ background. Reciprocity for an outgoing Green solution with a test plane from direction $-\omega$ gives in the FF4 convention
$$
 |F_O(\omega)-F_K(\omega)|
       \le 2 C_0\operatorname{cap}_N(\bar I)
                        \sup_{X\in I}|U_K(X;-\omega)|.            \tag{B9}
$$
To see the sign, integrate bilinear Green between the outgoing difference and the test total. The incoming plane term gives the FF4 amplitude of the outgoing difference, and the two outgoing terms have zero limiting Wronskian. Both Dirichlet traces vanish at $K$. Thus the amplitude equals $\int_I 2 h U_K(\cdot;-\omega)$. The bound uses absolute values. This is one physical illumination and ancillary tests computed on the intersection, not extra illuminations of the unknown obstacle. The supremum is finite on this Lipschitz exterior, for example by subharmonicity of the squared harmonic lift through zero on a Dirichlet wall and the local energy bound.
