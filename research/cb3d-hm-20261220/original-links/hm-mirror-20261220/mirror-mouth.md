# A generic smooth opening excludes every frequency in the long entrance test

HM95 author proof. The result concerns the same infinite entrance limit as [guide-length.md](../hm-20261220/guide-length.md), with an arbitrary bounded smooth planar disk in place of the circle. The two local proofs used here are [the first nonzero edge term](mirror-mouth-edge.md) and [the oscillating shape test](mirror-mouth-probe.md).

**Theorem.** In the space of bounded $C^\infty$ planar disks with the smooth boundary topology, there is a residual set of openings $D$ with the following property. At every $k>0$ and for every real unit transverse direction $d$, the function $p(u)=e^{ikd\cdot u}$ does not belong to the entire complex space of limiting traces in (N1) below. This includes cutoff frequencies, allowing a free integration constant in every cutoff channel. The exclusion already holds before the bottom flux requirement $\Im(v,u_0)=0$.

The same assertion holds on a residual set **within** the space of disks invariant under the prescribed transverse reflection $J_{\rm ref}(y,z)=(-y,z)$. It uses all modes and directions even in this restricted family.

Consequently for such a $D$ and each compact positive frequency interval there are $H_*,\delta>0$ such that the steps of guide-length.md with this opening, any $H\ge H_*$ and any of its allowed terminal caps satisfy
$$
 \operatorname{dist}_{L^2(D)}(e^{ikd\cdot u},\mathcal P)\ge\delta
$$
for every frequency in the interval and every unit $d$. Here $\mathcal P$ consists of the primitive traces of the whole oblique kernel. For each fixed compact band the same length and gap bounds can be chosen throughout a sufficiently small $C^1$ normal graph neighborhood of the selected opening, within the smooth class. An exceptional meagre set of shapes is allowed for the simultaneous all-frequency assertion.

## 1. Exact space at the open end

