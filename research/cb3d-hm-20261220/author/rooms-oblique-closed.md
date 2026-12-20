# Stability of all oblique pole clusters under height convergence

## Statement

Use the problem (1), notation and outgoing conventions of **rooms-oblique-rough.md**, referred to here as the cylinder paper. I use only §§1–4 of its proof, including the regularity giving (4), the mixed estimates with the minor modifications given below, and the two-point Hölder estimate. The limiting domain in this note is the subgraph of a smooth face, not the vertical cylinder of that paper.

Fix the disk $D=\{r<R\}$, $r=|u|$, $u\in\mathbb R^2$. Let $f_j,f\in C^\infty(\bar D;\mathbb R)$ vanish on the circle with outward radial derivative one. All can be nonradial. Assume only
$$
                      \|f_j-f\|_{C^0(\bar D)}\longrightarrow0 .
 \tag{24}
$$
Use the zero height extension $h$ off the disk, $L_f=\{x<h(u)\}$ and similarly for $f_j$. An oblique pole has a nonzero local energy vector $V$ satisfying the outgoing odd end, Dirichlet zero on the exterior plane and
$$
 (\Delta+k^2)V=0,\qquad
 J_f\partial_\nu V=\operatorname{div}_u(\nabla f\,V|_f)
$$
in the natural weak form. Near the closed upper half-plane the continued end uses the same outgoing spherical coefficients, allowing exponential growth at negative imaginary parts.

**Theorem.** For each bounded closed upper frequency half disk there is a connected bounded complex neighborhood on which the oblique poles for $f_j$ converge locally to precisely the poles for $f$.

* Every convergent sequence of poles with limit in the neighborhood has a pole of $f$ as its limit.
* Each pole of $f$ in the neighborhood attracts poles of $f_j$ for all sufficiently large $j$. On a small surrounding circle the number of interior zeros of a common local scalar reduction, counted with their orders, is unchanged. The reduction detects exactly the oblique poles.
* Thus a compact pole-free set in the closed upper half-plane stays pole-free under all sufficiently small height variations respecting the specified rim data. Genuine open upper-half-plane poles, if present, persist in the same half-plane. The statement makes no assertion of the side for poles converging to a real pole.

There is no assumption of convergence of slopes or of a common bound for them. A result based on operator-norm convergence of the graph drift under $C^2$ pullback does not address this situation. The scalar count here uses only the reduction constructed below. We do not identify the sizes of individual Jordan blocks of different operator representations.

The proof gives an auxiliary positive-mass solution operator with a sup norm bound independent of the graph derivatives. It is a way of making the planar primitive into a collectively compact analytic pencil. Its eigenvectors are not assumed to give the required physical plane.

## Proof

### 1. Geometry and mixed solutions

Write $\Gamma$ for a graph over $D$ and $N$ for the plane $x=0,r>R$. Choose a fixed large ball with a free annulus to spare for all the graphs. Use a smooth radial function $\chi(X)$ equal to zero throughout this ball, increasing to $|X|$ minus a constant at large radii, with $0\le|\nabla\chi|\le1$ and bounded second derivatives. Fix $\alpha_0>0$ small so that
$$
         S=e^{\alpha_0\chi},\qquad
         (-\Delta+1)S\ge S/2,\qquad \alpha_0<1/4 .
 \tag{25}
$$
On the plane $S_x=0$. On any of the closed subgraphs use the weighted continuous space of functions with $F/S$ tending to zero at infinity, norm $\|F\|_S=\sup|F|/S$. These functions need only be continuous. Smooth compactly supported restrictions are dense by a cutoff and uniform approximation on the remaining compact set.

Let $\mathcal K$ be a sufficiently large closed upper half disk containing the given one and $i$. For all large $j$ and the limiting graph there is one connected bounded open neighborhood $\mathcal O$ of $\mathcal K$ with $\Im k>-\alpha_0/2$ on its closure, supporting the following mixed operator for all $k\in\overline{\mathcal O}$,
$$
 A_f(k)a=W,\quad
       (\Delta+k^2)W=0,\quad W|_\Gamma=-a(u),\quad W_x|_N=0 ,
 \tag{26}
$$
with the even outgoing end. Here $a\in C(\bar D)$ and for general such data use uniform limits of smooth-data solutions. The solution is continuous to the boundary and
$$
                              \|W\|_S\le C\|a\|_\infty
 \tag{27}
