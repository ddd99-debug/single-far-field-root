# Shrinking actual connections and the central mixed response

HM author proof. The geometry is that of mirror-tree.md. The purpose is to preserve the **operator on a fixed rim neighborhood**, not just fields for a prescribed finite list of inputs. No uniform estimate at infinity for arbitrarily many connected satellites is needed.

## 1. Fixed finite assembly

Fix the frequency, one finite set of exterior Dirichlet balls and the corresponding finite tree $K$. Use $L_*$ for the base mixed fluid without satellites, $L_0$ for $L_*$ minus all the closed balls, and $L_\rho$ for the true connected-material mixed fluid before the optional small symmetry-breaking perturbations. By the outward rounding in mirror-tree.md,
$$
 L_\rho\subset L_0,\qquad
 L_0\setminus L_\rho\subset\{\operatorname{dist}(X,K)\le C\rho\}.
                                                               \tag{TS1}
$$
Every boundary point added to the mixed domain is on the Dirichlet side. In particular the crossing of the stem with the reflected body is not a boundary cutting this fluid in two. Choose a truncation radius $S$ enclosing all finite pieces with a free annulus outside them, and put $\Omega_j=B_S\cap L_j$, $j=0,\rho$. Let $X_j$ be $H^1(\Omega_j)$ with zero trace on all the Dirichlet walls, and use the full $H^1$ norm. The bounded domains are Lipschitz. The sphere trace on the lower hemisphere is denoted by $\gamma$. Impose the outgoing spherical DtN map $\Lambda^+$ of the **even extension** under $M$ on the free end, using a factor of one half in full sphere pairings. For the total problem the sesquilinear form and plane load are
$$
 \begin{split}
 a_j(u,v)&=\int_{\Omega_j}(\nabla u\cdot\nabla\bar v-k^2 u\bar v)
                    -\langle\Lambda^+\gamma u,\gamma v\rangle ,\\
 l_p(v)&=\langle\partial_R p-\Lambda^+\gamma p,\gamma v\rangle .
 \end{split}                                                     \tag{TS2}
$$
The exterior plane condition is the natural homogeneous Neumann condition. Write $T_j:X_j\to X_j^*$ for this form, with antiduals throughout.

Zero extension across the removed material identifies $X_\rho$ isometrically with a closed subspace of $X_0$ on which the form is the restriction of $a_0$. Indeed the zero trace on the added interior interfaces gives exactly the Sobolev gluing condition, and the old Dirichlet boundary remains zero, including the parts now behind solid. Even reflection of the hemispherical trace is bounded in $H^{1/2}$ by reflecting the volume in the free annulus. By the spherical expansion in oblique.md §2 the DtN coefficients are $-(l+1)/S+O(1)$ and have positive imaginary part at real $k>0$ by the Wronskian. In particular for all the subspaces
$$
 \Re a_j(v,v)\ \ge\ \|v\|_{X_0}^2-C_S\big(\|v\|_{L^2(\Omega_0)}^2+
                         \|\gamma v\|_{L^2}^2\big).               \tag{TS3}
$$
Both lower norms are compact on $X_0$. Each form is Fredholm of index zero by coercive shift and compactness. The imaginary part with zero data forces the entire spherical trace to vanish, whence the outward derivative also vanishes. Continuation through the free end and connectedness give injectivity, hence invertibility. These arguments concern the mixed total, with no claim about invertibility of an oblique derivative problem.

## 2. Capacity limit

Every $v\in X_0$ admits $v_\rho\in X_\rho$ converging strongly to it in $X_0$. First take a bounded $v$. With $d=\operatorname{dist}(\cdot,K)$ use a cutoff $\eta_\rho$ zero for $d\le 2C\rho$, one for $d\ge\sqrt{\rho}$ and affine in $\log d$ between. The fixed finite union of smooth edges has tube volume $O(s^2)$ at distance $s$, for example by covering each edge by $O(1/s)$ balls of radius $2s$. On each dyadic shell $s<d<2s$ the squared gradient integrates to $O(|\log\rho|^{-2})$ by the Lipschitz bound of the distance. Summing gives $\|\nabla\eta_\rho\|_2^2=O(|\log\rho|^{-1})$. Thus $\eta_\rho v\to v$ in $H^1$ and belongs, after restriction and zero extension, to $X_\rho$. Truncate the real and imaginary parts of a general $v$ and take a diagonal choice. This works at both wall contacts and all junctions without an assumption on the curvature of the tubes.

