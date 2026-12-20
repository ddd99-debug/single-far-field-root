# Impedance and exposed pressure through a genuine narrow positive passage

HM author proof for the connected-room experiment of helix-tunnel.md. The tree, end balls, small wall adjustments and central design are fixed before the new positive passage is drilled. We use one real $k>0$. All inverse and pressure bounds concern the full stated spaces of complex traces. They make no azimuthal, phase or incident-field truncation.

## 1. Geometric inputs and conclusions

Use the positive half-space $x>0$. Denote by $D$ the original positive half of the hidden chamber with planar port $I$ and smooth wall $\Gamma_h$ off $\bar I$. Denote by $S$ the **fixed** positive satellite component of the old filled-envelope difference, not the reflected half of the hidden chamber. These are bounded Lipschitz domains with disjoint closures, $D$ connected, $S$ disjoint from the mirror plane. The boundary of $S$ comprises the cut disk $D_{\rm cut}$ on a true $A$ wall and the entire exposed $B$ wall $\Sigma_+=\Sigma^{\rm sat}$ of the protruding tree. Their common edge is a transverse smooth circle. We use
$$
                           \lambda_1^D(S)> k^2 .                  \tag{TN1}
$$
Here $\lambda_1^D$ is the ordinary full Dirichlet eigenvalue. This is a proved choice at the earlier scale, not a hypothesis on an unspecified geometry. With fixed finitely many balls of radii $a_j$ satisfying $k\max a_j<\pi$, the thin tree limit is $\min_j\pi^2/a_j^2$, by (LC7)–(LC10) of rooms-oblique-limit-check.md. In brief, before the optional perturbations, the protruding tree contains the open reflected balls and differs from their closures only in a shrinking neighborhood of a fixed finite union of curves. Zero extensions of normalized ground states are compact in $L^2$ on a fixed ambient ball. Their limits are supported in the balls up to a null set and have zero traces on their spheres. The variational lower bound and inclusion upper bound give the limit. At a fixed small thickness the strict gap persists under sufficiently small smooth wall perturbations by pullback of the Rayleigh quotient. No tree radius is subsequently sent to zero simultaneously with the passage radius.

Let $D_\epsilon$ be the connected **positive** room after drilling, as constructed in mirror-tunnel.md. In this note the small parameter $\epsilon$ is the passage radius. The following are the precise geometric inputs used.
 
* $D_\epsilon$ is a bounded connected Lipschitz domain contained in one fixed large upper half-ball. It meets the plane only on $\bar I$ and is unchanged near $\bar I$. Its boundary off $I$ carries zero Dirichlet data, including the whole exposed $\Sigma_+$. Near $\overline{\Sigma_+}$ it agrees with $S$ in a fixed neighborhood, since the terminal disk of the passage lies strictly inside $D_{\rm cut}$.
* The new fluid is obtained by drilling and smoothing the mouths. The limit away from the passage is $D\cup S$. Precisely, off an $O(\epsilon)$ neighborhood of a fixed finite smooth arc $K$ including its endpoints, the domains coincide with $D\cup S$. The arc joins the open $\Gamma_h$ to the interior of $D_{\rm cut}$, away from all edges. It is separated from $\bar I$, and has positive clearance from the two old closed rooms on a fixed interior subarc. No cuts are imposed on the new fluid where it crosses the mirror material. No additional opening to either hemisphere is made.

The following quantitative refinements use two elementary extra features of a usual smooth drilling.

* For the improved port rate take outward smoothing of the added **fluid**, so $D\subset D_\epsilon$ and the old wall $\Gamma_h$ opened into $D_\epsilon$ is contained in a surface patch of area $O(\epsilon^2)$ at the entrance. No monotonicity across different radii is required.
* For the exponential bound take a fixed segment of positive length inside the passage with a smooth arclength coordinate, in fixed tubular coordinates, on which the fluid is contained in cross sections of radius $C\epsilon$ with Dirichlet lateral walls. A cross cut separates the two sides, the distal side containing $S$ away from its mouth. A straight tube there suffices. A smooth tubular piece about a fixed embedded arc works as well. Only a fixed interior segment is needed. The two end roundings and the remote balls are outside it.