$$
uniformly in the graphs and frequencies. For $a_j\to a$ uniformly and $k_j\to k$ in this closed region the solutions converge in weighted sup norm when compared by the extension
$$
               W^e(x,u)=W(\min\{x,h(u)\},u)
 \tag{28}
$$
to the ambient space. Use each graph's own height in this extension. At $k=i$ one can also add a fixed smooth compact volume source to (26), with the corresponding additive constant in (27).

We give the modifications to §2 of the cylinder paper proving these facts. The uniform spherical multiplier estimate there continues to a neighborhood of $\mathcal K$ by normal convergence of the terminating series and absence of denominator zeros for the finitely many remaining multipliers. For the limit graph the mixed inverse exists throughout a closed smaller neighborhood, by invertibility on $\mathcal K$, form-norm continuity and compactness. We choose $\mathcal O$ with closure in such a neighborhood and with the stated imaginary-part bound. At these frequencies the free end cutoff formula remains valid. Indeed the convolution with the compact shell residual has the outgoing expansion by the spherical expansion of the fundamental solution, continued in $k$, or by solving the radial equation with its regular and outgoing pair. An entire outgoing solution is zero by the nonzero Wronskian of that pair, with the ordinary harmonic argument at zero. On the fixed annulus this gives compactness at the end from the interior estimates. Further out it gives a uniform bound by $C e^{\alpha_0 |X|/2}/|X|$ from the same interior bound.

In the proof of (5) of the cylinder paper now use the fixed enlarged truncation
$$
                \{x<0\}\cup\{r<R,\ x<H_*+2\}
$$
inside the sphere, with $H_*$ bounding the heights from above. A zero graph trace extends by zero into the larger domain. A bounded sequence of such extensions has any weak $H^1$ limit equal to zero above $f$ inside the disk by (24). It has zero graph trace on $f$ by the trace across this interior surface. The argument for the volume norm bound with the truncations $T_M$, local smooth convergence and uniqueness is otherwise unchanged. In particular it first rules out nonzero homogeneous kernels on $f_j$ for all large $j$ throughout $\overline{\mathcal O}$, by normalization to volume norm one and passing to a limit frequency. Fredholm solvability on each fixed graph gives existence. For smooth data the same truncation and level-set proof gives the uniform supremum bound on bounded truncations. An added smooth source costs its $L^2$ norm on the ball, since it pairs with the same truncations. One can enlarge the ball for a fixed compact source. Use the same argument with free cutoff beyond the source. At $k=i$, the only inhomogeneous use here, all radii are admissible. The end bound gives (27).

For fixed smooth planar data lift by their negative extension, independent of $x$ near all the walls. The differences have uniformly bounded truncated $H^1$ norms by energy testing after the lifting and the preceding bounds. Zero extension as before and mixed uniqueness give convergence in local mass, and smooth convergence on interior and compact free-plane patches. Near the graph but away from its edge let $v_j$ denote the difference from the lifting, zero extended. It satisfies $\Delta |v_j|^2\ge-C$ distributionally by the zero trace, bounded load and bounded values. The same mean-value argument as for (6) of the cylinder paper gives uniform convergence through this part of the graph. The limiting zero extension is continuous there and vanishes on the wall. In detail use a finite cover of the limiting graph patch by small balls. On each ball the supremum of $|v_j|^2$ is bounded by a constant times the mean on twice the ball plus $C$ times the squared radius. Use local mass convergence followed by continuity of the limiting extension, then use smooth convergence away from this cover. Under (28) the clipped lifting itself converges uniformly on compact sets.

At the rim use (7), (12) of the cylinder paper. Namely $s=r-R$, $\rho=(s^2+x^2)^{1/2}$ and $\vartheta$ measured from the free plane into $x<0$ and around toward $x>0$ for $s<0$ always have $0\le\vartheta\le3\pi/2$ in the fluid. For small fixed $\gamma>0$ the function
$$
                          B=\rho^\gamma\cos(\vartheta/4)
$$
satisfies $-\Delta B\ge c B/\rho^2$ on a fixed small rim tube, and $B_x=0$ on $N$. The bounded load, zero graph trace and free-plane Neumann condition of the difference from the lifting thus give $|v_j|\le C\rho^\gamma$ near the rim inside the fluid. Compare each signed real component with a large multiple of $B$, using the uniform sup bound at the outer edge of the tube. The comparison works weakly up to the rim since $B$ is locally $H^1$, with the logarithmic cutoffs of §1 of the cylinder paper. For example apply the positive-part test to the difference from the barrier, first cutting off the bounded test there. This also gives continuity for each individual problem. Together with (24) this proves convergence on compact sets in (28) near the edge as well. At infinity the uniform exponential bound just proved controls the weighted tail, including for the extension (28) since $|\min(x,h(u))|$ exceeds $|x|$ by at most the fixed height bound. General continuous data follow by (27) and polynomial approximation.

