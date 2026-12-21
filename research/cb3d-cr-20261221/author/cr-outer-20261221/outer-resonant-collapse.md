# Almost zero loss with an exact full doublet and a positive asymmetric volume

## R1. One envelope throughout

Use the single finite envelope selected in D4. Keep it, its true pressure, the exposed face and the impedance fixed. Thus $Z$ is always the same total field for the prescribed unit incident wave. The outer faces have no rotational patch, the envelope need not have the extra $J$ symmetry, the two leading pressure directions are independent on two arcs, and all the actual exterior logarithms are absent. The strict physical cap test (D.1) excludes equality for every allowed buried completion of this envelope.

**Theorem R.** For every sufficiently small $\tau>0$ there is a legitimate smooth completion by a buried wall, with connected chamber $Q_\tau$, for which the following hold simultaneously.

* The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1(Q_\tau)<1=\lambda_2(Q_\tau)
                         =\lambda_3(Q_\tau)<\lambda_4(Q_\tau)
$$
with gaps to the neighboring eigenvalues bounded below independently of $\tau$.
* For the projection matrix $P$ of (O.11) on this actual doublet and for constants independent of $\tau$,
$$
                  \det P\ne0,\qquad \|P\|\le C_1 e^{-c_1/\tau}.
                                                                    \tag{R.1}
$$
* The materials stay bounded in a fixed set and
$$
       |A_\tau\mathbin{\triangle}B_\tau|\longrightarrow 2|B_*|>0,
                 \qquad 0<\Phi(Q_\tau)\le C_2\tau^2 ,               \tag{R.2}
$$
where $B_*$ is a fixed interior domain specified below. In particular these near-zero losses coexist with exact multiplicity, invertible projections and a uniform positive volume difference.

The constructions at different $\tau$ need not follow one smooth path. There is no legal zero limit. In fact the infimum of the loss is zero on this family while every admissible completion of its fixed envelope has strictly positive loss. The constants in (R.1) refer to normalized chamber eigenfunctions, with no uniform positive lower bound for the projection asserted.

## R2. A separated interior domain with a doublet

The negative lobe contains a concentric ball of radius strictly larger than $r_*$ of D4. In that lobe, with origin now at its center for this paragraph, take a small radial deformation of the ball of radius $r_*$,
$$
                        r=r_*(1-\delta n_z^2),\qquad n\in S^2 .
$$
At $\delta=0$ the triplet at one has an orthonormal basis with normal derivatives $a n_i$ for the three respective coordinates and a common real $a\ne0$. This follows from the regular radial degree-one solutions and the simple zero of the radial factor. The first splitting matrix, by the same energy-minus-mass differentiation as O8, is a positive factor times
$$
             \left(\int_{S^2} n_z^2 n_i n_j\,dS\right)_{ij}.
$$
It is diagonal with entries $4\pi/15,4\pi/15,4\pi/5$. The radial shape retains all rotations about the $z$-axis through the center. Its rank-three spectral subspace near one is isomorphic to the original rotation representation by projection in the radial pullback. The invariant line and rotating plane remain separate and the symmetric restricted operator is scalar on the plane. Hence for small positive $\delta$ there is an exact lower doublet separated from the third branch. Rescale the deformed domain about its center by the square root of the doublet eigenvalue to place that doublet exactly at one. Fix $\delta$ sufficiently small that the resulting domain $B_*$ is strictly inside the lobe, with positive distance to the entire exterior and plane $x=0$. Its first eigenvalue is strictly below one and its fourth strictly above.

The pair of doublet normal derivatives winds once up to orientation on the equator of $\partial B_*$. At the round ball the corresponding pair is $(a n_x,a n_y)$ there. Projection onto the near triplet and restriction to the rotating representation, followed by smooth normalization, gives a basis close to the original one. Energy convergence and local smooth elliptic estimates in fixed boundary charts give convergence of the normal derivatives. This preserves nonvanishing and the degree. In what follows keep a pole neighborhood free for a tubular attachment and keep another open patch away from both equator and pole for the three restoring controls. They can be chosen on that patch by independence of the three normal derivative products, as proved in O8.

## R3. The geometry of the buried completion