The convergence assertions of §§2–3 need only the first pair of inputs. This separation of hypotheses avoids using a rate at an unverified neck.

For $b\in L^2(I)$ solve on $D_\epsilon$
$$
 (\Delta+k^2)w_\epsilon=0,\qquad
      w_\epsilon=0\text{ on }\partial D_\epsilon\setminus\bar I,
       \qquad (\partial_n-i)w_\epsilon=b\text{ on }I .             \tag{TN2}
$$
Use the outward normal of the positive room, so $n=-e_x$ on $I$, and $n$ points into the unbounded common exterior $E$ on $\Sigma_+$. Denote by $w_0$ the same port solution in $D$, extended by zero on $S$. Write
$$
       C_{+,\epsilon} b=b+2i\,w_\epsilon|_I,\qquad
       T_{+,\epsilon} b=\partial_n w_\epsilon|_{\Sigma_+}.
$$
In particular the positive map to the exposed satellite faces is a derivative, not a Dirichlet trace. Use $C_{+,0}$ on $D$ alone. Extending all solutions by zero in the upper half-ball off their fluid, we prove
$$
 \begin{split}
 \|w_\epsilon-w_0\|_{L^2(I)\to H^1}&=o(1),\\
 \|C_{+,\epsilon}-C_{+,0}\|_{L^2(I)\to L^2(I)}&=o(1),\\
 \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}&=o(1).
 \end{split}                                                        \tag{TN3}
$$
The first line denotes the norm of the linear solution difference. In fact, with the two respective quantitative features above,
$$
 \begin{split}
 \|w_\epsilon-w_0\|_{L^2(I)\to H^1}&\le C\epsilon^{3/2},\\
 \|C_{+,\epsilon}-C_{+,0}\|_{L^2(I)\to L^2(I)}
                                      &\le C\epsilon^3,\\
 \|T_{+,\epsilon}\|_{L^2(I)\to L^2(\Sigma_+)}
                                      &\le C e^{-c/\epsilon}.
 \end{split}                                                        \tag{TN4}
$$
All constants here may depend on the one fixed apparatus and the selected fixed passage path. The entire positive exposed wall, including approach to the cut circle, is covered in the last lines. The same estimates with the original $T_-$ and $C_-$ have the consequence for the true plane-wave budget in §6.

## 2. Uniform weak inverse and norm convergence

Choose one fixed large half-ball $B^+$ containing the closures up to its flat boundary and with margin from its outer hemisphere. Let
$$
      V_\epsilon=\{u\in H^1(D_\epsilon):
                    u|_{\partial D_\epsilon\setminus\bar I}=0\}.
$$
Extension by zero belongs to $H^1(B^+)$ and preserves the norm. Indeed the distributional first derivatives within the open half-ball acquire no jump across zero-trace faces. The port is on the boundary of that half-ball and is not crossed by the extension. In particular the trace to $I$ has uniform $L^2$ bound and is compact on bounded sets of these extensions by the fixed-domain trace theorem. Use the corresponding $V_D$ on $D$. The form is
$$
   \mathfrak a_\epsilon(u,v)=
      \int_{D_\epsilon}(\nabla u\cdot\nabla\bar v-k^2u\bar v)
                           -i\int_I u\bar v .
$$
The right side in (TN2) is $\int_I b\bar v$. For each fixed positive $\epsilon$ the form is Fredholm of index zero on $V_\epsilon$: subtract a compact volume and trace term from the positive $H^1$ form. For a null solution the imaginary identity forces zero trace on $I$ and then zero normal data on its interior. Zero extension through an interior port patch and continuation in the connected domain give uniqueness. The same argument works on $D$. No spectral assumption on $D$ itself is used.

We claim the uniform estimate
$$
       \|u\|_{V_\epsilon}\le C
           \|\mathfrak a_\epsilon(u,\cdot)\|_{V_\epsilon^*}
                      \qquad(\epsilon\text{ sufficiently small}). \tag{TN5}