For fixed geometry the map $k\mapsto A_f(k)$ is analytic into bounded operators from $C(\bar D)$ to the weighted continuous space. For smooth data use the analytic variational inverse on the truncation, point evaluations by interior regularity and the cutoff formula. The just-proved continuity up to the boundary and in the weighted norm gives the Cauchy formula also in this norm, by first checking point evaluations in the open fluid. Uniform bounds on compact frequency sets and density then give the operator assertion by the local Cauchy series.

### 2. Reconstruction at positive mass

For smooth compactly supported $F$ solve the inhomogeneous original oblique form at $k=i$,
$$
 (-\Delta+1)Y=F_x,\qquad Y|_N=0,\qquad
                  J_f\partial_\nu Y=\operatorname{div}_u(bY|_f) .
 \tag{29}
$$
Here $b=\nabla f$ and we use the entire $H^1(L_f)$ energy space with zero plane trace. The form is coercive up to compact terms because its real drift contribution with the same test is
$$
                    -\tfrac12\int_D(\operatorname{div} b)|Y(f(u),u)|^2\,du
$$
which is a compact trace form by local trace compactness. Hence it suffices to establish injectivity, which we do next with the same argument as for the sup bound.

For a solution the odd end decays exponentially. Use
$$
       U(x,u)=\int_{-\infty}^x Y(t,u)\,dt,\qquad
       q=-U|_f .
$$
The identities in §1 of the cylinder paper, with a volume load, give
$$
  (-\Delta+1)U=F,\qquad (-\Delta_u+1)q=-F|_f,\qquad U_x|_N=0 .
 \tag{30}
$$
The first follows by differentiation and decay. For the second use
$$
 (-\Delta_u+1)(U|_f)
       = F|_f-\operatorname{div}_u(bY|_f)+J_f\partial_\nu Y .
$$
The rim estimate (4) of the cylinder paper holds for $U+\widetilde q$, with any smooth extension of $q$ through the circle. Indeed angular differences in its proof acquire only smooth load terms. The meridian second derivative from the equation has the additional smooth load as well. This also gives smoothness of $q$ on $\bar D$ and meridian $H^2$ with bounds uniform in angle for each individual solution. In particular near the rim $U$ is Hölder to the corner with every exponent less than one on each meridian, with uniform constants over the circle for a fixed geometry and smooth $F$.

The following estimates require no bounds on derivatives of the graph,
$$
                   \|q\|_\infty\le 2\|F\|_S,\qquad
                    \|U\|_S\le 2\|F\|_S .
 \tag{31}
$$
Suppose instead that $M=\max_{r=R}|q|>2\|F\|_S$. Rotate by a unit $\sigma$ so that the real part of $\sigma q$ attains $M$ somewhere on the circle. By (30) and (25) we have $\Re(\sigma q)\le M$ throughout the disk. Thus
$$
                 Z=M S+\Re(\sigma U)
$$
has nonnegative graph trace, zero Neumann derivative on $N$, is positive at infinity since $U$ decays, and satisfies $(-\Delta+1)Z\ge(M/2-\|F\|_S)S>0$. The maximum principle gives strict positivity in the fluid and on the open free plane.

Take a fixed angle $\pi/2<\omega'<3\pi/4$, with $\lambda=\pi/(2\omega')<1$. In a sufficiently small sector $0<\vartheta<\omega'$ the whole circle is in the fluid, by the actual rim slope and smoothness. The function
$$
                  \Xi=r^{-1/2}\rho^\lambda\cos(\lambda\vartheta)
$$
satisfies $(-\Delta+1)\Xi=(1-1/(4r^2))\Xi$, and has zero Neumann derivative at $\vartheta=0$. Compare $Z$ with $c\Xi$, $c>0$ small. The latter vanishes on the other ray and at the vertex, has bounded load and is dominated on the fixed outer arc by strict positivity on a compact set. This proves $Z\ge c\Xi$. Where the circle maximum is attained, the value of $\Re(\sigma(U+\widetilde q))$ on the plane ray is therefore bounded below by $c' s^\lambda-O(s)$ as $s\downarrow0$. This contradicts the ray estimate (4). Hence the circle maximum is at most $2\|F\|_S$. Now (30) with comparison in every phase gives (31), using $2\|F\|_S S$ for the volume bound.

