# A fixed smooth cross-section and the complete grazing primitive in an infinite tube

HM author proof. This gives the limiting arrow needed for (O4) with a general cross-section. It retains a forced three-dimensional radiation problem on the negative end and derives a growth bound on the positive end from the real finite caps. The order $1/3$ at the *limiting* lower edge needs a separate argument. Energy of the vertical derivatives on the approximants need not be uniformly bounded.

## 1. Statement

Fix a bounded smooth planar disk $D\subset\mathbb R^2$, without any shape or symmetry assumptions. Use $X=(x,u)$. Write $s$ for outward signed distance in the plane from $\partial D$, negative in $D$. In a tubular collar write $\xi$ for arc length on $\partial D$. The planar metric is
$$
                  ds^2+m(s,\xi)^2d\xi^2,\qquad
                    m=1+\kappa(\xi)s
 \tag{T60}
$$
with the corresponding sign convention. We allow the actual disk $D_j=D$ throughout. The proof also allows smooth planar disks satisfying
$$
             D_{-\delta_j}\subset D_j\subset D_{+\delta_j},
$$
where $D_{-\delta}$ consists of points inside $D$ at distance greater than $\delta$ from its boundary and $D_{+\delta}$ contains $D$ and its outer collar of width $\delta$. Take $\delta_j\downarrow0$, $H_j\to+\infty$, and finite smooth real heights on $\bar D_j$ satisfying
$$
 \begin{split}
  f_j=0,\quad\partial_{n_j}f_j=1&\quad\text{on }\partial D_j,\\
  f_j\ge H_j&\quad\text{on }D_{-\delta_j},\\
  f_j\ge-\delta_j&\quad\text{everywhere in }D_j .
 \end{split}                                                     \tag{T61}
$$
Here $n_j$ is the actual planar outer normal. No common upper bound on $f_j$, on its slopes or on the curvature of a varying contour is imposed. Extend the height by zero outside $D_j$ to get $h_j$.