$$
Otherwise take $\epsilon\downarrow0$ and normalized $u_\epsilon$ in $H^1$ with dual residual tending to zero. Up to subsequences the zero extensions converge weakly in $H^1(B^+)$, strongly in $L^2(B^+)$ and strongly in $L^2(I)$ to a limit $u$. Off $\bar D\cup\bar S\cup K$ the extensions vanish eventually on every compact set. The arc $K$ has volume zero, so $u=0$ almost everywhere outside the old rooms. The restrictions satisfy $u_D\in V_D$ and $u_S\in H^1_0(S)$ by equality of the inner and outer traces on their interior Lipschitz faces, since the closures are separated.

For testing the limiting equation one may take smooth interior tests in each room and smooth tests reaching the open port away from the rim. The latter tests are extended into a neighborhood contained in the old and new fluid up to the port. These tests pass to the limit and are dense in $V_D$ and $H^1_0(S)$ respectively. Here are details if a mouth rounding has removed part of an old room near its boundary. First truncate a test function in value. Near the smooth rim of $I$ use a cutoff between distances $\eta^2,\eta$ with logarithmic transition. Its squared gradient has integral $O(1/|\log\eta|)$ in the three-dimensional tube. Multiplication thus converges in $H^1$ for bounded tests and then by approximation for general tests. Away from the rim use a partition. At the Dirichlet boundary, zero-trace tests are approximated from the interior by the $H^1_0$ density theorem on Lipschitz charts. On the open port use reflection and smoothing. Thus limiting tests avoid both drilling endpoints. Equivalently in the outward case extend the old mixed test functions by zero across the old Dirichlet faces.

Consequently $u_D$ solves the homogeneous port problem and $u_S$ the full Dirichlet problem at $k^2$. Both vanish by uniqueness and (TN1). The real part tested with $u_\epsilon$ then gives
$$
          \|\nabla u_\epsilon\|_2^2
                     = k^2\|u_\epsilon\|_2^2+o(1)\longrightarrow0 ,
$$
contradicting the unit norm. This proves (TN5), including for compact divergence loads.

Next take **arbitrary** $\epsilon_j\downarrow0$ and unit-ball inputs $b_j$ in $L^2(I)$. Pass to a subsequence $b_j\rightharpoonup b$. By (TN5) and the same compactness and testing, $w_{\epsilon_j}(b_j)$ converges weakly in the fixed energy space and strongly on the port and in volume $L^2$ to the zero extension of $w_0(b)$. Taking real parts in the equation gives
$$
       \|\nabla w_{\epsilon_j}(b_j)\|_2^2
          =k^2\|w_{\epsilon_j}(b_j)\|_2^2
                    +\Re\int_I b_j\overline{w_{\epsilon_j}(b_j)} .
$$
The right side converges to the corresponding quantity at $b$ by strong trace convergence and weak input convergence. Thus the gradients converge strongly too. On the fixed domain the identical compact trace and energy argument gives $w_0(b_j)\to w_0(b)$ in $H^1$. This subsequence property for every unit-ball sequence proves the first **operator norm** limit of (TN3), which immediately gives the second. Pointwise convergence at each separately chosen input would not suffice for this assertion.

In particular
$$
       \sup_{\|b\|_2\le1}
                \|w_\epsilon(b)\|_{H^1(S\cap D_\epsilon)}=o(1).    \tag{TN6}
$$
No interface condition is imposed across the open passage through the old cut disk. The surviving disk portion on the actual wall retains its Dirichlet condition. Estimate (TN6) comes from the limit and the gap.

## 3. The pressure on the whole cut-tree wall

We first prove the following estimate on the **fixed** $S$, with its smooth walls meeting transversely along the cut circle:
$$
         \|\partial_n u\|_{L^2(\partial S)}
                \le C_S\|\Delta u\|_{L^2(S)}
       \qquad(u\in H^1_0(S),\ \Delta u\in L^2(S)).                 \tag{TN7}