For $F=0$ this proves $U=0$, so $Y=0$. This proves injectivity and existence in (29). Define the linear trace operator
$$
                              Q_f F=q .
$$
By (31) it and the accompanying primitive extend by density to the weighted continuous space in §1. For a bounded family of smooth compact inputs in that norm the outputs $q$ have a uniform $C^\gamma$ bound for some $\gamma>0$ independent of the graphs. To verify this, apply §§3–4 of the cylinder paper. The hypotheses used in their two-point proof are bounded $\|q\|_\infty$, $\|\Delta_u q\|_\infty$, bounded $U,\Delta U$ on a fixed neighborhood of the rim in the fluid, Neumann zero on the plane, graph trace $-q$ and the meridian ray condition. They all hold by (30)–(31) and the preceding regularity. This gives the circle bound, with constants independent of the angular oscillations. Extend it to the disk by harmonic extension and the zero-boundary bounded-load estimate. For example the harmonic extension preserves a fixed Hölder exponent below one by integrating the disk Poisson kernel against differences of the boundary function and using interior gradient estimates. For the Poisson part use the quadratic boundary barrier and the interior gradient estimate. By density the same compactness holds for continuous inputs in a fixed norm ball.

We will need the weak derivative interpretation even for growing inputs. Fix any $\alpha_0<\beta<1$ and write $\omega=e^{-\beta\chi}$. For a fixed graph the derivative in (29) depends continuously on $F$ in $\|\omega Y\|_{H^1}$ for the $\|\cdot\|_S$ data norm. To prove this conjugate the form by writing $Y=\omega^{-1}y$ and testing by $\omega v$. The resulting form on the original energy space is defined by expanding the gradients before integration. Its real part at $v=y$ is
$$
   \int_{L_f}\left(|\nabla y|^2+(1-\beta^2|\nabla\chi|^2)|y|^2\right)
              -\tfrac12\int_D(\operatorname{div} b)|y(f(u),u)|^2\,du .
$$
This is coercive up to a compact trace form. A kernel element gives a homogeneous solution of (29) with $\omega Y\in H^1$. At the odd end this solution actually decays. To see it, take a larger sphere and subtract the decaying exterior solution of the modified Helmholtz equation with the same sphere values, obtained by coercivity. In each spherical order the remaining solution has zero trace at the sphere and the weighted bound excludes the growing modified spherical wave, whose order at infinity is $e^r/r$ for each fixed order. The decaying solution with zero trace is zero by energy uniqueness. Thus $Y$ has the ordinary finite energy end and injectivity already proved applies. The conjugated form is invertible. Its right side is
$$
          -\int_{L_f} F\,\partial_x(\omega\bar v)
                           +\int_D F|_f\,\bar v|_f\,du .
 \tag{32}
$$
There is no extra graph factor as $\nu_x\,dS=du$. This is bounded by $C_f\|F\|_S\|v\|_{H^1}$ since $\beta>\alpha_0$ and the weight is one near the graph. This proves the asserted continuity. In particular the continuous-data limit of the primitives has vertical derivative solving (29) weakly with the right side understood by (32). No uniform weighted $H^1$ estimate across varying slopes is needed.

### 3. Continuity of the reconstruction under (24)

For every fixed smooth compactly supported ambient $F$ we claim
$$
                             Q_{f_j}F\longrightarrow Q_f F
                           \quad\text{in }C(\bar D).
 \tag{33}
$$
Choose a uniformly convergent subsequence $q_j\to q_*$ by the compactness of §2. Write $U_j$ for the corresponding primitives and $U,q$ for the solution on $L_f$. By (30),
$$
                   (-\Delta_u+1)(q_*-q)=0\quad\text{in }D .
$$
By the mixed convergence in §1 with the source $F$ and frequency $i$, the primitives $U_j$ converge locally uniformly using (28) to the mixed solution $U_*$ on the limiting domain with source $F$ and trace $-q_*$. This field decays at infinity and is continuous up to the boundary.

If $M=\max_{r=R}|q_*-q|>0$, choose a phase $\sigma$ realizing it as a maximum of the real projection. The planar maximum principle controls the same difference throughout the disk. Now
$$
                   Z=M+\Re(\sigma(U_*-U))