Take real $k_j\to k>0$, real horizontal unit $d'_j\to d'$. On $L_j=\{x<h_j(u)\}$ use the unique real-frequency mixed total $U_j$ with zero graph trace on $D_j$, homogeneous Neumann condition on $x=0$ outside $\bar D_j$, and negative end $e^{ik_jd'_j\cdot u}$ plus the three-dimensional outgoing wave on even reflection. The condition (O4) of oblique.md implies that the true $V_j=\partial_x U_j$ is a local energy solution through the edge of
$$
 (\Delta+k_j^2)V_j=0,\quad V_j|_{x=0,\,u\notin\bar D_j}=0,\quad
 J_j\partial_\nu V_j=\operatorname{div}_u(\nabla f_j\, V_j|_{f_j}),
                 \qquad J_j=\sqrt{1+|\nabla f_j|^2}.             \tag{T62}
$$
Use the weak divergence pairing by extending the trace by zero across the rim. Indeed the outgoing primitive from (O4) has trace $-e^{ik_jd'_j\cdot u}$ and is Neumann on the free plane. Adding this plane gives the unique mixed total. Its vertical derivative is unchanged, so it is exactly the original energy vector. In what follows this implication is sufficient.

**Theorem.** If (T62) holds for those actual derivatives, there is a subsequence limiting on
$$
        L_\infty=\{x<0\}\cup\{u\in D\},\quad
        S=\{x>0,\ u\in\partial D\},\quad
        N=\{x=0,\ u\notin\bar D\}
$$
to a local energy solution $U$ through the rim such that
$$
 \begin{array}{c}
   (\Delta+k^2)U=0,\qquad U|_S=0,\qquad U_x|_N=0,\\
   U=e^{ikd'\cdot u}+W\quad \text{on the lower end,}\\
   W\ \text{even outgoing there},\qquad
   \|U(x,\cdot)\|_{L^2(D)}\le C(1+x)^2\quad(x\ge1).
 \end{array}                                                     \tag{T63}
$$
Here $W=U-e^{ikd'\cdot u}$ on the entire tube domain. Moreover
$$
   V=U_x\in H^1_{\rm loc}(\overline{L_\infty}),\quad
   V|_{S\cup N}=0,\quad (\Delta+k^2)V=0 ,
              \qquad V\ \text{odd outgoing at the lower end}.  \tag{T64}
$$
The notation in (T64) includes finite $H^1$ energy up to all faces and the reentrant rim on every bounded truncation. In the upper cylinder all closed Dirichlet modes of both $U$ and $V$ decay. At a transverse threshold $U$ can have an affine component and $V$ only a constant one. All statements concern the same limit, including the exact unit coefficient in (T63).

## 2. Compactness with no bound on the roofs

We include details to specify the uniformity when $D$ is not circular. Each finite mixed problem is well posed by truncating the lower end at a hemisphere and retaining the **entire finite cap**. The reflected even outgoing sphere operator has coefficients $k_j h_l^{(1)\prime}(k_jB)/h_l^{(1)}(k_jB)=-(l+1)/B+O(1)$ at radius $B$. The form is coercive up to compact terms and injective by the imaginary flux, Rellich and continuation. The plane provides the usual smooth inhomogeneous sphere load.

Choose a fixed $B$ very large compared to the whole planar footprint and one. For all large $j$ the negative end outside $B/2$ is free, with homogeneous Neumann data on the exterior plane. Normalize by
$$
  n_j=\max(1,\|U_j\|_{L^2(\mathcal B_j)}),\quad v_j=U_j/n_j,
 \qquad
 \mathcal B_j=L_j\cap\big(\{x<0,\,|X|<B\}\cup\{0<x<2\}\big).
$$
A free annulus strictly between $B/2$ and $B$ has uniform interior estimates after even reflection of the negative portion. Cut off the reflected scattered part to zero inside the annulus and one beyond. It is the negative free outgoing convolution of its compact Helmholtz residual by entire outgoing uniqueness. This gives bounds with fixed derivatives through the sphere and convergence of the lower outgoing expressions along subsequences. At no point is the artificial reflected upper half of this representation substituted for an actual upper chamber.

Testing with a squared cutoff times $v_j$ bounds the local $H^1$ norm on the lower hemisphere truncation and the first unit of the positive tube. The cutoffs transition in the controlled lower annulus and at $1<x<2$ above. There is no graph term because the trace vanishes. Choose a regular height $a_j\in(1/4,3/4)$ of $f_j$ with
$$
                \int_{f_j>a_j}(|v_j|^2+|\nabla v_j|^2)(a_j,u)\,du\le C
$$
by Fubini and Sard. On $Q_j=\{a_j<x<f_j(u)\}$ put $v=v_j$, $a=a_j$, $w=1+x-a$. The following shifted version of (A1) of aperture-cone.md is the height-independent estimate:
$$
 \int_{f_j>a}\big(|v_x-v|^2+k_j^2|v|^2-|\nabla_u v|^2\big)(a,u)\,du
   =\int_{\mathrm{roof}(Q_j)}w^{-2}\nu_x|\partial_\nu v|^2\,dS
                 +4\int_{Q_j} w^{-3}|v_x-v/w|^2 .               \tag{T65}
$$
Indeed the flux of the divergence-free current $2\Re(\bar v_x\nabla v)-e_x(|\nabla v|^2-k_j^2|v|^2)$ at the graph equals $\nu_x|\partial_\nu v|^2$. Integrate its divergence after multiplying by $w^{-2}$. With $M=\int_{x=a}|v|^2$ and $R_a=\Re\int_{x=a}v_x\bar v$ on the cut, Green's formula gives
$$
       \int_{Q_j}w^{-3}(|\nabla v|^2-k_j^2|v|^2)
         =-R_a-\tfrac32 M+6\int_{Q_j}w^{-5}|v|^2 .
$$
Substitution and one vertical integration of the cross term give (T65). All is on finitely high domains with regular cuts, smooth open roof and $\nu_x>0$. In particular no sign of a complex velocity is assumed.

The left side is bounded above, hence after zero extension above the graph
$$
     \int_a^\infty\int_{\mathbb R^2}w^{-1}|\partial_x(v/w)|^2\,du\,dx\le C .
$$
Integrate vertically from $a$ to $x$ and use $\int_a^x w\,dx'\le w(x)^2/2$. This gives $\|v_j(x,\cdot)\|_2\le C(1+x)^2$ for $x\ge1$, with no roof-dependent constant. Local Caccioppoli now bounds $H^1$ on every bounded truncation.

Zero extend separately inside the two open half-spaces through missing parts of the actual fluid. These extensions preserve the local energy estimates since the intervening interior faces are Dirichlet. In particular we do not extend by zero through a free-plane region lying under a larger footprint. By compactness on fixed bounded truncations of the two halves there is weak $H^1$ and strong volume $L^2$ convergence. The upper limit is zero outside the closed cylinder, giving zero trace on $S$. The lower half-space is exhausted, as are all compact subsets through the open aperture, so the pieces glue there and define a solution on $L_\infty$. On $N$ use local even reflection. The weak equation holds up to the rim by first testing away from it, then applying logarithmic cutoffs of squared gradient cost $O(1/|\log\epsilon|)$ between distances $\epsilon^2$ and $\epsilon$ to bounded energy tests and truncating general tests. For the tests the zero trace on $S$ is retained. There is no missing mass in $\mathcal B_j$ by strong convergence of the two extensions.

If $n_j\to\infty$ along a subsequence the limiting field has normalized mass one and is outgoing with no incident term on the lower end. Yet on each finite domain
$$
          \Im\int_{x<0,\ |X|=B}\partial_{|X|}v_j\,\bar v_j\,dS=0
$$
by testing on the entire truncated problem. This passes by the end convergence. The outgoing limiting lower field has zero radiated power, hence vanishes by even reflection, Rellich and continuation in $L_\infty$. This contradicts mass one. Thus $n_j$ stay bounded. Take the limits now with the actual coefficient one. This proves (T63), including its slice bound by weak traces on each fixed cut. It imposes no outgoing condition in any propagating upper mode.

## 3. A normal ray at a selected point of each original smooth rim

We will need the following consequence of (T62). For every fixed $j$ and **every** $P\in\partial D_j$,
$$
          \int_0^{s_0}|U_j(0,P+s'n_j(P))|^2\,\frac{ds'}{(s')^3}
                           <\infty                                \tag{T66}
$$
for some small $s_0>0$ which can depend on the graph. This applies in particular at a point selected by a support comparison. The following local argument is the normal-coordinate version of (4) of rooms-oblique-rough.md.

Use the actual signed distance $s'$ and arc length $\eta$ on $\partial D_j$ in a smooth tubular chart. They have metric (T60) with the individual curvature. Flatten by $w=x-h_j(s',\eta)$. The trace partition is fixed at $s'=0$. The volume coefficient matrix is elliptic and all fixed $\eta$ derivatives are bounded in $L^\infty$ on this chart, despite the step in the $s'$ derivative at zero. The graph pairing of (T62) uses a first-order planar divergence with smooth coefficients up to the rim on the graph side. Include the planar area factor in these coefficients and extend smoothly. The trace of the energy vector $V_j$ is locally in $H^{1/2}$ on this whole trace plane, zero for $s'>0$.

In these coordinates all fixed $\eta$ derivatives of the flattened $V_j$ are locally $H^1$ through the rim. To see this test the tangential difference equation with the difference quotient times a squared local cutoff. The real part of the divergence drift against the same localized quotient reduces by integration by parts on the whole trace plane to terms with a derivative on the coefficients or cutoff. This identity follows for $H^{1/2}$ traces by smooth approximation and the full duality pairing. Its absolute cost is at most a constant times the boundary integral of $\chi|v|^2$ for a nonnegative cutoff $\chi$ and quotient $v$. By vertical integration the latter is bounded by $C(\|v\|_2^2+\|v\|_2\|\chi\nabla v\|_2)$. Differenced coefficients against known traces are bounded in $H^{-1/2}$ by their old $H^{1/2}$ bounds, and pair against the localized test using its volume $H^1$ norm. The volume coefficient commutators have the same type of estimate. Since the $L^2$ norm of the quotient is controlled by the previous $H^1$ bound, ellipticity gives the next local $H^1$ derivative after absorption. Iterate with nested cutoffs. The flattened total $U_j$ has the corresponding derivatives by vertical integration of $V_j$ from a lower interior level.

In physical coordinates $(U_j)_{xx},(U_j)_{s'x}$ are controlled by the estimates on $V_j$. The metric formula for $\Delta_u$ gives $(U_j)_{s's'}$ from the equation, since the physical $\eta$ derivative is $\partial_\eta-(h_j)_\eta\partial_w$ in flattened variables and $(U_j)_w=V_j$. All these physical derivatives pulled back to the chart are locally $L^2$ up to the rim with their fixed flattened $\eta$ derivatives. Sobolev embedding in $\eta$ with values in meridian $L^2$ gives $H^2$ in the physical $(s',x)$ meridian at **each** marked point. The identities agree with the actual derivatives in the interior by smoothness. This also gives continuity through the corner on each individual graph, uniformly on its compact arcs by the meridian embeddings.

On a meridian circle of radius $\rho$ at that point, the gradient pair $G=((U_j)_{s'},(U_j)_x)$ has second component zero at the free-plane end of the fluid arc, and $G_1+(f_j)_{s'}G_2=0$ at the graph end. For almost every small radius, integration along that arc bounds $\int |G|^2\,d\vartheta$ by $C\int|\partial_\vartheta G|^2\,d\vartheta$. Indeed the two endpoint conditions control the constant pair, since $(f_j)_{s'}$ is bounded for this chart. Integrate in $d\rho/\rho$ and use the meridian $H^2$ norm. The value of $U_j$ at the plane end is bounded in square by $C\rho^2\int |G|^2\,d\vartheta$ since its graph value is zero. This proves (T66). No estimate uniform in $j$ was used.

## 4. The limiting corner expansion without a rotation symmetry

Near a compact arc of the fixed limiting rim put
$$
               s=\rho\cos\vartheta,\qquad x=-\rho\sin\vartheta,
                   \qquad 0<\vartheta<3\pi/2 .
$$
The exact lower corner is a product in these coordinates with $\xi$ from (T60). We prove
$$
         U=A(\xi)\rho^{1/3}\cos(\vartheta/3)+O(\rho),
                          \quad A\in C^\infty(\partial D;\mathbb C).
 \tag{T67}
$$
If $A$ vanishes identically, $U_x$ is locally $H^1$ through the rim.

In this collar all fixed $\xi$ derivatives of $U$ are locally $H^1$ up to the edge. In the weak equation take arc-length difference quotients with nested cutoffs. The zero side trace is preserved, the free-plane condition is natural and the metric coefficients are smooth through the rim. The commutator estimate here uses just volume terms bounded by the previous $H^1$ norms times the localized test norm. Testing with the quotient times a squared cutoff and using ellipticity proves the assertion by induction. No global rotational generator is used.

Let $w=\sqrt m\,U$. The meridian equation is exactly
$$
   (\partial_s^2+\partial_x^2)w
    =-\left(k^2+\frac{\kappa^2}{4m^2}\right)w
      -m^{-1/2}\partial_\xi(m^{-1}\partial_\xi U).
 \tag{T68}
$$
Indeed $\Delta_u=m^{-1}\partial_s(m\partial_s)+
m^{-1}\partial_\xi(m^{-1}\partial_\xi)$ and $m_s=\kappa,\ m_{ss}=0$. Thus there is no remaining first normal derivative in the strip load. Use the Neumann condition at $\vartheta=0$ and Dirichlet at $3\pi/2$.

Multiply $w$ by a smooth radial cutoff in $\rho$ equal to one near zero and put $t=\log\rho$. On the strip $(t,\vartheta)\in\mathbb R\times(0,3\pi/2)$ the cut-off solution is in unweighted $H^1$ with all fixed arc-length derivatives, uniformly for $\xi$ on a smaller arc. For the gradient use the polar energy identity and one-dimensional Sobolev embedding in $\xi$. For the mass use Poincaré in $\vartheta$ from the zero side. The same argument applies to all required $\xi$ derivatives of $U$. The strip Laplacian has right side $e^{2t}$ times the load in (T68) with cutoff, plus terms on a compact annulus. Hence this right side multiplied by $e^{-b t}$ belongs to strip $L^2$ for $b=5/4$, with all the same fixed arc derivatives.

For detail, solve the strip equation with particular solution $e^{bt}$ times an $H^2$ function by Fourier transform in $t$ and separated modes $\cos(\mu_l\vartheta)$, $\mu_l=(2l+1)/3$, $l\ge0$. The inverse denominators $[(b+i\zeta)^2-\mu_l^2]^{-1}$ are bounded by $C/(1+\zeta^2+\mu_l^2)$. The homogeneous difference can have no negative exponent by unweighted integrability at $-\infty$, and no positive exponent greater than $b$ by weighted integrability at $+\infty$. This leaves precisely
$$
                A(\xi)\rho^{1/3}\cos(\vartheta/3)+C(\xi)s .
$$
The coefficients are smooth by the same estimates and projection on a fixed strip rectangle. The remainder is uniformly $O(\rho^b)$ by the strip Sobolev embedding. It is meridian $H^2$ near the vertex since two physical derivatives cost at most $\rho^{-2}$, the area factor is $\rho^2\,dt\,d\vartheta$ and $b>1$. This holds with each fixed arc derivative. The degree-one term is linear in $s$. Multiplication back by $m^{-1/2}$ proves (T67), with the claimed regularity when $A\equiv0$. This derivation uses the entire variable-curvature metric and the actual field.

## 5. Actual values converge up to moving faces

We record the needed uniform convergence in the following form. If $P_j\in\overline{L_j}$, $P_j\to P$ in a fixed bounded set, then $P\in\bar L_\infty$ and
$$
                            U_j(P_j)\longrightarrow U(P) .
 \tag{T69}
$$
In the interior and at the open exterior plane this follows by interior convergence and reflection. For the side and the lower rim we give a uniform local estimate.

Let $Z_j=|U_j|$. On the true domain
$$
         \int\nabla Z_j\cdot\nabla\phi\le K^2\int Z_j\phi
                    \quad(\phi\ge0),\qquad K\ge\sup k_j
$$
for compactly supported tests up to the boundary. Test by $\phi U_j/(|U_j|^2+\epsilon^2)^{1/2}$, take real parts, discard the nonnegative gradient quadratic of the regularized modulus and let $\epsilon\downarrow0$. This test has zero graph trace. The standard local iteration here uses a Sobolev bound independent of the actual boundary. Every function tested for that bound contains a factor vanishing on the graph. Apply the $H^1\to L^6$ inequality to its two separate half-space zero extensions and sum.

Specifically test the modulus inequality by $\chi^2 Z_j \min(Z_j,M)^{p-2}$ for $p\ge2$ and a cutoff on concentric balls of radii $a<b\le2$ with gradient at most $C/(b-a)$. The functions may first be boundedly truncated and approximated in energy. Absorption of the cutoff term and Sobolev on $\chi Z_j\min(Z_j,M)^{p/2-1}$ give after $M\to\infty$
$$
   \|Z_j\|_{3p,B_a\cap L_j}
    \le [C p^2(1+K^2+(b-a)^{-2})]^{1/p}
                                         \|Z_j\|_{p,B_b\cap L_j}.
$$
For the derivative estimate the derivative of $z\min(z,M)^{p-2}$ dominates $\min(z,M)^{p-2}$ and the square of the derivative of $z\min(z,M)^{p/2-1}$ is at most $p^2\min(z,M)^{p-2}$. Iterate $p=2\cdot3^n$ over radii decreasing from $2d$ to $d$ with gaps $2^{-n-1}d$. Since $\sum_n 2/p=3/2$ this proves
$$
     \sup_{B_d\cap L_j}|U_j|\le C d^{-3/2}\|U_j\|_{L^2(B_{2d}\cap L_j)}
                                      \quad (0<d\le1).
 \tag{T70}
$$
For a point of the limiting side or rim the two separate limiting extensions are continuous with value zero there, by (T67) and open-side regularity. Take a small ball at that point. Strong volume convergence on the halves and (T70) bound the limiting supremum on a smaller ball by a constant times the supremum of the limiting extensions on twice the ball. Let the radius decrease. This proves (T69), using continuity of each actual solution through its own rim from §3.

## 6. The nonlinear comparison at the limiting rim

Assume $A$ in (T67) is nonzero somewhere. Choose $|\sigma|=1$, $a_0>0$ and a centered arc-length chart with $\Re(\sigma A)\ge2a_0$ on $|\xi|\le3a$, for some small fixed $a>0$. For $0<h\ll a$ take
$$
                    |s|\le h,\quad |x|\le h,\quad |\xi|\le a .
$$
The limiting real projection $w=\Re(\sigma U)$ on the fluid closure satisfies
$$
 \begin{array}{ll}
 w\ge -C h &\text{throughout the box},\\
 w\ge c_0 h^{-2/3}s-C h & (s\ge0),\\
 w\ge c_0 h^{1/3}-C h & (s=h\text{ or }x=-h).
 \end{array}                                                     \tag{T71}
$$
In fact $\cos(\vartheta/3)$ is nonnegative everywhere, bounded below by a positive constant for $s\ge0$ in the fluid and for $x=-h$ on this box. Also $\rho^{1/3}\ge h^{-2/3}s$ if $0\le s\le h$. This gives (T71) with constants independent of small $h$.

Use
$$
     B=c_1 h^{-2/3}s+
          P h\left(4s^2/h^2-x^2/h^2-\xi^2/a^2\right),
               \qquad 0<c_1<c_0/2,\quad P>C+1 .
 \tag{T72}
$$
The physical Laplacian has the form in (T68) before conjugation. Consequently
$$
      \Delta B=\frac{6P}{h}
                  +O\big(h^{-2/3}+P+P h/a^2+P h/a\big)
$$
in the box. The curvature can have either sign. The leading term makes this larger than a uniform bound on $|\Delta U_j|$ for small $h$ by (T70) and §2. The function $B$ has zero $x$ derivative on $x=0$.

First consider $D_j=D$. On every true graph patch in this box $s\le0$, so $B\le0$ by $c_1 h^{-2/3}>4P$. On all artificial cuts inside the limiting closure, $w>B$ with a strict margin as follows.

* On $s=-h$ the negative linear term dominates both the quadratic and the cost $Ch$. On $x=h$ only $s\le0$ occurs and $-P h$ pays for $Ch$. On angular cuts at $s\le0$ the angular term does the same.
* On the angular cuts at $s>0$, the second inequality in (T71) pays the positive terms in (T72) since $(c_0-c_1)h^{-2/3}>4P$. The angular term pays $Ch$. On the right and bottom cuts use the third inequality of (T71) since $B\le c_1h^{1/3}+4Ph$.

Fix one such small $h$. By (T69) and compactness these strict cut inequalities persist for $w_j=\Re(\sigma U_j)$ on all actual cuts for large $j$. The function $w_j-B$ is strictly superharmonic in the actual fluid. The comparison follows by the minimum principle on each component, reflecting through the free plane for the zero Neumann condition. No regularity at intersections of artificial cuts is needed since the functions are continuous on the actual closure. Therefore
$$
                  w_j(0,s,\xi=0)\ge c_1 h^{-2/3}s
                                  \qquad (0<s<h).
$$
This contradicts (T66). In particular, a nonzero limiting coefficient was not simply identified with the leading coefficient of a different wedge on an approximant.

### A moving, possibly corrugated contour

For the more general $D_j$ in §1, first fix the strict margins and constants of (T72). Then fix a small $\lambda_0>0$ with
$$
                  2c_1 h^{-2/3}\lambda_0<P h/a^2 .
$$
Maximize $s-\lambda_0\xi^2$ over the part of $\bar D_j$ with $|s|\le h$, $|\xi|\le2a$. Its maximum is at least $-\delta_j$ by inner inclusion. For all sufficiently large $j$ it is attained on the true boundary at some $P_j^*$ with coordinates $(s_j,\xi_j)$, $|s_j|\le\delta_j$, $|\xi_j|\le(2\delta_j/\lambda_0)^{1/2}$. The maximizing function has no interior critical point in the chart. Set
$$
           l_j=s-s_j-2\lambda_0\xi_j(\xi-\xi_j).
$$
Its horizontal gradient at $P_j^*$ is outward normal with magnitude at least one. Throughout the considered part of $\bar D_j$,
$$
                         l_j\le\lambda_0(\xi-\xi_j)^2.             \tag{T73}
$$
Use the box $|s|<h,\ |x|<h,\ |\xi-\xi_j|<a$. Replace (T72) by
$$
      B_j=c_1 h^{-2/3}l_j+
           P h\left(4l_j^2/h^2-x^2/h^2-(\xi-\xi_j)^2/a^2\right).
$$
The barriers converge in $C^2$ to (T72), so strict superharmonicity of $w_j-B_j$ persists. The artificial cut inequalities persist by (T69) and the preceding strict margins. On the true graph with $l_j\le0$ the negative linear term dominates the positive quadratic, since $|l_j|\le h+o(1)$. With $l_j>0$ on the true graph, $l_j=o(1)$ uniformly by the outer inclusion and $\xi_j\to0$. Hence the two positive terms total at most $2c_1h^{-2/3}l_j$ for large $j$. This is paid by the negative angular term by (T73). Thus $w_j\ge B_j$ by the same comparison.

Take the actual normal ray $P_j^*+t n_j(P_j^*)$. It remains in the plane chart for small $t$. The gradient bound and bounded second derivatives of $l_j$ give $l_j\ge t/2$ and $|\xi-\xi_j|\le C t$ for small positive $t$. Thus (T73) fails there, so the ray lies in the free plane. At $x=0$ the barrier gives a lower bound $(c_1/2)h^{-2/3}t-C P h t^2/a^2$, again contradicting (T66). This step used no common chart on the *actual* rims. The differential estimates for the barriers use only the fixed limiting metric.

Consequently $A\equiv0$ in both versions. By §4 $V=U_x$ has local energy up to the limiting rim. It vanishes on $N$ by the free-plane condition and on $S$ as a tangential derivative of a zero trace. The weak zero-Dirichlet equation for $V$ follows by ordinary zero-trace density, or logarithmic cutoffs at the rim. Its lower end is odd outgoing since the physical incident wave has zero vertical derivative. This proves (T64).

## 7. Full modal data at the open end

Let $(\phi_n,\lambda_n)$ be a complete real orthonormal Dirichlet basis of $D$, with $\lambda_n$ the eigenvalue of $-\Delta_D$, including multiplicities. The upper coefficients $u_n(x)$ of $U$ satisfy $u_n''=(\lambda_n-k^2)u_n$ for $x>0$ by the vertical side condition. For $\lambda_n>k^2$ the growing exponent is excluded by the polynomial bound (T63). Thus each of these coefficients of $V$ also decays. At equality $u_n$ is affine and its derivative is constant. No incoming or outgoing restriction is imposed on the finitely many open coefficients by this argument.

For a precise interface version take
$$
         G=U|_{x=0,D},\qquad g=V|_{x=0,D}.
$$
The expansion with $A=0$ gives local $H^2$ up to the lower edge for $U$. Hence $G\in H^1_0(D)$ by the trace and the continuous edge value. A direct verification is to use a short product cylinder above $x=0$ and the $H^1$ trace estimate on each horizontal derivative of $U$. Also $g$ lies in the disk trace space with squared norm $\sum_n\sqrt{\lambda_n}|g_n|^2$, by the energy of $V$ on a short upper cylinder with zero side. Indeed the one-dimensional minimum energy on a cylinder of height $a>0$ in mode $n$ costs $\sqrt{\lambda_n}\tanh(a\sqrt{\lambda_n})|g_n|^2$. Extend $g$ by zero to the plane using the lower trace of $V$. With the upward $x$ direction on both sides, the exact outgoing lower derivative map $M$ for the Dirichlet problem gives
$$
            (M g)_n=(\lambda_n-k^2)G_n,\qquad
            G_n=-g_n/\sqrt{\lambda_n-k^2}\quad(\lambda_n>k^2).
 \tag{T74}
$$
The first equality follows from $V_x=U_{xx}$ and the separated equations above. More explicitly, the upper conormal, with orientation reversed to $+e_x$, pairs against each mode by its one-dimensional derivative at zero. It agrees with the lower conormal by the weak equation for $V$ through the aperture, using a common trace lifting with zero side and plane values. Thus if $B=\sqrt{-\Delta_D-k^2}$ with negative imaginary branch in the open channels, $(M+B)g$ lies in the finite span of the **strictly open** modes. At a threshold $(Mg)_n=0$ regardless of $g_n$.

Finally, for $u\in D$ the actual lower values obey
$$
       G(u)=e^{ikd'\cdot u}+
               \int_D\frac{e^{ik|u-v|}}{2\pi |u-v|}g(v)\,dv .
 \tag{T75}
$$
For the sign, evenly extend the lower scattered part. Its jump of the $x$ derivative across the plane is $-2g$ with zero extension off the disk. The normal derivative trace is the trace of $V$ by the energy and local $H^2$ just proved. The reflected field therefore equals the outgoing single layer by entire outgoing uniqueness. This also proves (T75) in $L^2$ by the integrable kernel on the bounded disk. No inverse of a compressed planar square root was used. In particular (T74) and (T75) refer to the same traces, and every mode and the full incident atom in (T75) remain in force.

This proves the limiting arrow for an arbitrary fixed smooth section, including its stability under the stated moving contours. Whether these infinite-guide conditions are incompatible for a particular shape requires a further argument. The circular case can be excluded immediately by a high azimuthal projection as in rooms-oblique-long.md. No such projection was used for (T63)–(T75).