In the fixed envelope the closed exposed face $\overline\Sigma$ is an embedded smooth disk, with the seam as its boundary, including the attached outer lobe. The entire envelope is a topological ball by the tree attachments of O4 and the small subsequent changes. In the smooth two-sided graph used in the exterior construction, continue the graph $H$ on the negative argument side as already specified. Flatten near the seam by
$$
       u=U+H(A',\theta),\qquad a=A'+H(U,\theta).
$$
Set $v=-U$, $s=A'$. Locally $D$ is $v>0,\ s>-v$ since $x<0$ means $U<A'$ and $B$ is on the side $U<0$. The face $\Sigma$ is $v=0,\ s>0$. The initial part of the buried wall is to be $s=0,\ v>0$, giving precisely $a=H(u,\theta)$ across the seam. These coordinates are independent of the forthcoming width parameter.

Use an inward collar of $\overline\Sigma$ with transverse parameter $v$, equal to the displayed one near the seam. It exists by joining the transverse inward vector field of this chart to the inward normal away from the seam and taking its flow, extending the displayed field in its own chart to retain the exact coordinates on a smaller seam tube. Compactness, transversality and the explicit seam model give a common small width with uniformly bounded metric and inverse. Take the open layer of width $\tau$ in this collar. At the seam its section is $s>0,\ 0<v<\tau$. Round the corner at $(s,v)=(0,\tau)$ inward on scale $\tau$, preserving $s=0$ up to $v=\tau/2$ and $v=\tau$ for $s\ge\tau$ in this chart. For example join the two straight portions by a smooth quarter bend, tangent with constant tangent near the ends, as in O4. The bend may be chosen monotone in both coordinates with the resulting layer of thickness between $\tau/2$ and $\tau$ over every $s>0$. The original right angle at $s=v=0$ remains unchanged.

Join this layer to $B_*$ by one tube of radius $\tau$ from the positive $z$ pole of $B_*$. The facing outer wall is a small smooth perturbation of the spherical wall, away from its original attachment along the $x$-axis. Thus the axial segment exits transversely and has a positive length independent of $\tau$ before entering the layer. Near this point the inward collar direction may be taken along the segment. At the two ends use the transverse graph flattening and the smooth outward flare of O4. The connection changes the inner boundary of the layer only over a disk of diameter $O(\tau)$ on $\Sigma$, and leaves a straight round subcylinder of length bounded below independently of $\tau$. The full layer of width $\tau/2$ is unchanged. This gives an open connected chamber contained in $D$ with boundary consisting of the exposed face and one other open face $I_\tau$ meeting solely at the edge. The added interior piece is a ball connected by one tube to the layer. The buried face is a disk, since an interior disk in the original inner surface is replaced by a tube capped by a punctured sphere.

Define
$$
                   A_\tau=O\setminus\overline{Q_\tau},
                            \qquad B_\tau=M A_\tau .
$$
The chamber closure meets the plane $x=0$ only at the seam, and $Q_\tau$ lies strictly on the negative side. Thus $B_\tau$ contains the entire negative half of $O$ and $B_\tau\setminus\overline{A_\tau}=Q_\tau$. The regular union is $O$, and the common fluid is exactly its connected exterior. The complete boundary of $A_\tau$ is the closed disk $M\overline\Sigma$ joined to the closed buried disk. The layer removes all of the opposite exposed face from that boundary except the seam. The two disks join as one smooth embedded wall because the unchanged graph at $v$ near zero is precisely the prescribed smooth negative continuation. This embedded sphere bounds a connected inside and connected outside. The open bounded material with this full one-sided boundary is its inside, so both materials and their own exteriors are connected. The symmetric difference has volume $2|Q_\tau|$, tending to $2|B_*|$. The small restoring deformations below are supported on the buried interior piece away from the tube and tend smoothly to zero. Thus they preserve every geometric assertion and the volume limit.

## R4. The entire resonant cluster and its pressure projections

First omit the restoring deformations. Each fixed-index Dirichlet eigenvalue of $Q_\tau$ tends to the corresponding one of $B_*$. To verify the upper bound, use compactly supported approximations to the limiting eigenfunctions inside $B_*$. For the lower bound use bounded-energy zero extensions into $D$ and strong $L^2$ compactness. A weak limit vanishes almost everywhere outside $B_*$ since the layer and tube have volume tending to zero and the interior domain tends to $B_*$ off its boundary. Thus the limit belongs to $H^1_0(B_*)$, and the min-max lower bound follows. Interior tests give the actual limiting eigenvalue equations. Along subsequences, normalized eigenfunctions converge strongly also in the extended $H^1_0(D)$ norm since the gradient norms converge to those of the limits.

Choose three fixed smooth compactly supported deformations on a patch of the interior piece disjoint from the pole and the equator as in R2. They are given by a common small ambient diffeomorphism depending analytically on three real parameters near zero, with initial speeds the chosen independent speeds. Place a fixed small contour around one excluding every other limiting eigenvalue. For small $\tau$ the enclosed cluster has dimension two with a uniform gap to the other spectrum. We justify the uniform matrix correction at this possibly split starting cluster.

Use the energy norm on $H_0^1(Q_\tau)$, uniformly controlling the mass norm by inclusion in $D$. On the contour the inverse of the energy-minus-spectral-parameter-times-mass pencil is uniformly bounded from the dual to the energy space. Indeed expansion in the Dirichlet basis gives the bound by $\sup_j\lambda_j(Q_\tau)/|\lambda_j(Q_\tau)-z|$ there. The pullback variation of the two forms is uniformly small for small parameters, with uniformly bounded derivatives through order two, by the common diffeomorphism. Thus the contour inverse and the spectral projection obtained by integrating it against the mass operator have uniform bounds through two derivatives. Start with frames in the unperturbed clusters converging to an orthonormal basis of the limiting doublet. One may obtain these by projecting the two limiting basis functions in ambient $L^2(D)$ onto the extended cluster, then orthonormalizing. Convergence and conditioning follow from the preceding compactness for every orthonormal pair of modes. The resulting frames converge strongly in energy by the same argument. Project the frames into the transported cluster, and mass-orthonormalize by the positive inverse square root of their two-by-two Gram matrix. These operations have uniform derivative bounds in a common parameter neighborhood.

Let $M_\tau$ be the energy matrix minus identity in these frames. It tends to zero at the parameter origin. Its differential there converges to the three-control matrix of O8 on $B_*$. Indeed differentiating the two forms on the fixed initial frames passes to the limit by energy convergence. Terms from varying frames are paired with energy minus mass on a cluster whose two eigenvalues tend to one. They are bounded by a constant times the maximum distance of those eigenvalues to one since the frame derivatives are bounded. Hence they tend to zero. On the limiting domain the differential is exactly the negative matrix of integrated normal derivative products from O8, invertible by the choice of speeds. The uniform second derivative bound now gives a zero of $M_\tau$ at parameters tending to zero. Explicitly, subtract from the parameters the residual multiplied by the inverse derivative at the origin. On a sufficiently small fixed ball this is a contraction with factor below $1/2$ for all small $\tau$ and with center drift tending to zero. This fixes the entire cluster at one, with the strict neighboring gaps preserved.

After this restoration the equatorial pair of normal derivatives retains nonvanishing and the degree of R2 by local smooth convergence on an unchanged patch and energy convergence of the restored subspace. This convergence follows also directly by repeating the compactness argument on the changed domains. Apply the argument of A4 to the actual $g_1,g_2$ of our fixed envelope. It only needs compact speeds in a band of the interior piece around the equator together with the three restoring controls. Indeed the pointwise product relation in the no-derivative alternative holds throughout that band by testing there and in the control patch, and every direction has a zero there with the partner derivative nonzero. Boundary Cauchy uniqueness gives the same contradiction. Thus one or two arbitrarily small further matrix-preserving movements give $\det P\ne0$ if needed. They can be taken to tend to zero in every fixed smooth norm as $\tau\downarrow0$, for example by imposing a bound tending to zero up to the integer order $\lfloor 1/\tau\rfloor$ at each $\tau$. All these changes avoid the straight part of the tube and the whole layer. They are done independently at each $\tau$ and do not require a uniform lower bound for the rank-restoring derivative.

## R5. Small projection entries despite invertibility

Let $\psi$ be any real unit doublet mode after all corrections. Its gradient energy is one. In the middle straight part of the tube write $E(s)$ for the Dirichlet energy downstream of section $s$, toward the layer, including the entire layer. Take a cutoff $\eta$ zero on the interior-piece side of that section and one downstream from $s+h$, with derivative bounded by $C/h$ on the intervening subcylinder. Since the tube is the only connection, this defines a cutoff throughout $Q_\tau$. Testing by $\eta^2\psi$ gives
$$
           \int |\nabla(\eta\psi)|^2-\int|\eta\psi|^2
                               =\int|\nabla\eta|^2|\psi|^2 .
$$
The support of $\eta\psi$ has volume $O(\tau)$. Extend by zero to $\mathbb R^3$. The Sobolev inequality bounds the mass term by $C\tau^{2/3}$ times the gradient term, so it is absorbed for small $\tau$. On the subcylinder transverse Dirichlet Poincaré bounds the mass by $C\tau^2$ times the energy. Consequently
$$
                   E(s+h)\le C\frac{\tau^2}{h^2}E(s).
$$
Taking $h=L_0\tau$ with sufficiently large fixed $L_0$ gives a factor at most $1/2$. Iterating on a straight interval of fixed positive length gives energy $O(e^{-c/\tau})$ throughout the layer.

For either actual pressure component $g_i$ use a lifting $G_i$ equal in the layer coordinates to $g_i$ at $v=0$ times a smooth cutoff in $v/\tau$ supported at $v<\tau/3$ and equal to one near zero. Take it zero elsewhere. It has zero trace on the buried wall by the unchanged width and $g_i|_\Gamma=0$. The fixed true pressure is smooth up to the seam by E and the removal of its logarithms. Hence $\|G_i\|_{H^1}\le C\tau^{-1/2}$. The weak normal trace formula gives
$$
       \left|\int_\Sigma g_i\,\partial_{\nu_Q}\psi\right|
          =\left|\int_{Q_\tau}(\nabla G_i\cdot\nabla\psi-G_i\psi)\right|
          \le C e^{-c'/\tau}
$$
for some $c'>0$ by the same cutoff energy and mass bounds. This is (R.1). It puts no lower bound on the angle between normalized derivative traces and the space of pressure data.

## R6. The actual Robin loss

For any $w\in H^1(Q_\tau)$ with zero trace on $I_\tau$ one has the uniform estimate
$$
          \|\gamma w\|_{L^2(\Sigma)}
                         \le C\sqrt\tau\,\|w\|_{H^1(Q_\tau)} .        \tag{R.3}
$$
Indeed outside the projected mouth of area $O(\tau^2)$ the collar fibers reach the zero wall at a transverse distance at most $C\tau$ in the fixed coordinates. Integrate the one-dimensional zero-endpoint estimate along the fibers using the bounded Jacobians. At the mouth extend by zero across $I_\tau$ in the fixed $D$. This extension is in $H^1(D)$ with the same norm by trace gluing. The fixed-domain trace bound into $L^4(\partial D)$ and Hölder on the mouth give the remaining $C\sqrt\tau$ norm bound. For example the fixed $L^4$ bound follows by integrating the transverse derivative of cutoff times $|w|^4$ in Lipschitz graph charts, using $H^1(D)\to L^6(D)$ and Cauchy–Schwarz, then density.

For a true auxiliary Robin solution $v$ of this stage with one input $g_i$, remove its complex $L^2(Q_\tau)$ projection $e$ onto the exact Dirichlet doublet and put $w=v-e$. Then $\gamma w=\gamma v$, $w$ solves the homogeneous equation in the interior and $w$ is orthogonal to the full doublet in the chamber mass norm. The energy identity
$$
  \left|\int |\nabla w|^2-\int |w|^2\right|
            \le (\|g_i\|_2+\|C\|\|\gamma w\|_2)\|\gamma w\|_2      \tag{R.4}
$$
still holds. In fact testing the original equation with any doublet mode gives zero for the energy-minus-mass pairing because the mode has zero trace. By Hermitian symmetry the opposite pairing vanishes as well, and the projection itself has energy equal to its mass. Thus the energy difference of $w$ equals that of $v$. This avoids applying the same Robin equation to $w$ after removing its resonant component.

We claim $\|w\|_{H^1}\le C\sqrt\tau$. Otherwise choose a sequence with this ratio unbounded and normalize $w$ by its $H^1$ norm. Extend by zero into $D$. By (R.3)–(R.4) the normalized energy minus mass tends to zero. Passing to a subsequence gives weak $H^1$ and strong $L^2$ convergence in $D$. The limit vanishes almost everywhere outside $\overline{B_*}$ by the shrinking layer and tube. It belongs to $H^1_0(B_*)$ because $B_*$ is smooth and separated from $\partial D$. Interior tests on compact subsets of $B_*$ give the Helmholtz equation there. Orthogonality to the restored doublet passes to the full limiting eigenspace by the convergence in R4. Thus the limit is zero. Strong mass convergence and vanishing energy difference contradict the unit $H^1$ normalization. This proves the claim. Consequently $\|\gamma v\|_2=O(\tau)$ for both solutions. The exact loss identity with fixed bounded imaginary part gives $\Phi=O(\tau^2)$. Its strict positivity follows from D1 and the physical Robin equivalence.

In this example $K$ in D1 cannot remain inside $Q_\tau$ as $\tau\downarrow0$. Its fixed interior thickness at the exposed surface is lost. For any interior point of the exposed face away from the aperture and seam there is a distinct buried point at distance $O(\tau)$, so no uniform separated smooth wall chart at that location survives in the limit. The limiting chamber interior of positive volume is disconnected from the exposed face. There is no contradiction with D2. This proves Theorem R.

If desired, one can select a sequence of these legitimate completions with strictly decreasing losses, each no larger than half the preceding one, by taking $\tau$ successively smaller in (R.2). This selection supplies neither a path of compact buried speeds nor a summable sequence of deformations in a chart with a legal limit. The example isolates the loss of exposed-to-buried clearance even under strict spectral and volume tests.
