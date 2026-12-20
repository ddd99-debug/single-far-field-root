# Exact simultaneous nodal loops accumulating at the exposed edge

HM author proof. This refines the choice of the **same** apparatus in helix-limit.md and helix-tunnel.md. We solve the projected face equation on a whole open collar, allow the field itself to have infinitely many exact complex zero loops on that graph, and test the remaining quadrature there. The loops are not physical matching of open sheets.

## 1. Statement and choices

At every fixed physical $k,d$, in either the original tree or the connected positive room construction with the prescribed plane, one can obtain the full smooth helical jets and the following properties on a **single finite** apparatus. We use the mixed solution divided by its positive gain, with the original plane unchanged, and dimensionless rim radius one. Set $\delta=|u|-1$, $e_\ell=(\sin\ell,\cos\ell)$ and
$$
 F(\delta,X,\ell)=\delta^{-2}e^{-\mathrm i\ell}
           U_{\rm mix}(\delta X,(1+\delta)e_\ell),\qquad
 R(\delta,\ell)=\Im F(\delta,X_*(\delta,\ell),\ell),               \tag{Y24}
$$
where $X_*$ is the unique root of $\Re F=0$ near $-1$ from (LC1)–(LC3). The graph of the true unused outer face can be set to $f_{\rm ext}=-\delta X_*$ throughout a collar. Hence its reflection solves that real projection there, and $R$ is smooth and flat at $\delta=0$. This location-dependent projection is **not** used as (8).

There are disjoint decreasing radial bands tending to zero, in each of which $R$ has a simple zero $\delta=\delta_j(\ell)$ for every $\ell$, with opposite nonzero signs on the two bounding circles. Each zero gives a closed real analytic loop of exact zeros of the complex mixed field on the reflected face. These zeros are regular of real rank two. On this apparatus **no** smooth choice of exterior graph with the prescribed first-order contact can solve (Y12) on any full collar, even leaving all higher jets open. Indeed on the connected open collar of $X_*$ the real function $R$ is analytic away from the rim, has nonzeros at arbitrarily small radii on each meridian, and cannot vanish on any open subset. The zeros on every fixed meridian obey the additional summability constraint of §5.

The mixed domain, disk, room equations, physical lower bounds and complete-wall requirements are exactly those of the earlier proofs. No other incoming wave is included. The tree is finite and fixed **before** the following iterations. This version drops $J$ symmetry. We do not require that the projected exterior sheet be nowhere analytic. It is analytic off the circle. The apparatus has no global rotational symmetry by the protected interior strip and geometry. A separate choice of flat departures from this exterior graph can be used to exclude every infinitesimal rigid patch, as discussed below.

## 2. A finite target allowed by the annular estimates

Use the **free** coefficients $a_i$ relative to the model (Y1), before the triangular change. At a step with highest index $j>K$, instead of zero one can set $a_j$ to any specified bounded trigonometric polynomial while keeping all earlier coefficients at their current values, provided they too are prescribed trigonometric polynomials, zero through $K$. Only fixed finite lists are used in a step. As before the cost in shifted $C^{d_j}$ can be made arbitrarily small, with any positive summable strip allocation. The same is true of **resetting** $a_j$ to zero, whether or not higher indices have already been controlled. A reset makes no assertion on the higher rows.

Here is the check of this modification. Apply the same triangular map (HT2) without dots to the targets, and subtract the resulting target array from the outputs of (Y5). Through index $j-1$ these residuals initially vanish and at index $j$ they are bounded in every fixed norm on the strip. All ten low coefficients still have zero target. At later substeps (Y8) applies to the residuals. In the estimate (HT3) all allowed nonzero earlier targets start strictly above 14, so the estimate of §3 of helix-limit.md using the first ten low rows and (HL11) remains valid. The possible principal discrepancy at substep zero now starts at least at $\nu_{K+1}$, sufficient for that estimate. The polynomials in (Y6) can include the fixed finite target norms. Subtracting their shifted values does not change the derivative, (Y7) for changes, or (Y11). The tail bound is applied to the difference, both terms individually bounded before taking the tail. The same proof therefore gives the required correction. Moreover, if the starting graphs have common bounds at every fixed differentiability order on the retained strip, the choices and the final bounds in every such order can be made uniform for bounded coefficients in a fixed finite list of trigonometric polynomials. In (Y4) only finitely many starting norm bounds are needed to choose $R_0,B$. All higher fixed-order bounds follow afterwards by (Y10) and the super-polynomial decay (Y8). There is no need to differentiate the chosen inverse with respect to a target parameter.

## 3. Producing a stable loop

Choose large consecutive indices
$$
      a=3m+2>K,\qquad b=a+1,\qquad
      \nu=\nu_a,\qquad \nu_b=\nu+4/3,\qquad \gamma=4/3 .
$$
Here $a,b$ are indices only. Both exponents are nonintegral and both $\phi_i(\pi/4)\ne0$ for $i=a,b$. For each real $0<\epsilon\le1$ prescribe zero differences below $a$ and
$$
 a_a(\ell)=e^{\mathrm i\ell}\,
              \epsilon(\cos\ell+\mathrm i)/\phi_a(\pi/4),\qquad
 a_b(\ell)=-\mathrm i e^{\mathrm i\ell}/\phi_b(\pi/4).
                                                                    \tag{Y25}