$$
Locally at that circle $S$ is the intersection of two smooth sublevel sets $F_1<0,F_2<0$ with independent gradients. One is the interior of the reflected solid, the other the exterior side of the original solid. A smooth vector field $B$ defined near $\bar S$ can be chosen with $B\cdot n\ge c>0$ on each smooth face up to the circle. Indeed near each point of the circle take a constant vector with positive products against both outward normals, possible by independence. On single-face patches use a strictly outward vector there. A partition of unity retains both strict inequalities on the appropriate faces and, locally at the circle, on the two continued normals in a small neighborhood.

For a self-contained justification of the multiplier through the edge, round the corner inward using
$$
              \frac12\big(F_1+F_2+\chi_\eta(F_1-F_2)\big)<0
$$
near the circle. Here $\chi_\eta$ is convolution of the absolute value with a smooth even probability density supported in $(-\eta,\eta)$. It equals the absolute value off that interval, lies above it and has derivative of modulus at most one. Use the signed distances of the two smooth sheets as defining functions in a common small tubular neighborhood. The changed zero level is confined to $O(\eta)$ of the circle by independence of the gradients. There it is smooth, with gradient a nonvanishing convex combination of the two gradients. It agrees seamlessly with the old zero set outside that region. This gives smooth domains $S_\eta\subset S$ containing every fixed compact interior subset eventually. They have $B\cdot n_\eta\ge c'>0$ uniformly. The rounded boundary within distance $O(\eta)$ of the circle has area $O(\eta)$, for instance in coordinates $(F_1+F_2,F_1-F_2,\text{arclength})$ using the graph with slope bounded by one.

Solve $\Delta u_\eta=\Delta u|_{S_\eta}$ with zero Dirichlet data. Poincaré by zero extension in a fixed large ball gives $\|u_\eta\|_{H^1}\le C\|\Delta u\|_2$. On this smooth domain use the divergence of
$$
    2\Re[(B\cdot\nabla\bar u_\eta)\nabla u_\eta]
                                   -B|\nabla u_\eta|^2 .
$$
Its volume integral is at most $C(\|\nabla u_\eta\|_2^2+\|\nabla u_\eta\|_2\|\Delta u\|_2)$ by the equation, while the boundary integral equals $\int_{\partial S_\eta} (B\cdot n_\eta)|\partial_{n_\eta}u_\eta|^2$. Smooth domain regularity or smooth approximations of the load justify the identity. This uses no uniform second-derivative bound on the changing domains.

The zero extensions converge weakly in $H^1_0(S)$ to $u$ by testing on compact interior subsets and uniqueness of the Poisson problem. On every compact smooth subpatch off the circle the normal traces converge weakly in distributions by Green's formula and the uniform $L^2$ bound. Exhaust both open sheets and use weak lower semicontinuity to obtain the bound in (TN7). To see that it represents the entire weak normal, use arbitrary smooth ambient tests in Green's formula on $S_\eta$. The integral over a boundary strip of width $\delta$ at the circle is $O(\sqrt\delta)$ uniformly for small $\eta<\delta$, by the area bound and the multiplier estimate. Send $\eta$ to zero, then $\delta$ to zero. The volume terms converge by weak energy convergence and the load convergence. This excludes an additional edge distribution, and density gives the weak identity.

Choose a fixed smooth cutoff $\chi$ equal to one near $\overline{\Sigma_+}$ and vanishing near the center of $D_{\rm cut}$ and the passage mouth, with the part of its support on $S$ contained in a region where the old and new domains agree. Here the **whole** crossing circle is included in the region of agreement. Then $u=\chi w_\epsilon$ on $S$, taken zero where the cutoff vanishes, belongs to $H^1_0(S)$ and
$$
       \Delta u=-k^2\chi w_\epsilon+2\nabla\chi\cdot\nabla w_\epsilon
                                      +(\Delta\chi) w_\epsilon .
$$
By (TN6) the $L^2$ norm of this right side tends uniformly to zero for unit inputs. Apply (TN7). Its normal on $\Sigma_+$ is the actual outward normal pressure of $w_\epsilon$ measured into $E$. This proves the last line of (TN3), with no loss at the cut circle.

## 4. Quantitative change of the port operator