For this finite configuration $\|T_\rho^{-1}\|$ remains bounded as $\rho\downarrow0$. Otherwise a normalized sequence $v_\rho$ has $T_\rho v_\rho\to0$. A subsequence converges weakly in $X_0$ and strongly in the two lower norms of (TS3). Testing against the strongly approximating functions just constructed gives a homogeneous limit for $T_0$. It is zero, contradicting (TS3). More generally, if loads on $X_\rho$ are restrictions of $l_\rho\rightharpoonup l$ in $X_0^*$, the solutions converge weakly to $T_0^{-1}l$. For strong convergence of the loads this is strong in $X_0$: approximate $T_0^{-1}l$ by the recovery functions and use the uniform inverse on their discrepancy. This proves in particular strong convergence for the plane drive in (TS2). At this step the uniform constant may depend on the entire finite assembly.


## 3. Operator norm in the shared collar

Choose bounded ambient rim neighborhoods $U\Subset U^+$ avoiding the balls and tree, entirely in the common region of the mixed geometries. This means $U^+\cap L_j=U^+\cap L_*$ and that the Dirichlet and Neumann labels there agree. They can be taken rotationally invariant, with the support of the twists and vertical motions strictly inside $U$, as detailed in mirror-tree-angle.md. Write
$$
 Y=H^1(U\cap L_*),\quad P_j:X_j\longrightarrow Y,\qquad
 R_j=P_j T_j^{-1}P_j^*,\quad b_j=P_j T_j^{-1} l_p ,
$$
where $P_j$ is restriction and $P_j^*$ composes a load with this restriction. Then
$$
             \|R_\rho-R_0\|_{Y^*\to Y}\longrightarrow0,\qquad
                            b_\rho\longrightarrow b_0\text{ in }Y.     \tag{TS4}
$$
Indeed, for any sequence of unit loads $l_\rho\in Y^*$ take a weakly convergent subsequence. The two solutions for $T_\rho$ and $T_0$ with this same restricted load have the same weak limit by §2. Their difference $w_\rho$ tends to zero strongly in $L^2(\Omega_0)$. On $U^+$ that difference solves the **homogeneous** weak problem, since the load, including any divergence or boundary terms, cancels exactly there. Take a smooth cutoff $\eta$ supported in $U^+$ equal to one on $\bar U$. The test $\eta^2 w_\rho$ is admissible in both forms. Taking real parts and absorbing the cross term gives
$$
 \int \eta^2|\nabla w_\rho|^2
      \le C\int (k^2\eta^2+|\nabla\eta|^2)|w_\rho|^2 .
$$
This also holds through the Dirichlet-Neumann edge because the Dirichlet traces agree. The contradiction to any positive lower bound on $\|P_0 w_\rho\|_Y$ proves norm convergence. The load for $b_\rho$ is fixed and the second convergence follows already from §2. This proof is local. An analogous assertion about the norm on the **whole** truncated energy space for arbitrary loads concentrated on a disappearing tube is neither needed nor deduced.

After $\rho>0$ has been fixed, every sufficiently small smooth normal perturbation off $U^+$ as in mirror-tree.md can be made to change both quantities in (TS4) by arbitrarily little. Use a diffeomorphism equal to the identity on $U^+\cap L_*$ and near the end, obtained by extending the normal graph in a tubular collar and preserving the exterior plane. In the lower opening the fixed strip separates this operation from $U^+$. Outside the unit disk the graph is above $x=0$ and is absent from the mixed problem, so changes of that graph do not require a mixed pullback near the outer rim. The form changes in operator norm by $o(1)$ as the $C^1$ size on the fixed material tends to zero. Apply the inverse series for this particular $T_\rho$. One may successively impose tolerances tending to zero, since there is no positive lower size required of the symmetry-breaking changes. The plane load is unchanged.

## 4. Complex control balls independent of the exterior inverse

Use $(R,b)$ for the final assembly, with $b$ optionally divided by a fixed positive scalar $A_{\rm gain}$ in the comparison. Let $D:Y\to Y^*$ be a perturbation inserted as $P^*DP$ in the global form. Whenever $\|R\|\,\|D\|<1$, the perturbed operator is invertible, the restricted total and the return to local weak loads being
$$
 b(D)=(I+RD)^{-1} b,\qquad R(D)=(I+RD)^{-1} R .                   \tag{TS5}