$$
Begin with exact zeros up to $a-1$. Implement §2 twice with fixed small budgets independent of $\epsilon$. The resulting family has common finite-order bounds. Evaluate the fields along the original model zero surface
$$
                x=-(\varrho^2-1)/2,\qquad \varrho=1+\delta .
$$
In the coordinates of (F28) this is $\xi=1,\eta=1+\delta$, hence $t=\sqrt2\,\delta$, $\theta=\pi/4$. Indeed $S=\xi+\eta-2=\delta$ and the other straight coordinate $\xi-\eta=-\delta$. The model vanishes exactly here and the flat pullbacks change no asymptotic terms. Write $t_0=\sqrt2\,\delta$ and $X_0=-1-\delta/2$. The finite expansion of focus-jets.md §3 and (Y25) give
$$
 \frac{\delta^2}{t_0^\nu}F(\delta,X_0,\ell)
  = \epsilon(\cos\ell+\mathrm i)-\mathrm i t_0^\gamma
     +O\!\left(\epsilon t_0+t_0^{\gamma+\kappa}\right),           \tag{Y26}
$$
for some fixed $0<\kappa<1$, also with one $t_0\partial_{t_0}$ or angular derivative on the error. In detail the factor $\varrho^{-1/2}$ contributes relative $O(t_0)$; the straight potential starts at relative two, no step-one term or logarithm is forced. Take the strip weight strictly between $\nu_b$ and $\nu_{b+1}$, for example $\nu_b+1/4$. The uniform finite graph bounds just proved give uniform remainder estimates with the derivatives used here. No asymptotic term of an unprescribed lower order is being discarded. All constants in this step may depend on $a$.

These finite-stage fields already have a unique smooth-for-$\delta>0$ projected root near $-1$ on a common interval $0<\delta<\delta_0$: use the leading real quadratic term and Taylor bounds as for (LC2). Write
$$
 F(\delta,X_*,\ell)-F(\delta,X_0,\ell)
                         =(X_*-X_0)\,D(\delta,\ell)
$$
with $D$ the averaged $X$ derivative along the interval. Its leading term is a fixed real $c_*\ne0$, with error $O(t_0)$ and the same differentiated bounds. Indeed $F$ tends to $c(1-X^2)$ with that rate in fixed low derivative norms, and implicit differentiation gives $X_*+1=O(\delta)$ and the same bounds for the indicated derivatives. Thus
$$
 \begin{split}
 \frac{\delta^2 R}{t_0^\nu}
     &= \epsilon-t_0^\gamma+O(\epsilon t_0+t_0^{\gamma+\kappa}),\\
 \frac{\delta^2(X_*-X_0)}{t_0^\nu}
     &=-\epsilon\cos\ell/c_*+O(\epsilon t_0+t_0^{\gamma+\kappa}).
 \end{split}                                                     \tag{Y27}
$$
In the first equation the subtraction is $\Re F(\delta,X_0,\ell)\Im D/\Re D$ before the common scaling. All these operations preserve the stated error estimates with the indicated differentiations. On the band
$$
                 \tfrac12\epsilon\le t_0^\gamma\le2\epsilon
$$
the first scaled quantity divided by $\epsilon$ tends uniformly to $1-t_0^\gamma/\epsilon$ with its logarithmic radial derivative as $\epsilon\downarrow0$. Its derivative is strictly negative and the endpoint signs are opposite for small $\epsilon$. The second quantity has nonconstant angular values, e.g. compare $0,\pi$ at the middle radius. Choose such an $\epsilon$ after the uniform estimates. The simple zero curve exists by the implicit function theorem, is periodic by uniqueness and is analytic since the field is analytic at these interior points. Its rank as a complex zero of the original field is two by the nonzero real $X$ derivative and the nonzero derivative of the second component along the first zero graph. The change of coordinates for positive $\delta$, phase multiplication and normalization do not change this rank at a zero.

## 4. Preserving all the loops

Choose $a$ initially just above $K$ with the required residue, using zero steps for the intervening rows. Each successful band in §3 lies strictly off the rim. At that fixed band the inequalities for sign, derivative and angular nonconstancy have positive margins. All persist throughout some shifted $C^{P_0}$ graph neighborhood of the current graph in our chart. Indeed the mixed inverse varies continuously in the low norm by (F16) or (TS5), giving local energy convergence in the pulled-back chart. On compact subsets of the open fluid this gives convergence in all fixed derivative orders in physical coordinates by interior Helmholtz estimates. The projected root and its first derivatives then vary continuously wherever used in these strict conditions. The neighborhoods, and their radii, need not be uniform as the bands shrink.