Suppose the old fluid $D$ is retained and enlarged at the mouth as above, and denote the old wall patch in $D_\epsilon$ by $P_\epsilon\subset\Gamma_h$. Its area is $O(\epsilon^2)$. The regularity of the old pressure $q_0(b)=\partial_n w_0(b)$ on a fixed neighborhood of this patch is that of a homogeneous zero-Dirichlet problem on a smooth wall separated from the port and the rim. In particular
$$
                        \|q_0(b)\|_{L^\infty(P_\epsilon)}
                                     \le C\|b\|_{L^2(I)} ,
$$
by the fixed energy bound, local $H^3$ regularity and three-dimensional embedding. This uses the smooth old wall only. Extended by zero from $D$, $w_0(b)$ lies in $V_\epsilon$. Integration by parts on $D$ gives
$$
 \mathfrak a_\epsilon(w_\epsilon(b)-w_0(b),v)
                         =-\int_{P_\epsilon}q_0(b)\bar v .
                                                                    \tag{TN8}
$$
For this identity localize the new trace of $v$ on the old wall by a fixed cutoff supported strictly inside the smooth wall patch. The other part is an admissible old test. Thus no regularity of pressure at the port rim is assumed.

The trace of $v|_D$ on the fixed wall has $L^4$ norm at most $C\|v\|_{V_\epsilon}$ by the three-dimensional trace theorem and $H^{1/2}\hookrightarrow L^4$ in two dimensions. The right side of (TN8) costs at most
$$
              C |P_\epsilon|^{3/4}\|b\|_2\|v\|_{V_\epsilon}
                                  \le C\epsilon^{3/2}\|b\|_2\|v\|_{V_\epsilon}.
$$
Use (TN5) for the first bound of (TN4).

To obtain the sharper port estimate use the symmetry of the **bilinear** form $\mathfrak a_\epsilon(u,\bar v)$. It includes the same term $-i\int_I uv$ in either order. For $g\in L^2(I)$ set $e_\epsilon(b)=w_\epsilon(b)-w_0(b)$ and use $\overline{w_\epsilon(g)}$ as test in (TN8). One obtains
$$
  \int_I g\, e_\epsilon(b)
       =-\int_{P_\epsilon} q_0(b)\, w_\epsilon(g)
       =-\int_{P_\epsilon} q_0(b)\, e_\epsilon(g).
$$
The last equality uses the old zero trace there. The right side is bounded by $C\epsilon^{3/2}\|b\|_2\|e_\epsilon(g)\|_{V_\epsilon}\le C'\epsilon^3\|b\|_2\|g\|_2$. Duality on $I$ and $C_{+,\epsilon}-C_{+,0}=2i\,e_\epsilon(\cdot)|_I$ prove the second bound of (TN4). This argument gives a power upper bound, without identifying a nonzero asymptotic coefficient.

## 5. Exponential attenuation to the distal room

Use a fixed tubular coordinate region about a compact interior subarc of $K$, with longitudinal coordinate $z_*$ running through $0<z_*<L_*$ and transverse coordinates $u_*$. All metric and volume comparabilities are independent of $\epsilon$. Take this segment strictly inside the thin part, separated from both rooms and the two roundings. It is a single passage, so a transverse slice separates proximal and distal ends. The straight tube and the normal-coordinate tube of mirror-tunnel.md §3 both have such a portion: choose a shorter interval of the fixed smooth core away from its finitely many crossing charts. The wall there has zero Dirichlet data in the positive-room problem regardless of the status of the reflected material. The bound below also applies to a small perturbation contained in the same fixed tubular neighborhood with widths at most $C\epsilon$ and the same separating product segment.

For any longitudinal subinterval $J$ let $P(J)$ denote the fluid in this tube section. For a function $w=w_\epsilon(b)$, zero extension in the transverse slices and the disk Poincaré inequality give
$$
      \|w\|_{L^2(P(J))}\le C_0\epsilon
                                     \|\nabla w\|_{L^2(P(J))}.    \tag{TN9}
$$
Indeed the zero-trace lateral extension belongs to $H^1$ in the product coordinates in every compact longitudinal interval. Almost every slice is supported in a transverse disk of radius $C\epsilon$ and may be tested on a slightly larger disk. No bound on a longitudinal derivative of the displacement of the cross sections is needed in (TN9).