$$
has nonnegative graph trace, zero Neumann derivative on the free plane and $(-\Delta+1)Z=M$. It tends to $M$ at infinity. Hence by the sector comparison in §2 it satisfies $Z\ge c\Xi$ on a small fixed sector for **all** angles along the circle. Choose
$$
               \pi-\arctan 2<\omega'<3\pi/4,\qquad
                         \lambda=\pi/(2\omega')<1 .
$$
On the bottom $x=-2t,-t\le s\le t$ and the right side $s=t,-2t\le x\le0$ this gives $Z\ge c_0 t^\lambda$ for all small $t$. The bottom reaches the left angle $\pi-\arctan 2$. Using the deeper bottom is important here.

Set $\chi_0(\theta)=\Re(\sigma q(R,\theta))$ and
$$
           M_j=\max_\theta(\Re(\sigma q_j(R,\theta))-\chi_0(\theta)).
$$
Then $M_j\to M$. Work in $|s|<t,-2t<x<h_j(r,\theta)$. For every fixed sufficiently small $t$ this is a whole strip for large $j$, since $f(R+s,\theta)=s+O(s^2)$ uniformly in the limiting graph. The reference $U$ has meridian $C^\nu$ corner regularity for any $\lambda<\nu<1$, uniformly in angle for this fixed $F,f$. Thus throughout the relevant limiting part with $|s|,|x|\le 3t$,
$$
                       |\Re(\sigma U)+\chi_0|\le C t^\nu .
$$
Using convergence of the clipped extensions, for all sufficiently large $j$ depending on $t$ the function
$$
                           w_j=M_j+\Re(\sigma U_j)+\chi_0
$$
is at least $c_1 t^\lambda$ on the bottom and right cuts and at least $-C t^\nu$ on the left cut $s=-t$. For the last assertion $Z\ge0$ suffices, evaluating the limit at the clipped point if necessary. On the real graph $w_j\ge -C|s|$. Indeed $\Delta_u q_j$ is uniformly bounded by (30) and the boundary real projection is bounded above by $M_j+\chi_0$. Use the harmonic extension of this smooth upper function plus a fixed multiple of $R^2-r^2$. The comparison gives also
$$
                \partial_r\Re(\sigma q_j)(R,\theta_j)\ge-C
$$
at a maximizing angle $\theta_j$.

As in (22) of the cylinder paper, take $l(r)=R\log(r/R)$ and compare
$$
                  w_j-c_2t^{\lambda-1} l(r)-C_2 l(r)^2 .
$$
Its Laplacian is nonpositive for fixed large $C_2$ by the bounded loads and $\Delta l=0$, $\Delta l^2=2R^2/r^2$. It has homogeneous Neumann condition on the free plane. Choose $c_2>0$ small on the bottom and right, then $t$ small. On the left the positive term of order $t^\lambda$ dominates $Ct^\nu+C_2 O(t^2)$, and on the graph the positive term of order $t^{\lambda-1}|s|$ dominates the costs there. Comparison gives nonnegativity throughout. Evaluating on the plane at $\theta_j$ gives
$$
 \liminf_{s\downarrow0}
 \frac{\Re\big(\sigma[U_j(0,R+s,\theta_j)+\widetilde q_j(R+s,\theta_j)]\big)}
      {s}
                 \ge c_2t^{\lambda-1}-C>0 .
$$
This contradicts the ray estimate. Therefore $M=0$, the whole limiting planar difference is zero by the planar equation, and (33) follows.

It also follows that for data $F_j$ on the successive domains converging in the weighted norm to the restrictions of a single ambient continuous function with vanishing weighted tail, the corresponding traces converge to the trace of its limiting restriction. Approximate that ambient function by a smooth compact one, then use (31) and (33). We apply this with the extension (28).

### 4. The trace pencil

On $X=C(\bar D;\mathbb C)$ set
$$
              T_f(k)a=Q_f[(1+k^2)A_f(k)a].
 \tag{34}
$$
These compact operators are analytic on $\mathcal O$ by §§1–2. On the closed region they are uniformly bounded and collectively compact over our graphs. In fact their unit-ball images are uniformly Hölder on $\bar D$. By §§1 and 3,
$$
             T_{f_j}(k_j)a_j\longrightarrow T_f(k)a
                  \quad\text{if } k_j\to k,\ a_j\to a .
 \tag{35}
$$
The estimate is not a claim of operator-norm convergence of the original drifts.

For either a fixed member or the limit, the exact criterion is
$$
           k\text{ is an oblique pole}
               \quad\Longleftrightarrow\quad
                         \ker(I-T_f(k))\ne0 .
 \tag{36}
$$
First let $V$ be an original kernel vector. Its outgoing primitive $W$ exists as in §1 of the cylinder paper, including at the continued end by the cutoff and Wronskian argument of §1 above. In particular $W$ and its derivative grow at most like $C e^{\alpha_0 |X|/2}$ at infinity. The graph datum $a=-W|_f$ solves the planar Helmholtz equation, is smooth and is nonzero by mixed uniqueness. The vector $V$ solves (29) with $F=(1+k^2)W$ and $\omega V\in H^1$. For this source the right side (32) equals the vertical derivative pairing by integration by parts, first with compact tests and then by continuity. By uniqueness for the conjugated problem the derivative of the accompanying massive primitive equals $V$. The two primitives have therefore an $x$-independent difference. To see that there is no additive planar term, both solve $(-\Delta+1)U=F$ and have homogeneous Neumann data on $N$ after taking the difference of their zero derivatives there. Thus the difference is a planar solution of $(-\Delta_u+1)v=0$ on the entire horizontal plane. It is bounded in modulus by $C e^{\alpha_0 |u|}$ on any fixed horizontal level below the whole graph. Such a solution is zero. Indeed compare both signed components to arbitrarily small multiples of the positive regular radial solution $\int_{S^1}e^{u\cdot\theta}\,d\theta$, which dominates at infinity by $\alpha_0<1$. Hence $W$ is the reconstructed primitive and $T_f(k)a=a$.

Conversely suppose $T_f(k)a=a\ne0$ and let $W=A_f(k)a$. The massive primitive $U$ for $F=(1+k^2)W$ and $W$ have the same continuous graph trace $-a$, the same zero free-plane Neumann trace and the same mass equation. For general continuous inputs these equations and free-plane regularity follow by smooth approximation and local estimates, reflecting evenly on the free plane. Their difference is $o(S)$ at infinity. Comparison with $\varepsilon S$ in each signed projection using (25), then $\varepsilon\downarrow0$, gives $U=W$. Thus $V=W_x$ belongs to the required local energy space by the weighted derivative construction of §2. The right side (32) on compact tests equals $(1+k^2)\int V\bar\psi$ by vertical integration, using the continuous trace of $W$ at the graph. This gives exactly the outgoing original homogeneous oblique form. The end is odd outgoing by differentiation of the even outgoing convolution or spherical expansion. If $V=0$, the field $W$ is independent of $x$ and solves the planar Helmholtz equation. Its even extension at infinity then agrees with that entire regular field, impossible for an outgoing solution except zero by the Wronskian argument. The trace $a$ would vanish. This proves (36).

### 5. A single scalar reduction

Take a fixed finite-rank interpolation $P$ on $X$ so fine that
$$
                   \|(I-P)T\|\le 1/2
$$
for every operator in (34) on the closed region under consideration, for the limit and all sufficiently large $j$. For instance take a continuous partition of unity on a fine finite cover of the closed disk and evaluate once in each patch. Uniform Hölder compactness gives the bound. Write $Z=P X$, a fixed finite-dimensional space, and $B_T=I-(I-P)T$. We have
$$
                    I-T=(I-P T B_T^{-1}) B_T .
$$
Since the range of $PT B_T^{-1}$ lies in $Z$ the desired local scalar is
$$
           d_f(k)=\det\nolimits_Z\big[I-(P T_f(k) B_{T_f(k)}^{-1})|_Z\big].
 \tag{37}
$$
Use the same $P$ for the varying graphs. The scalars are analytic on the connected neighborhood and $d_f(i)=1$ for all graphs because of the exact factor $1+k^2$. They vanish exactly at the corresponding poles by (36).

For any sequence $k_j\to k$ in the closed region, (35) and induction give convergence on each fixed vector for every fixed power of $(I-P)T_{f_j}(k_j)$. The common geometric bound gives the same for $B^{-1}$ by its series. Applying (35) once more proves convergence of the entries in (37) and hence of the determinants. By compactness this is uniform on compact frequency sets. Nonvanishing passes on compact zero-free subsets. Around a zero of $d_f$, take a small circle enclosing it and no other zero and apply the argument principle or Rouché's theorem on the circle. This proves the theorem.

In particular a search for an upper pole by extreme slope modifications alone cannot import such poles into a bounded closed frequency region already free of oblique poles on the limiting smooth graph. Conversely a single strictly upper pole would remain under a whole open set of height perturbations. For a real pole the result gives no assurance that a nearby pole remains real. Existence of an unrestricted real or upper pole remains open here. The criterion supplies no proof of the physical planar primitive condition, of a second exposed zero face or of a mirror match.
