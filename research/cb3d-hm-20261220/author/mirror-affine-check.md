# Author cross-check of the affine cost on the terminal patches

Checked helix-affine.md, SHA256 0e12da28d740f3eb761a37a5f2b01cac109a52e201181482d9d1f319430b75ff, against the geometric and scattering inputs in mirror-tree.md, mirror-tunnel.md, rooms-oblique-cloud.md, helix-global.md and helix-tunnel.md. This is an author-side check. The optional separate obstruction for nowhere-analytic patches is not used in (Y20). I find no fatal error in (Y20)–(Y23) with the stated sequential choices. Below are details of the pressure lower bound, the location of the continued field and a physical-coordinate verification of the uniform derivative estimate.

## 1. Actual domain of the affine relation

Take $d=e_z$ and $M(x,u)=(-x,u)$. Use the same $k$ and the original plane $p$. The letter $a$ here denotes the satellite radius. Choose $T$ with a fixed free margin beyond all the central material and central surgeries. Beyond that margin the actual material of $A$ lies in $x<-c$, with a fixed $c>0$ by the chosen routing, and $MA$ has the opposite separation. The positive half-annulus in (Y20) is entirely own fluid of $A$, even where some points might belong to the other material. For $|X|>T$, $|x|<c$ is in the unbounded common fluid: increasing the transverse radius at fixed $x$ stays in the strip to infinity. The optional bore is inside the central region. It makes no additional remote positive material for $A$.

If the affine observation is zero on a nonempty open visible patch, shrink to an open subpatch with compact closure in the visible fluid. The fixed-phase data there are the real projection of $\partial_x W$, $W=U_A+V_h$. For $D=W-W\circ M$ the value vanishes on the plane and the normal derivative equals $2\partial_xW$. Thus $\Re(\eta D)$ has zero Cauchy data and is zero on $E$. The scalar $\eta$ is constant, so this is itself a Helmholtz solution. Also $D$ is outgoing since $p\circ M=p$. A purely imaginary outgoing field on the exterior of a ball has zero imaginary flux there, hence zero far field and vanishes by Rellich. Apply this to $\eta D$ and continue through connected $E$. This reasoning uses no equation on a hidden aperture.

On $|X|>T$ put
$$
    \widetilde W(X)=W(X)\quad(x\ge0),\qquad
    \widetilde W(X)=W(MX)\quad(x<0).
$$
The two formulas agree as solutions in the free strip above, not just as values on the plane. This is a single smooth Helmholtz solution in the entire outside of the sphere. Its correction by $p$ is outgoing, since it equals $W-p$ outside a larger sphere containing this finite apparatus. On the exposed negative terminal patches the own-fluid limit from $E$ gives
$$
                   \widetilde W=-h q_A .
$$
Here the reflected evaluation is at a genuine interior point of $G_A$. In particular the determinant $[\widetilde W,q_A]=0$ is exact on these patches for real $h$. The extension uses the free positive side. No solution of a material interior scattering problem, nor an extension of $U_A$ or $V_h$ through a true wall singly, has been assumed.

## 2. Uniform one-ball obstruction

For $v_0=U_0-p_0$ and $\nu$ pointing out of the solid, the exterior annulus integral gives
$$
  \frac{k}{16\pi^2}\int_{S^2}|F_a|^2
       =\Im\int_{|\xi|=a}\overline{v_0}\,\partial_\nu v_0
       =-\Im\int_{|\xi|=a}\overline{p_0}\,q_0 .
$$
The minus sign in the last expression comes from $v_0=-p_0$ on the wall and the plane flux is zero. Rellich and the nonzero wall data of $v_0$ give strict positivity on the left. In particular $[p_0,q_0]$ cannot vanish identically. The pressure has no azimuthal dependence about **the incident direction** by uniqueness of the isolated ball experiment. It is real analytic in the sphere variables. For example the factorial decay of the plane Legendre coefficients from the Rodrigues integral persists under the at-most-linear growth of the outgoing sphere DtN multipliers. On a fixed complex neighborhood the Legendre polynomials grow at most exponentially by the recurrence. No nonresonance hypothesis is used here.