After recording the band, reset row $a$ to zero, then row $b$ to zero (the latter may have changed arbitrarily during the first reset). Add the zero row $a+2$. Now apply §3 at $a+3$ with the new family, taking the next band inside half the preceding inner radius. After each recorded band require the sum of all future costs to be less than half its neighborhood radius. For example at step $n$ bound the shifted cost by $2^{-n-3}$ times the minimum of one and all the preceding radii and the initial low-ball margin. Choose summable shift losses and shrinking upper bounds for the first annulus scale at each step. This is permitted because §2 allows arbitrarily small costs at the specified order, including for resets. The sequence of required derivative orders still tends to infinity; each index is used only a bounded number of times. The convergence and flatness proof in helix-limit.md §5 applies. At the limit all coefficients vanish and every band has its strict inequalities. The angular dependence of the real projected root on each of these bands survives.

The projected exterior graph is smooth to the rim, has the prescribed jets by (LC1)–(LC3), and can be spliced into the unused collar with arbitrarily small low norms by restricting its width. It cannot have a nonzero infinitesimal rigid symmetry on any open patch in the projected part. Indeed its tangency identity extends by real analyticity to the whole connected thin open annulus. All jets of this identity at the rim then vanish for the model paraboloid as well. The model identity is analytic, hence holds on a model patch. Substituting $f=(y^2+z^2-1)/2$ in the tangency identity of guide-iteration.md §5, the cubic terms force $\omega_y=\omega_z=0$, the remaining linear and constant terms give all translations zero, leaving only rotation about $x$. Such a rotation would require angular independence throughout, which the bands rule out. In the splicing interval use arbitrary sufficiently small smooth changes away from the retained annulus, with the Baire construction of mirror-tree.md. These leave the mixed problem fixed. This gives the nonrotation option **without** moving the projected sheet itself.

The resulting exact loops are therefore present on the chosen actual reflected face in the mixed fluid, and the second component is nonzero on the two bounding circles of each retained band. Shrinking the splicing collar can drop finitely many outer bands. The selected loops do not exhaust the zeros. In fact the opposite signs in each band in the same radial order force at least one more zero on every meridian in each gap by continuity, without a simplicity assertion for those zeros. On any competing smooth face with the same edge and slope its rescaled $X$ tends uniformly to $-1$, so even a full local zero collar must equal the unique projected graph there. No such choice works. The checks (Y13) or (Y19) and (Y14) apply independently. In particular the loops are not asserted to be nodal curves for the true solution of the complete single-obstacle problem.

## 5. A limit on accumulating zeros

Fix a meridian. At that point of the rim the reflected model ray is normal into the true mixed fluid from the Dirichlet wall. The mixed field defined on the $3\pi/4$ sector extends by Neumann reflection across the visible mirror to the double sector. In an ambient real neighborhood of the rim point this contains the half-neighborhood on the fluid side of a smooth continuation of the original Dirichlet wall through the edge. To check this, for $x<0$ the original side is $x<f$ at $r<1$, and all $x<0$ are available at $r>1$ locally. For $x>0$ just the part $r>1$ of the continuation $x<f_{\rm ext}$ is needed and is available by reflection. At $r=1$ the same inclusion follows directly. The extended field is smooth to this one-sided neighborhood by the all-order estimates and evenness of the analytic model. On the continued part the trace need not vanish.

Use tangent-disk.md §2 on this smooth side with the analytic model curve
$$
        (\delta X_0,(1+\delta)e_\ell),
$$
and real transverse displacement $u$ in the $x$ direction. Both real components after constant meridian phase removal extend holomorphically in $(\delta,u)$ on
$$
                  \Re(1/\delta)>C,\qquad |u|\le K|\delta|^2
$$
for fixed $K$ with $C$ large. Their difference from the corresponding analytic model has every-order flat bounds there, including the first displacement derivative. Indeed the Green boxes of that proof use only the fluid side and finitely many smooth Taylor bounds at each prescribed order. The model is a genuine Helmholtz solution with all these jets. The real component at $u=0$ is therefore flat, and its derivative is $c_*\delta+O(|\delta|^2)$, $c_*\ne0$, uniformly for the displayed displacement range. On the displacement circle the linear term dominates all other terms for large $C$. Rouché's theorem gives a unique simple root holomorphic in the disk variable $\delta$, and the same estimate on circles $|u|=|\delta|^b$ for arbitrarily large $b$ shows its uniform flatness. On the real interval it equals $\delta(X_*-X_0)$. Substituting in the second component and dividing by $\delta^2$ gives a bounded holomorphic continuation of $R$ to this tangent disk.

If not identically zero, its distinct positive zeros tending to zero must satisfy
$$
                             \sum_j\delta_j<\infty .                \tag{Y28}
$$
Indeed map the tangent disk affinely to the unit disk, so for those real zeros near the endpoint $1-|z_j|=2C\delta_j$. Divide out a possible finite order at the center. For any finite list divide the bounded function by the product of the corresponding disk factors $(z-z_j)/(1-\bar z_j z)$. The quotient has the same upper norm bound by the maximum principle on circles tending to the boundary. At zero this bounds $\sum -\log |z_j|$ independently of the finite list, proving (Y28). The nonzero signs on the constructed bands guarantee the nonidentity for every meridian. In particular these accumulating loops cannot be promoted to an open common wall by the identity theorem. An accumulation violating (Y28) on each meridian would force the **local** equation, still leaving all other faces and remote pressures to be paid.