Write $A_D=-\Delta_D$ with Dirichlet condition and $B=(A_D-k^2)^{1/2}$, taking the negative imaginary branch on propagating modes. Let $O,Z,C$ be the spectral subspaces for eigenvalues strictly below, equal to, and strictly above $k^2$ respectively. The trace space $X$ has squared norm $\sum_j\sqrt{\lambda_j}|v_j|^2$ in the Dirichlet eigenbasis. Write $E$ for zero extension and set
$$
 M=E^*\sqrt{-\Delta_{\mathbb R^2}-k^2-i0}\,E,\qquad
 K v(u)=\int_D\frac{e^{ik|u-u'|}}{2\pi|u-u'|}v(u')\,du'.
$$
Use $T=(M+B)^{-1}:X'\to X$. This inverse exists. Indeed the extension by zero of the harmonic cylinder lifting with homogeneous side shows that $X$ embeds by zero extension into $H^{1/2}(\mathbb R^2)$, by the energy calculation in [mirror-hm95.md](mirror-hm95.md) §2 with general transverse eigenfunctions. Thus $M$ is bounded as a form. Its real part is nonnegative. Its imaginary part on nonzero data is strictly negative because the Fourier transform of a compactly supported function is entire and cannot vanish on the propagating disk. The real part of $B$ controls $X$ on $C$. A finite-rank addition gives coercivity, and strict imaginary part gives injectivity before addition. The weak form is therefore invertible.

Use incoming amplitudes $w\in O$ for the field $V$ and an arbitrary $z\in Z$. Label projections by subscripts. Define
$$
 \begin{aligned}
 v&=2T B w,\\
 u_{0,O}&=B_O^{-1}(2w-v_O),\qquad
 u_{0,C}=-B_C^{-1}v_C,\qquad u_{0,Z}=z,\\
 G(D,k,w,z)&=u_0-Kv .
 \end{aligned}                                                     \tag{N1}
$$
At a noncutoff frequency this is exactly the range with $v=2T w_{\rm load}$, $G=B^{-2}Mv-Kv$ and $w_{\rm load}\in O$, since $w_{\rm load}=Bw$ is arbitrary on $O$. At cutoff $B^2u_0=Mv$ still holds, including the zero component of $Mv$ on $Z$. The use of a free $z$ avoids inverting a zero root.

There are physical fields on a junction with negative half-space $x<0$ and infinite duct $x>0,\ u\in D$, including the open aperture. Let
$$
 W(x,u)=2\int_D\Phi_k(x,u-u')v(u')\,du',\qquad
 \Phi_k(X)=\frac{e^{ik|X|}}{4\pi |X|},\qquad V_-=W_x
 \quad(x<0).
$$
The negative side has traces $W|_0=Kv$ on $D$ and $V_-|_0=Ev$ on the plane. Its derivative $\partial_x V_-|_D=Mv$ follows from the half-space Fourier formula. On $x>0$ take
$$
 \begin{aligned}
 V_+(x)&=e^{-Bx}(v-w)+e^{Bx}w,\\
 (U_+)_{O\oplus C}(x)&=B_{O\oplus C}^{-1}
       \big[-e^{-Bx}(v-w)+e^{Bx}w\big]_{O\oplus C},\\
 (U_+)_{Z}(x)&=z+xv_Z .
 \end{aligned}
$$
These are Helmholtz, zero on the side, and $(U_+)_x=V_+$. On the aperture $V_+(0)=v$ and $(V_+)_x(0)=B(2w-v)=Mv$. Thus the two parts of $V$ glue as an energy solution. All energy assertions here are on bounded parts of the junction. They follow for the closed modes by exponential decay with $b_j=\sqrt{\lambda_j-k^2}$ comparable to $\sqrt{\lambda_j}$ at high orders, and on the negative side by the half-space construction. For $W$ one can also integrate $V_-$ from a fixed negative plane. At the cuts, equality of the equations on compactly supported tests gives the stated weak identities, with no extra edge term in the homogeneous Dirichlet problem for $V$. In particular $G$ solves $(\Delta_u+k^2)G=0$ inside $D$ by $B^2u_0=Mv$ and $(-\Delta_u-k^2)W(0)=W_{xx}(0)=Mv$. The one-sided derivatives in this last identity can first be taken on compact subsets of the aperture by integrating the smooth joined $V$ from below.

**At a proposed equality $G=p$**, glue $U_+$ to $U_-=W+p$. Both values and $x$ derivatives agree. One obtains a nonzero Helmholtz field $U$ with Dirichlet condition on the duct side, Neumann condition on the exterior plane, and
$$
                  U\in H^1_{\rm loc},\qquad U_x=V\in H^1_{\rm loc}
                                                                  \tag{N2}
$$
up to the reentrant edge. The field is nonzero because $W$ decays along negative rays and $p$ has modulus one. At the edge the homogeneous mixed identity follows by first testing away from the edge and then cutting it out by logarithmic cutoffs. Their squared gradient integral is $O(1/|\log\delta|)$ for a compact piece of edge. This argument works first for bounded tests and then by truncation. In particular the mixed field has the extra derivative (N2), a restriction on its edge expansion.

## 2. Dependence on the opening

Use smooth normal graph charts of the boundary. At a given $D$ choose a tubular coordinate $y$ increasing into $D$ and arclength $s$ along the rim. Extend a normal displacement $h(s)$ as
$$
          (s,y)\longmapsto (s,y+\chi(y)h(s))
$$
with a fixed smooth cutoff equal to one near zero and identity off the collar. Denote this plane diffeomorphism by $\Phi_h$. Near the edge use this same map independently of $x$. Fix an open disk $D_*\Subset D$ on which the maps are the identity. It suffices to detect $G=p$ in $L^2(D_*)$ by interior uniqueness. Variations supported on an arbitrarily short boundary arc are available.

In a chart with a gap at $k^2$, use a moving smooth orthonormal frame of the finite subspace $O$ and the frequency as a real parameter. In a chart of a simple cutoff use $k=\sqrt{\lambda_j(D)}$ varying with the shape, with smooth frames on $O$ and the one-dimensional $Z$. Entries of $w,z$ in the frames are free complex parameters. The following dependence facts are used in these charts.

* The map to $G|_{D_*}$ is continuous in the smooth topology and $C^1$ along finite-dimensional smooth shape and parameter families.
* For the derivatives in a fixed normal direction $h$, the pulled-back $V_\pm$ and $U_+,W$ on bounded neighborhoods of the rim have $H^1$ derivative bounded by $C\|h\|_{C^m}$ for some fixed finite $m$, at fixed amplitude coordinates and direction, and fixed frequency or the indicated cutoff law. The constant can depend on the chart center and the chosen amplitudes.

Here are details. The trace space $X$ is precisely the end trace of an $H^1$ cylinder function vanishing on the sides. Minimizing the gradient energy on a unit section with free opposite end yields weight $\sqrt{\lambda_j}\tanh\sqrt{\lambda_j}$, equivalent to the weight above. Exponential extensions give the converse. Thus composition by $\Phi_h$ identifies these trace spaces with locally equivalent norms, by the analogous identification of cylinder functions.

After pullback the Dirichlet energy and mass forms use coefficients smooth in the first derivatives of the diffeomorphism with denominators bounded away from zero. On a separating contour in the resolvent set the inverse of the difference of these forms is differentiable by its operator norm series on $H^1_0$ and its dual. Multiplication of this inverse by the pulled-back mass form and integration of the resolvent on the contour produce the finite spectral projections, differentiably from $L^2$ to $H^1_0$. One uses a contour around all lower eigenvalues and a separate one around a simple cutoff if present. Applying the projections to a fixed frame and orthonormalizing in the moving mass metric yields the required frames. In particular the simple eigenvalue varies smoothly. On $O$ the matrix square root is differentiable by a contour for the fixed branch separated from zero, without resolving internal eigenvalue coincidences. On $Z$ the root is identically zero along the cutoff chart.

For the high part of $B$ use the coercive energy
$$
 \int_{x>0,\ u\in D} (|\nabla Y|^2-k^2 |Y|^2)
$$
on the space of side-zero cylinder functions with slices in $C$. The strict gap gives coercivity in $H^1$ on this infinite cylinder, uniformly locally. The varying closed spaces are identified by the spectral projections. Explicitly, writing $P_h$ for the pulled-back finite projection onto $O\oplus Z$, the map
$$
 (I-P_h)(I-P_0)+P_h P_0
$$
is close to the identity on $L^2,H^1_0$ and $X$, intertwines the projections and acts slice by slice on the cylinder energy space. Solve the prescribed high-trace extension with this energy by a bounded lifting and inversion on the zero-trace space. The resulting solution and boundary form are differentiable by the norm series. By separation they are $e^{-B_C x}$ on high data and the form of $B_C$. The latter is invertible between the high trace space and its dual by the same gap. This also gives $u_{0,C}$ differentiably, using $v_C$ as a volume density on the transverse disk with the moving mass form. Together with the explicit finite modes this proves the positive-side assertions once $v$ is known.

For the negative end prescribe the zero-extended Dirichlet trace of $V_-$ and use a fixed large hemisphere with odd outgoing spherical map as in [oblique.md](../hm-20261220/oblique.md) §2. The ambient diffeomorphism equals $(x,\Phi_h(u))$ in a neighborhood of the rim and tapers to the identity before the sphere. Use a bounded trace lifting and solve the full Dirichlet-plane problem with the outgoing boundary term. The homogeneous inverse exists by odd reflection and radiation uniqueness, with Fredholm index zero by the high spherical estimate there. Its pulled-back form is differentiable, including the outgoing map in the frequency. The boundary form on aperture tests therefore gives a differentiable $M:X\to X'$ in the moving pairing. Equivalently the difference at two frequencies has the locally integrable kernel described in [mirror-guide-check.md](mirror-guide-check.md) §1. By invertibility of $M+B$ and the norm series, $v$ varies differentiably in $X$, and the $V_\pm$ have the asserted bounds. These fields join for every parameter, so their material derivatives join as $H^1$ fields as well.

In a fixed strip immediately below the plane the deformation can be chosen independent of $x$. Obtain $W$ there by integrating $V_-$ from a fixed negative level at which its layer kernel and all needed derivatives are smooth on the bounded coordinate patch. Differentiating that initial layer integral and the vertical integral gives the required material $H^1$ bound and the $L^2$ trace dependence. These arguments only differentiate lifted forms, smooth compact coordinate maps, finite-dimensional matrices and bounded inverses. All estimates use a finite number of derivatives of $h$, proving the two dependence statements.

## 3. Infinite real rank at every equality

Suppose $G=p$ at a chart point. Keep the coordinates of $w,z$ and $d$ fixed. At a cutoff restrict the normal variations further by requiring $k'[h]=0$, just one real linear constraint. For any such smooth $h$ for which also
$$
               (G-p)'[h]=0\quad\text{on }D_*                    \tag{N3}
$$
the Eulerian derivative of $G-p$ vanishes on all of $D$. Indeed on compact interior sets this derivative exists in distributions by the material derivative and change of variables. It solves the homogeneous planar Helmholtz equation since the unperturbed difference is zero. Hence it vanishes by interior uniqueness. The pulled-back trace derivative of $G-p$ is then zero as well, because the transport term acts on the zero base difference.

For each variation use $U_+$ and $U_-=W+p$ constructed as above, even though their traces need not agree at perturbed shapes. The last observation shows that their material derivatives at the unperturbed shape do agree. Write $Y=h(s)\partial_y$ in the smaller tube where the cutoff is one, and let $Z_h$ be this joined material derivative. Then $Z_h$ has zero Dirichlet data on the side, zero Neumann data on the plane outside the aperture, and
$$
 \begin{aligned}
 &Z_h,\ \partial_x Z_h\in H^1\ \text{locally up to the edge},
       \qquad \|Z_h\|_{H^1}\le C\|h\|_{C^m},\\
 & L Z_h=[L,Y]U,\qquad L=\Delta+k^2
       \quad\text{in the rim coordinates}.
 \end{aligned}                                                    \tag{N4}
$$
Here the tube in the estimate is fixed. In fact the deformation is independent of $x$ there, so $\partial_x Z_h$ is the material derivative of the joined $V$. Interior differentiation on each side gives the commutator, since the Eulerian derivative is $Z_h-YU$ and $k'=0$. Matching of traces and $x$ derivatives ensures the same equation across the aperture. The right side is locally $L^2$ by the regularity in the edge proof. The mixed weak condition through the edge again follows by logarithmic cutoffs.

If the real derivative of $(G-p)|_{D_*}$ had finite rank, (N3) and the cutoff constraint would leave a finite-codimensional real subspace of all real smooth variations supported in any chosen arc. Complexifying those identities gives (N4) for a finite-codimensional complex subspace of test functions on the arc, by extending the real derivative linearly. This uses no complex perturbation of the physical shape. But [mirror-mouth-edge.md](mirror-mouth-edge.md) gives an arc on which $U$ has a nonzero first mixed edge coefficient of degree $\lambda\ge1$, and [mirror-mouth-probe.md](mirror-mouth-probe.md) proves that (N4) is impossible on any finite-codimensional subspace there. The derivative thus has infinite real rank.

This is independent of the selected coordinates in a shape chart. At another center normal motion can be represented in the chart by the derivative of re-graphing the displaced boundary, a smooth path for any fixed smooth displacement. Tangential reparametrization does not change the physical domain. A change of moving frame at first order adds only terms from the finite amplitude space. Restricting or adding finitely many such directions cannot destroy the infinite-rank conclusion.

## 4. From rank to all frequencies

First, the disks having simple Dirichlet spectrum form a residual set. For completeness, simplicity of the first $N$ eigenvalues is open by the form perturbation above. At a repeated eigenvalue choose a real orthonormal basis $\varphi_i$ of the whole eigenspace. The derivative of its symmetric matrix in a smooth moving orthonormal frame for the cluster is
$$
            -\int_{\partial D} H\,
                     \partial_\nu\varphi_i\,\partial_\nu\varphi_j
$$
for outward displacement $H$. To see this, differentiate the energy matrix and subtract the common eigenvalue times the derivative of the mass matrix, which is zero. Integration by parts cancels the interior terms and the boundary values of the two Eulerian derivatives are $-H\partial_\nu\varphi_i$ and $-H\partial_\nu\varphi_j$. Together with the moving integration boundary this gives the formula. If every such matrix were scalar, all pairwise products would vanish and the diagonal squares would agree pointwise. Multiplicity at least two would then force zero normal data throughout for each eigenfunction, impossible by zero extension and uniqueness. Thus an arbitrarily small smooth perturbation splits the cluster into at least two subclusters by the first-order matrix expansion. Keep previously separated clusters disjoint. Iterating decreases the sum of multiplicities minus one for the finitely many clusters through the cluster containing index $N$. This proves density, and the intersection over $N$ proves the assertion.

Use a local parameter chart of §2, with a fixed interior disk, and include the direction variable. Let $q$ be the real dimension of the finite parameters (frequency when free, direction, and all complex amplitudes). Take a compact subset of their coordinate neighborhood. The shapes in this chart admitting a zero of the residual in this compact set form a relatively closed set, by continuity. To show it has empty interior fix a base shape. At each zero the derivative rank gives $q+1$ smooth shape directions and $q+1$ bounded real linear functionals of the residual in $L^2(D_*)$ for which the square derivative is invertible. Such functionals exist by selecting linearly independent images and taking their duals in their finite span. The determinant stays nonzero near that parameter. Cover the compact zero set at the base shape by finitely many of these neighborhoods. Use the combined finite collection of shape directions as a common smooth shape perturbation with $m$ real coefficients near zero, using the normal graph at this base shape. Shrink the neighborhoods or the perturbation ball so the respective derivatives remain surjective. Compactness keeps all possible zeros in these neighborhoods for small perturbations.

In each neighborhood the $q+1$ selected scalar equations have a regular zero manifold in the joint finite parameters of dimension $m-1$. Its projection into the $m$ perturbation parameters has measure zero, as follows by covering countably many $C^1$ charts by compact pieces and using the Lipschitz dimension bound. Thus arbitrarily small perturbations avoid all the zeros. This proves relative nowhere density.

The space of smooth planar disks admits countably many such local charts covering the needed shape and frequency parameters. Explicitly one may use the open set of smooth embeddings of the circle with the smooth topology, which is second countable and Baire, and local normal graph sections modulo reparametrization. Saturating an open set by reparametrizations is open, giving second countability of the quotient, and the normal charts are open subsets of the Fréchet spaces of smooth functions on a circle. Choose countably many charts for the open noncutoff set in the product with positive frequency, with a product neighborhood in each, and for each simple cutoff index use its graph over an open set of disks. Use countably many compact exhaustions of finite parameter coordinates. A relatively closed nowhere dense subset of an open shape chart is meagre in the full shape space, since passage to its closure only adds points of the chart boundary. Removing this countable collection and the nonsimple spectra proves the theorem simultaneously at every positive frequency and direction.

### Reflection-preserving openings

A separate residual statement is needed on the reflection-invariant subspace. Its local charts are the closed linear subspaces of even normal graphs on symmetric rims. These are again Baire, and the shape space is second countable by the subspace topology. The spectral splitting argument still works. At a repeated eigenvalue choose a real parity basis. If the derivative matrices were scalar for every even $H$, the squares of all normal derivatives would agree pointwise, since each square is even. For any two different basis vectors, on a short arc where the first normal derivative is nonzero the second must then agree with it up to a constant sign. The arc exists by Cauchy uniqueness, and the sign is constant after restricting to a connected arc. A nontrivial linear combination would have zero Cauchy data on that arc, a contradiction. Hence the simple-spectrum disks are residual in these charts too.

For the rank argument start with any arc disjoint from its reflected image, available since a Jordan rim cannot lie in the reflection line. The extraction in mirror-mouth-edge.md works on that arc and gives a smaller arc with nonzero leading coefficient. Extend every displacement on the smaller arc by the reflected copy on its image and zero elsewhere. This is an even displacement with the same finite derivative bounds up to fixed constants. In the tube over the chosen arc, (N4) has exactly the same local source, since the reflected copy is disjoint. The oscillating test has support only in this tube. Thus the real shape derivative has infinite rank even with this restriction. The finite parameter argument applies to this shape space, with the original full aperture amplitudes and arbitrary directions.

## 5. Uniform passage from the limit to long sleeves

Fix a disk in the residual set and a compact positive frequency interval. Suppose a sequence of steps with lengths tending to infinity gives distances to the plane tending to zero. Select actual primitive traces approximating the planes in $L^2(D)$. For their kernel vectors use the positive normalization $\|v\|_2^2+\|u_0\|_2^2=1$ of guide-length.md. The flux and weighted estimates (L14)–(L18) before the angular projection use only a smooth side with axial normal component zero, a flat cap collar at the side, the positive cap graph order, and the complete transverse Dirichlet basis. Thus they apply unchanged here. In particular, after a subsequence $k_j\to k>0$, $d_j\to d$, one has strong limits of $v$ in $X$ and $u_0$ in $L^2$, with $\|G\|_2$ bounded above and bounded away from zero. For the lower bound, $G\to0$ would force $u_0=K v$ at the limit and $\Im(v,Kv)=0$ by the chamber flux. Strict positivity for $v\ne0$ follows from the propagating disk, contradicting the normalization. Since the initial approximants converge to a plane of norm $\sqrt{|D|}$, the normalization factors have a subsequence tending to a finite positive number.

For each transverse mode strictly closed at the limiting $k$, the growing coefficient in (L15) tends to zero. For the finitely many such modes below the original upper interval bound, use the very same interior section estimate in the proof of (L17), since each such mode has a fixed positive decay rate along the tail of this sequence. For the open modes keep the limiting $w$. At limiting cutoffs the factors $b_j$ tend to zero while $u_{0,j}$ is bounded, so $2b_j w_j\to0$ in (L18), and $u_{0,j}$ is left free. Thus the limiting equations are exactly (N1). The normalized primitive trace would equal a nonzero multiple of the plane. Complex linearity contradicts the exclusion just proved.

### Stability on a fixed compact band

For clarity, the preceding contradiction also works for smooth normal graphs $D_j\to D$ in $C^1$ and any lengths tending to infinity, where the limit is one of the selected openings. Pull all traces back by the diffeomorphisms from §2, now tending to the identity in $C^1$. The moving volume and trace norms are uniformly equivalent, and the incident planes converge in $L^2$ along converging frequencies and directions. The estimate (L16) uses the nonnegative cap term and exact zero side flux. Its constants after normalization are independent of the shape. Split off a finite block below a fixed spectral level $\Lambda>k_+^2$ outside the spectrum of $D$. This split persists by the form argument in §2. The exponential estimate (L17) on the remaining high modes is uniform, since the supremum of $\lambda^{1/4}\exp(-\sqrt{\lambda-k_+^2}H/2)$ for $\lambda\ge\Lambda$ is exponentially small for large $H$.

The pulled-back aperture and high-cylinder forms in §2 converge in operator norm, since their coefficients use just the first derivatives of the maps. On the finite block the matrices for $B$ converge even through a cutoff. Indeed their continuous scalar function on the real spectrum is $\sqrt{(\lambda-k^2)_+}-i\sqrt{(k^2-\lambda)_+}$, and uniform polynomial approximation on a compact interval gives continuity of this matrix function. Thus the inverse of $M+B$ converges by the norm series. The kernels for $K$ also converge in operator norm on $L^2$, by the Schur bound, since the distance ratios under these maps tend to one uniformly off the diagonal. The $w$ coordinates on the finite block are uniformly bounded in (L15). Equation (L18) now yields strong subsequential convergence of $v$ in the fixed $X$ and (L16) gives compactness of $u_0$ in $L^2$. Within the finite block use spectral projections onto each distinct limiting eigenvalue. A block that is strictly closed in the limit again has an exponential estimate by its strict gap, and a threshold block has $B$ tending to zero in norm. This gives (N1) at the limit exactly as before. Strict positivity in (L14) again prevents a zero normalized limiting trace. Absence of any neighborhood with the asserted length and gap bounds would give such a sequence by taking neighborhood radius $1/j$, length at least $j$, and gap less than $1/j$, proving the claim.

The argument uses the exact pure plane at the junction in (N2) and the same full trace in the compactness step. It does not give a conclusion for every nongeneric disk, prescribe the behavior of a short sleeve, or furnish a new matched obstacle.