Suppose the map (Y21) vanishes. Real analyticity on the connected sphere extends the identity from the open hemisphere. Fix a latitude $t=d\cdot\xi$, $|t|<a$, with $q_0(t)\ne0$. Use the transverse factor of $v$ as first longitude direction. With $\zeta=e^{\mathrm i\ell}$ the two conjugate terms in the determinant contain $e^{\pm \mathrm i b(\zeta+\zeta^{-1})}$, $b=k\sqrt{a^2-t^2}|v-(v\cdot d)d|/2>0$, times Laurent polynomials and nonzero scalar factors. The plane contribution is constant. Conjugation on the unit circle of a Laurent polynomial replaces each coefficient by its conjugate and reverses its power, so this is a holomorphic identity on $\mathbb C^*$. On the two imaginary rays at infinity the growing exponentials force both polynomial coefficients to vanish in turn. Thus $P$ vanishes on every such latitude, hence on an open part of the sphere by the flux observation. Analyticity gives zero as a sphere restriction. Now the same flux gives $\lambda=0$.

For fixed degree $m$ normalize the domain by $(|\lambda|^2+\|P\|_{L^2(S_a)}^2)^{1/2}$. Hemisphere integrals vary continuously in their pole and in $v$ on the compact set $|v\cdot e_x|\ge\delta/2$. This set is separated from the incident axis. Compactness of the normalized finite-dimensional domain therefore gives a lower bound $c_m>0$. If $q$ is the pulled-back pressure after division by the central incident phase, the operator difference is bounded by $C_m\|q-q_0\|_2$ in that norm, by equivalence of supremum and $L^2$ norms on fixed-degree sphere restrictions. Thus for sufficiently small pressure error,
$$
 \|[\lambda p_0+e^{ikv\cdot\xi}P,q]\|_{L^2(\mathrm{hemisphere})}
            \ \ge\ \tfrac12 c_m (|\lambda|^2+\|P\|_2^2)^{1/2}.
$$
This is the needed uniform inequality even for polynomials whose coefficients grow. It does not place a norm on the nonunique ambient extension of a sphere polynomial.


## 3. Expansion and the pressure on at least one genuine end

Suppose the first norm in (Y20) is $\le C_0R^D$ with $C_0$ fixed. A radial cutoff supported outside $T+1$, equal to one beyond $T+3$, gives an outgoing field equal to $\widetilde W-p$ on the outer side. Its $(-\Delta-k^2)$ source is supported in a fixed annulus and has $L^2$ norm $O(C_0R^D)$ by the interior gradient estimate there, using evenness for the whole annulus. Free convolution is exact by outgoing uniqueness. For $r_j=|X_j|$, $v_j=X_j/r_j$ and bounded $z$, the kernel after removing $e^{ikr_j+ikv_j\cdot z}/r_j$ is
$$
   (1+2w v_j\cdot z+w^2 z\cdot z)^{-1/2}
       \exp\left(ik\frac{\sqrt{1+2w v_j\cdot z+w^2 z\cdot z}
                                  -1-wv_j\cdot z}{w}\right),
       \quad w=r_j^{-1},
$$
apart from the fixed $1/(4\pi)$. The singularity at zero is removable, with a uniform analytic neighborhood in $w$ for $|z|$ in the required compact range. The coefficient at order $l$ has polynomial degree at most $2l$ in $z$. This follows because a distance correction of order $w^b$ in the exponent has degree $b+1$ with $b\ge1$. Integration of the truncated expansion at $z=\xi-\eta$ against the source absorbs $e^{-ikv_j\cdot\eta}$ in the polynomial coefficients. For $m'=D+2$ the uniform remainder in the field is $O(R^{D-m'-2})=O(R^{-4})$. One can use $\deg P_j\le2(D+2)$. This is a finite-degree statement about the comparison forced by a polynomial field bound. There was no truncation of the physical incident or scattered data.