Take $J'$ obtained by shortening $J$ by $h$ at each end. Use a longitudinal cutoff $\eta$ compactly supported in $J$, one on $J'$ and with physical gradient bounded by $C/h$. Test the homogeneous equation by $\eta^2 w$. The cutoff times $w$ has zero trace on the lateral wall and vanishes before both longitudinal ends. The real part and absorption of the cross term give
$$
   \int_{P(J')}|\nabla w|^2
          \le C(k^2+h^{-2})\int_{P(J)}|w|^2
          \le C'(k^2\epsilon^2+\epsilon^2/h^2)
                                      \int_{P(J)}|\nabla w|^2 .
$$
Choose $h=C_1\epsilon$ with $C_1$ fixed sufficiently large, then take $\epsilon$ small so the final multiplier is at most $1/2$. Starting in the fixed interval one can iterate at least $c_1/\epsilon$ steps while still containing its middle third. The original energy is at most $C\|b\|_2$ in norm by (TN5). Hence on the middle third, denoted $P_{\rm mid}$,
$$
                     \|w\|_{H^1(P_{\rm mid})}
                              \le C e^{-c/\epsilon}\|b\|_2 .        \tag{TN10}
$$

Cut the passage in the middle third slightly to the proximal side of its midpoint. Let $S_\epsilon^{\rm tail}$ be the distal domain consisting of the end portion of the tube and the satellite room with the opening at $D_{\rm cut}$. For its **auxiliary full Dirichlet** problem impose zero also on this transverse cut. There is a uniform number $\Lambda>k^2$ with
$$
                 \lambda_1^D(S_\epsilon^{\rm tail})\ge\Lambda
                                         \quad(\epsilon\text{ small}).
                                                                    \tag{TN11}
$$
Indeed, for normalized zero-extended states of bounded energy, compactness and the zero-volume arc give limits supported in $\bar S$ and of norm one in $L^2$. Their restrictions belong to $H^1_0(S)$ by the Lipschitz trace theorem. The variational lower limit is at least $\lambda_1^D(S)$, which suffices by (TN1). Conversely every fixed smooth compactly supported test on $S$ belongs to the tail eventually, proving the corresponding upper limit as well. In this second spectral limit the tree is no longer shrinking.

Take a fixed smooth spatial cutoff $\zeta$ on the distal domain, zero near the transverse cut, one beyond the middle third toward $S$, with its full transition in $P_{\rm mid}$. It is a smooth function of the fixed longitudinal coordinate there, with bounded derivatives. The function $v=\zeta w$ belongs to $H^1_0(S_\epsilon^{\rm tail})$ and
$$
       (-\Delta-k^2)v=-2\nabla\zeta\cdot\nabla w-(\Delta\zeta)w .
$$
By (TN10) the load costs at most $C e^{-c/\epsilon}\|b\|_2$ in $L^2$. The cut condition is imposed only on this already cutoff function, never on the physical $w$. By (TN11),
$$
         \int(|\nabla v|^2-k^2|v|^2)
                   \ge (1-k^2/\Lambda)\|\nabla v\|_2^2 .
$$
Hence the tail energy of $v$ is bounded by the same exponential order. The fixed-wall cutoff and (TN7) now give
$$
             \boxed{\displaystyle
             \|T_{+,\epsilon} b\|_{L^2(\Sigma_+)}
                            \le C e^{-c/\epsilon}\|b\|_{L^2(I)}.}
                                                                    \tag{TN12}
$$
This proof involves every tube mode and does not assume that a longitudinal approximation represents the three-dimensional solution.

## 6. Budget and the full physical pressure condition

Use the actual exterior total $Z$ of the filled envelope for the one unit plane and $\beta_\pm=\partial_n Z$ on the exposed $B$ faces, with $n$ pointing into $E$. The drilling construction leaves $E$, $\Sigma_\pm$, $I$, the negative room and its operators unchanged at fixed central graph. The positive equation off the port has zero Dirichlet data on **both** the true wall and the positive exposed $B$ wall in the necessary matching problem. This is a chamber problem for a putative match. It is not the exterior boundary condition of the actual own field on a nonphysical interior surface in the absence of matching.

For an input $a_I$ on the negative side, the required positive input is $-C_-a_I$. The signs follow since the values agree and the two outward normal derivatives are opposite on $I$. Each chamber impedance map preserves the $L^2$ norm: the difference of squared norms of the outgoing and incoming expressions $\partial_n w\pm i w$ is four times the imaginary part of $\int_I\partial_n w\,\bar w$, zero by the real energy identity. The reverse-sign problem is uniquely solvable by the same argument, giving surjectivity. Thus the three necessary equations include
$$
        T_-a_I=\beta_-,
                 \qquad T_{+,\epsilon}(-C_-a_I)=\beta_+,
                 \qquad C_{+,\epsilon}C_-a_I=a_I .                 \tag{TN13}
$$
In particular the order of the input cost is unchanged in passage from the negative side to the positive one.

Take a fixed exposed open patch of $\Sigma_+$ with compact closure away from the cut circle, or a finite union of such patches $D_R$ of the fixed apparatus. Put $b_R=\|\beta_+\|_{L^2(D_R)}$. This number is strictly positive for a nonempty patch. Otherwise both Dirichlet and normal traces of $Z$ vanish there and zero extension across the smooth patch and continuation in $E$ force $Z=0$, contrary to the incident plane and outgoing correction. No far-field matching is used in this positivity check. Define
$$
              \kappa_\epsilon=
              \|T_{+,\epsilon}\|_{L^2(I)\to L^2(D_R)} .
$$
For **every** finite budget $M_0$,
$$
 \boxed{\displaystyle
 \inf_{\|a_I\|_2\le M_0}
        \|T_{+,\epsilon}(-C_-a_I)-\beta_+\|_{L^2(D_R)}
                   \ \ge\ b_R-\kappa_\epsilon M_0 .}               \tag{TN14}
$$
This follows either by the triangle inequality or by pairing against the zero extension of $\beta_+|_{D_R}/b_R$. The adjoint cost of that test is at most $\kappa_\epsilon$ by unitarity. In particular choosing $\kappa_\epsilon M_0<b_R/2$ gives a strict pressure separation by $b_R/2$ for every input in that budget, including every actual match whenever a valid a priori bound such as (Y18) has been proved. With (TN12) the same conclusion holds for budgets depending on $\epsilon$ with $e^{-c/\epsilon} M_0(\epsilon)\to0$, in particular uniformly bounded or polynomial budgets. When using the unchanging positive room and a family of central negative controls, the conclusion is uniform if $b_R$ is replaced by a strictly positive common lower bound and $M_0$ by the common valid upper bound. Existence of such common bounds for a given family is a separate input. The fixed-patch uniqueness argument alone is only pointwise.

The threshold has a second interpretation at **fixed** central geometry. Assume the connected negative chamber has a nonempty smooth open exposed patch, as in this apparatus. Its map $T_-$ is injective. Indeed the difference of two chamber solutions with equal pressure has both traces zero on that patch. Extension by zero locally and unique continuation through the connected chamber give zero difference everywhere, hence the inputs agree. The first equation of (TN13) has either no solution or exactly one candidate $a_*$ of finite norm, unchanged for every passage radius. In the latter case (TN14) with $M_0=\|a_*\|_2$ rules out the first **two** equations simultaneously for all sufficiently small positive radii, without needing a return test. This fixed-geometry statement does not bound $\|a_*\|$ across a changing central family. Nor does it give a positive infimum of the first two residuals over arbitrary unbounded approximate inputs. For a quantitative uniform test use the independently proved a priori bound for actual matches.

Finally, by unitarity and (TN3)–(TN4) the operator difference
$$
         C_{+,\epsilon}C_- - C_{+,0}C_-
$$
tends to zero in norm, at rate $O(\epsilon^3)$ under the outward smoothing. No spectral gap around one for this product is inferred. The obstruction above is the transferred **physical pressure** at the remote surface. It holds for the stated fixed assembly followed by a sufficiently narrow passage, and leaves unrestricted wide passages open.