$$
Indeed apply the unperturbed inverse and restrict, solve the resulting equation on $Y$ and then substitute in the full equation. This proves the claim also for arbitrary global right sides. In particular the **radius** of this local perturbation result only uses the local norm of $R$. The unrestricted perturbed inverse need not have a bound independent of the exterior geometry.

The pullback of a real motion $X\mapsto X+w(X)$ supported in $U$, with $J_w=I+Dw$ and $j=\det J_w$, adds the form
$$
 \int_{U\cap L_*}
   [(jJ_w^{-1}J_w^{-T}-I)\nabla u]\cdot\nabla\bar v
                         - k^2(j-1)u\bar v.                       \tag{TS6}
$$
Here $Dw$ denotes the differential, distinct from the form perturbation $D$. The transpose is ordinary. For small complex $W^{1,\infty}$ displacements this is holomorphic, of norm $O(\|Dw\|_\infty)$. In particular a graph height change $h(u)$ flat at $r=1$, extended by zero, can be realized by a vertical displacement $\chi_V(x,r)h(u)$ with a fixed cutoff one near the graph. Its $C^1$ norm is bounded by a fixed multiple of $\|h\|_{C^1}$. The radial bands are chosen so that the entire support lies in $U$. The exterior plane is unchanged. All these formulas use the **total** field, leaving the incoming load at infinity unchanged. They also hold for additional local weak loads fixed in pullback coordinates, or holomorphically varying ones.


Only **active** heights in $0<t<\delta_0$ have to be supported in this way. The passive term of mirror-tree.md §4 extends to $\delta_3$, beyond the twist. For clarity, first take the small Baire perturbations off the protected strip. Then at that one fixed geometry pull back the passive vertical motion on its entire band $0<t<\delta_3$ by (TS6) with the integral extended over its support. Such a motion can be cut off in $x$ within a fixed collar of the original graph, free of the stem. Choose its real nonzero coefficient $\alpha$ as small as necessary by the full inverse series **at this fixed assembly**, so the new restricted $R,b$ in these coordinates still meet the stipulated tolerances. Use these as the new reference pair. All later perturbations are differences from the passive pullback and supported within $U$. This order avoids any need for a common positive separation between the endpoint of the passive term and the onset of a symmetry-breaking perturbation.

If $\|R\|$ and $\|b\|$ are bounded and two such reference pairs are close, (TS5) gives uniform closeness on a fixed smaller perturbation ball, also of all fixed derivatives by Cauchy's formula. This uses the same $D$, or ones uniformly close in operator norm. For convergence through a fixed finite tube family on the small ball one also has strong convergence of the **full** pulled-back totals in $X_0$ before the subsequent small geometry changes: write the global solutions with loads $l_p-P^* D b(D)$ in the unnormalized case. The local part of the load converges uniformly by (TS4)–(TS5). For a fixed deformation use §2 directly. For uniformity over a bounded $C^m$ control ball, $m>1$, the coefficient changes are relatively compact in $C^0$ by the extra derivative and fixed support. Approximate the resulting load set by finite nets and apply the uniform bounds of §2. For a merely $C^1$ ball, (TS5) still gives the stated uniform **local** operator result without requiring any compactness of the controls.

## 5. Order for distant clouds

Use $R_*$ for the unobstructed central opening return on $Y$, $b_*$ for its mixed response on $Y$ to the comparison wave $J_0(kr)$. Take a prescribed tolerance $\epsilon>0$. By focus.md and rooms-oblique-cloud.md the finite unconnected lower cloud with the unit plane can first be chosen so that
$$
       \|R_0-R_*\|+\|b_0/A_{\rm gain}-b_*\|_Y<\epsilon/4 .           \tag{TS7}
$$
Indeed restriction to $U$ and the induced map on test loads are bounded on the larger fixed central truncations used there. The gain is only a scalar for comparing fields. Choose the tube thickness **after** this finite set has been chosen by (TS4), and then take the optional smooth perturbations and the nonzero passive coefficient separately sufficiently small. The total tolerance $\epsilon$ holds for the resulting pulled-back $R$ and normalized $b$. No estimates need to persist as the number or lengths of the tubes grow at fixed thickness. The localized control radius and angular strip in mirror-tree-angle.md can be fixed from the isolated central device before requiring this tolerance. This is why the order of choices closes without assuming a uniform full exterior inverse.