The same exact convolution gives a bound $C(1+R^D)$ on the gradient of the whole continued field in the local shell. Thus moving the observation points by $\le R^{-D-2}$ costs $O(R^{-2})$ even for that bound. Compare the **field before restriction** between the two points, then restrict its polynomial model at the original points. Otherwise a large polynomial multiple of $|\xi|^2-a^2$ would not be controlled by the sphere norm. We conclude that
$$
  \widetilde W(X_j+\xi+\Delta_j(\xi))/p(X_j)
      = p_0(\xi)+e^{ik v_j\cdot\xi}P_j(\xi)+o(1)
$$
uniformly on the designated hemispheres. All $v_j$ obey the necessary margin since $x(X_j)\le-\delta R$ and $r_j\le2R$.

Here one must use the pressure of the **own** problem on the **negative** list. It follows directly from the same proof of (Y15) as for the other list. The germ discrepancy has Hilbert-sum norm $o(\sqrt N)$ and the isolated fixed-radius pressure map from the germ energy space is bounded in $L^2$ by the local Dirichlet regularity estimate for the total. Terminate each tube at the opposite pole, leaving a free neighborhood of the designated hemisphere at that fixed $R$. The shrinkage and smoothing steps preserve the pressure estimate there to arbitrary tolerance. In detail, at fixed $R$ the strong convergence of totals in §5 below holds uniformly in the small central graph family by subsequences. On a collar of the retained patches, smooth-ball Dirichlet regularity gives convergence of pressures since the local domains are unchanged during shrinking. Under smooth small changes use the fixed charts there, uniform local $H^2$ bounds and trace compactness. After optional drilling the leaf patches remain unchanged. These comparisons permit making the whole added error at most one in Hilbert-sum norm, and the final point displacements as small as just required. Consequently some negative hemisphere has the pressure estimate of §2 with error $o(1)$ after phase division. That pressure has bounded $L^2$ norm. On this same hemisphere the displayed field remainder contributes $o(1)$ to the determinant norm. The lower bound in §2 applies with $\lambda=1$ and contradicts exact zero from §1. This proves the first inequality of (Y20).

## 4. Disconnected geometry and arbitrary derivative traces

For (Y23) first use the negative disconnected list. The solution of the exact central-and-balls incident system has bounded central germ in $H^1$ on any fixed larger ball and Hilbert-sum norm $O(\sqrt N)$ at the balls. Indeed in the notation of helix-global.md the central-to-list and list-to-central transfer norms are $O(\sqrt N/R)$ and the ball-to-ball norm is $o(1)$. For the latter norm one must use (DC1) as in (DC8), taking the negative block of the full scalar matrices and approximating the continuous operator family by a finite partition in direction. The nonoscillatory Hilbert–Schmidt bound alone gives only boundedness. The full-ball, rather than even, version follows from the same fixed-source estimates with the full-sphere DtN. The isolated central response is uniform under the central controls by smallness of the pullback form or compactness of the $C^1$ closure and uniqueness. Taking the larger ball to include the observation annulus proves the unperturbed part of (Y23) there.

For a unit ambient velocity the individual boundary loads $-h q_A$ have $H^{1/2}$ norm bounded at the center and Hilbert-sum norm $O(\sqrt N)$ on the balls. In fact the total fields have local $H^2$ bounds by the same germ norms because they have zero trace and solve the homogeneous equation on the wall side. The central family has uniform $C^{1,1}$ charts from the specified $C^2$ bounds. The isolated balls have fixed radius. Multiplication by $B\cdot\nu$ is a bounded multiplier on these $H^{1/2}$ trace spaces, since its local Lipschitz norm is uniformly bounded. In the difference quotient integral in two surface dimensions the error kernel from the multiplier is dominated near the diagonal by a fixed multiple of $|u-u'|^{-1}$.

For clarity, let $Z_0,Z_j$ be the isolated outgoing Dirichlet solutions with these traces on the central component and on ball $j$. Their compact annular sources from (DC6) obey the same norm bounds by a trace lift and the isolated zero-trace inverses. Write $b_0$ for the sum of the ball solutions observed at the center and $\mathbf b$ for the list of germs from $Z_0$ and all other balls at each ball. Then
$$
          \|b_0\|=O(1),\qquad \|\mathbf b\|=O(\sqrt N).
$$
For $b_0$ this uses $O(\sqrt N/R)$ times $O(\sqrt N)$, with $N\asymp R$. For the ball-to-ball part of $\mathbf b$ even the nonoscillatory scalar matrix $C/r_{ij}$ has bounded operator norm by its bounded Hilbert–Schmidt norm. The new germs from which to produce the outgoing corrections that cancel the other germs on each wall satisfy
$$
       H=b_0+\mathsf C_R\mathbf G,\qquad
       \mathbf G=\mathbf b+\mathsf D_R H+\mathsf T_R\mathbf G.
$$
Thus $\mathbf G$ is given by inverting $1-\mathsf T_R-\mathsf D_R\mathsf C_R$ on $\mathbf b+\mathsf D_R b_0$. This yields $\|\mathbf G\|=O(\sqrt N)$ and $\|H\|=O(1)$. Superpose the $Z$ fields and the isolated scattering responses to these germs. At each component the external sum from other components is exactly canceled on the wall by the local scattering response. The remaining trace is the prescribed derivative trace, so this is $V_h$. On the central free annulus the sum equals $Z_0$ plus the central response to $H$, including $H$ itself. This proves the desired $O(1)$ bound. This argument does not require a uniform bound on pressures near the contact on a connected tube.


## 5. Limiting argument for the velocity estimate

Here is a direct physical-coordinate version that also handles varying $C^2$-bounded central graphs. Fix $R$ first and a truncation ball $K_R$ with a free spherical margin enclosing the entire assembly. Each zero-Dirichlet energy space is a closed subspace of $H^1(K_R)$ by zero extension into the material. In this space the form $a$ and the corrected plane load on the sphere are the same for every geometry. Its real part bounds the squared energy up to compact volume and spherical $L^2$ errors as in (TS3).

In a limiting step pass to a subsequence of central controls converging in $C^1$ to a $C^{1,1}$ graph, retaining the strict geometric margins by the smallness conditions. The following two properties hold.

1. A weak energy limit vanishes almost everywhere in the limiting material. In the connection limit, compact interior sets of the original solids are eventually included, up to the harmless motion of the central graphs. For the bore limit, exclude the limiting core arc, a volume null set. For the fixed-geometry small smooth perturbation limit use interior compact sets again. Hence each limit belongs to the limiting zero-trace space by the trace theorem.
2. Every limiting energy test is a strong limit of admissible tests. First take a smooth test separated from the limiting material. Such tests are dense in the zero-trace space without constraining the sphere trace: near the inner boundary flatten, use the zero extension, translate a little toward the fluid and mollify, while near the outer sphere use ordinary smooth approximation with no zero condition. For the bore and smooth limits the separated tests are eventually admissible. For added connections in the fluid use the logarithmic cutoffs of the fixed finite tree curves in mirror-tree-stability.md §2. Their gradient tends to zero in $L^2$ and they kill the thin added support for every fixed separated test. A diagonal approximation gives the assertion.

By the compact lower-order estimate these properties and uniqueness at the limiting connected own exterior give uniform inverse bounds along the step, by testing a hypothetical weak unit sequence of vanishing residual against the recovery tests. The base totals $U_j$ therefore converge weakly to $U$. They converge strongly as well: use $U_j-u_j$ as test, where $u_j$ strongly recovers $U$. This difference is weakly zero, so the fixed load and $a(u_j,U_j-u_j)$ tend to zero. The real-part estimate and compactness yield strong convergence. This proof does not require the new test space to be a subspace of the old one when central graphs vary.

Now suppose the desired observation bound fails along a sequence of unit smooth ambient velocities $B_j$. Before cutting them off, take a diagonal subsequence converging locally uniformly to a global unit-bounded Lipschitz ambient extension $B_\infty$, with derivatives converging weak-star on bounded sets. One can pass the norm bound to this limit by weak-star lower semicontinuity. Multiply by a common smooth cutoff equal to one near all material, zero on the positive observation annulus and near the outer sphere. The uniform separation from the measurement region and the outer sphere permits a fixed multiplier bound. For example near the observation region the cutoff can be taken one for $x\le-c/2$ or for the radial range of the central material, and zero for $x\ge0$, $|X|\ge T$. Multiply further by a radial cutoff near the outer truncation. Denote the cut fields by $B_j^c$.

The material derivatives have zero trace on the genuine material walls and lie by zero extension in the same subspaces. Their variational right-hand sides are exactly the form derivatives in helix-affine.md §4. Indeed differentiation at zero of $\det(I+tD B_j^c)(I+tD B_j^c)^{-1}(I+tD B_j^c)^{-T}$ gives $(\operatorname{div}B_j^c)I-D B_j^c-(D B_j^c)^T$. The sphere load does not change and the derivative of the form moves to the right with the negative sign. Boundedness of those derivatives in energy follows at this fixed $R$, uniformly over the limiting step, from the base bounds and the uniform inverse there. For each strongly convergent recovery test the products of the gradients of $U_j$ and the test converge strongly in $L^1$. The same holds for their undifferentiated products. Weak-star convergence of $D B_j^c$ now passes the entire right-hand side to the limit. Thus the material derivative has the correct weak limit. No pressure estimate of the moving thin walls is required.

On the limiting fixed $C^{1,1}$ or smooth exterior the field obtained by subtracting $B_\infty^c\cdot\nabla U$ from that material derivative has the outgoing equation and trace $-(B_\infty\cdot\nu)q$. For smooth velocities this follows directly by differentiating the equation on compact fluid sets and using the zero material trace and the tangential derivative of the zero trace. The subtracted product is locally in $H^1$ up to the wall by $H^2$ regularity. For Lipschitz velocities mollify and use dominated convergence for the differentiated products and strong convergence of the limiting material right-hand sides. This also proves that the Eulerian solution does not depend on the cutoff away from the walls. In particular the velocity used in the limiting observation bound is the original $B_\infty$ of norm at most one. A bound stated for smooth velocities extends to this one by the same mollification.

On the observation half-annulus the cut velocities are zero, so the material and Eulerian derivatives agree exactly there. Compactness in volume gives strong convergence of the observed fields. This excludes a violation of the limiting bound with any fixed positive additional margin. At the next step use the same argument about the fixed new geometry. If a limiting central graph is only $C^{1,1}$, the preceding bounds either apply directly by the compactness proof on the closure or by approximation by the admissible smooth central graphs in $C^1$. Thus the shift of each bound can be taken to be a fixed additive margin, and a fixed finite number of sequential steps leaves the bound independent of $R$. One cannot make this conclusion just from a fixed-$R$ uniform bound for the full variational inverse.


## 6. Quantifiers and result

Fix the cloud family obeying (DC1), the positive cone margin and the fixed center, radius, wavenumber and control bounds. For any specified degree of polynomial price, take the field exponent larger by one. The one-ball constant associated to the resulting fixed degree may be extremely small, but is strictly positive **before** taking $R$ large. The threshold in $R$ concerns sufficiently large members of the family with the prescribed asymptotics. It does not claim a universal convergence rate for unrelated families that only satisfy (DC1) qualitatively. At each fixed sufficiently large $R$ take the connections thin enough, then allow sufficiently small smooth perturbations, with the bore if used chosen after the stem is fixed. Impose the displacement accuracy for the larger field exponent as well. The fixed extra margins of §5 give constants $C_1,C_2$ independent of $R$ with
$$
           \|W-p\|_{\rm obs}\le C_1+C_2\|B\|_{W^{1,\infty}}
$$
for every smooth real extension with the prescribed trace. The first bound of (Y20) at exponent $D+1$ forces the infimum to be at least $(R^{D+1}-C_1)/C_2>R^D$ for all sufficiently large $R$. Existence of extensions follows from tubular charts on each fixed smooth material. No attainment of the infimum is needed.

The conclusion gives an arbitrarily high prescribed polynomial cost with sequential choices or the corresponding diagonal statement. It does not prove that cancellation is impossible on a given arbitrary fixed member. It uses the full real-velocity trace, the single unit plane both in the pressure estimates and in the continued field, and a visible patch in the unbounded common component. The claims do not carry over by this argument to hidden common fluid, a modified incident mixture, approximate cancellation, or unrestricted nonlinear changes of shape.
