# Matching all the first angular moments of the actual chamber coefficient

## 1. The extra physical test

Here we remove a restriction in the sharp-budget construction, not just in its local pressure equations. At the original rotational azimuth-one doublet, a smooth chamber eigenfunction with constant nonzero coefficient of $-au$ at the rim is impossible, since every eigenfunction has angular mean zero. Now use the rotational **three**-dimensional eigenspace of the cylindrical receiver chapter. Take any fixed integer $L\ge1$. We require simultaneously

* the **entire** three-level cluster at exactly one, isolated from the rest of the real spectrum,
* vanishing of angular moments of the corner coefficient for modes $2,\ldots,L$ on the entire eigenspace,
* an invertible map of this eigenspace onto the three coefficients in orders zero and one.

The coefficient for nonsmooth eigenfunctions means the weak detector of the companion proof. We use the sign convention that the local leading term is $-au$ times the coefficient, with $a>0$, $u<0$ to first order in the chamber. Thus for the leading functions $1,\cos\theta$ of the **actual exterior** construction (CR1) with $\epsilon=1$, there are two linearly independent **actual chamber eigenfunctions** whose weak ledgers of coefficients agree through mode $L$ with those of the corresponding two physical components, including the minus sign. This does not identify those eigenfunctions with the restrictions of the physical components, even if some extra modes happen to agree.

At the rotational center use the basis of a meridian factor $f_0$ and the two first harmonics with common meridian factor $f_1$, with $f_1$ positive inside and $f_0$ positive in a band containing the seam. The chamber coefficient of each factor is nonzero by the positivity result for the detector. Higher angular moments vanish at the center. Follow the full spectral subspace with a real smoothly varying basis via projection and the mass matrix. Express the first two requirements as equations in the six independent real symmetric matrix entries and the $3(2L-2)$ real upper angular coefficients. We prove that their derivative onto this whole list is surjective by deformations supported away from the seam near the **two distinct axis poles**. Motions at the outer pole correspond to the reflected positive part of the material. At the inner pole they correspond to its own negative face with the opposite orientation. Supports can be taken in small annular patches, avoiding both poles themselves. There is an unused attachment disk. The finite requirements are enforced at the final geometry, including the positive thickness of all connectors.

## 2. High angular output from a pole perturbation

For a smooth chamber outward normal speed $h$ supported on these patches, a derivative of a basis vector, taken at fixed spatial points, has trace $-h\partial_\nu f$ and volume forcing in the original three-dimensional eigenspace, by differentiating its equation with the matrix acting on the basis. This follows from the analytic form inverse for the isolated projection, then ordinary interior and smooth-patch regularity. Near the rim the coordinates do not move. Its Fourier coefficient of any order $l$ with $|l|\ge2$ therefore solves the homogeneous interior equation, with that Fourier coefficient of the trace. The Dirichlet bottom in this sector is strictly greater than one by meridian angular energy. Basis derivative normalizations with values in the original eigenspace have zero output here.

For $l\ge2$ let $S_l$ denote the linear density on either control patch such that the weak leading coefficient of the meridional solution of order $l$ with trace $g$ equals
$$
                   \int g\,S_l\,\rho\, ds,                       \tag{RM1}
$$
where $ds$ is meridian arclength. The same density is used for either sign of the harmonic. The needed property at **each** of the two poles is
$$
              S_l(\rho)=\rho^l(c_{l,\pm}+O(\rho^2)),
                                  \qquad c_{l,\pm}>0.            \tag{RM2}
$$
We prove it without assuming regularity of a singular adjoint right up to the edge.

Lift by dividing the meridian solution by $\rho^l$ and taking $\rho$ to be the radial coordinate in $2l+2$ variables in addition to $x$. In that lifted domain the equation is ordinary $(-\Delta-1)w=0$ and the trace becomes $g/\rho^l$. The first Dirichlet level in this domain is above one. Indeed its first eigenfunction is simple positive and rotation-invariant, and the radial form is exactly the order-$l$ meridian form under this change, up to the fixed sphere area. The form identity follows on smooth compactly supported functions off the axis by integration by parts and extends by density. Near the axis the lifted dimension transverse to the axis is at least six, and in the meridian angular sector the angular energy controls the cutoff error. The lifted wall is smooth at its poles since the meridian profile is smooth in $\rho^2$ there.

Let $P(X,Y)$ be the interior Poisson kernel in this lifted domain with pole $Y$ on either smooth patch. Only its values near the rim will be used. They are positive inside, depend smoothly on $Y$ also in the local energy norm near the rim, and have zero trace there. Here is a justification. For an arbitrary $L^2$ right-hand side supported in a fixed larger rim neighborhood, take the zero Dirichlet inverse. It has all smooth estimates near either pole by elliptic regularity and separation, with bounds controlled by the right-hand-side norm. The negative outer normal derivative at $Y$ therefore represents an $L^2$ function of $X$ in that neighborhood, smoothly depending on $Y$ with the same assertion after any number of tangential differentiations. It represents the Poisson operator by Green's identity. Quotients of smooth approximate boundary densities, or integration of this kernel against an approximate identity for evaluation and its derivatives, give the homogeneous equation, zero trace and local energy bounds on a smaller rim neighborhood by the boundary Caccioppoli estimate. More explicitly, average the kernel there against smooth test densities at the pole approaching the point value or its tangential derivatives. The resulting local solutions converge in $L^2$ by the norm-smooth dependence just proved, hence in $H^1$ on the smaller neighborhood, with zero true wall trace. For a nonzero nonnegative interior test supported near the rim the inverse is positive by the level bound, maximum principle and connectedness. Its negative outer derivative is strictly positive by Hopf, giving nonnegativity and nontriviality of the kernel, hence strict positivity at interior points there.

Average this kernel in the lifted angular variables of $X$, multiply by $\rho_X^l$ and apply the meridian corner detector of order $l$. This is continuous in the local energy norm on these solutions by the local rim estimate, and strictly positive by the corner comparison. It gives a smooth positive rotation-invariant function of $Y$ on the lifted pole patch, hence a smooth function of $\rho_Y^2$ there. Integrating the trace $g/\rho_Y^l$ against the lifted measure $\text{const}\cdot\rho_Y^{2l+1}ds$ proves (RM1)–(RM2). This proof applies to any fixed finite set of frequencies. No uniform growth assertion in $l$ is used.

## 3. The full matrix of first variations

Write $d_0=\partial_\nu f_0$, $d_1=\partial_\nu f_1$ for the meridional normal derivatives here. In this chapter $d_0$ is not the cubic coefficient. Near each pole
$$
 d_0=a_\pm+O(\rho^2),\qquad
 d_1=b_\pm\rho+O(\rho^3),\qquad
         a_+a_-<0,\qquad b_+,b_-<0.                              \tag{RM3}
$$
The first assertion and signs follow from the separated second axial cylinder mode and smooth convergence on the two pole patches. The sign of the lifted first harmonic derivative follows by the five-dimensional Hopf argument in **receiver**.

Take the paired complex angular basis of orders $0,+1,-1$ for the purpose of the following rank check. For input frequency $m$ in $h$, a product with the basis mode $j$ contributes to output mode $m+j$. In (RM1) its density as a functional of $h_m$ is thus $-d_{|j|} S_{|m+j|}$ whenever $2\le |m+j|\le L$. There is no conjugation in this multiplication of functions. The volume form in (RM1) uses the same $\rho\,ds$ as the spectral derivative. For the spectral matrix use the full symmetric bilinear form, equivalently its six independent polarizations in this paired basis. The input modes for those entries have magnitudes $0,1,2$, with the densities, up to nonzero constants,
$$
        (d_0^2,d_1^2),\qquad d_0d_1,\qquad d_1^2
$$
respectively. These are exactly two real and two paired complex constraints. The factor $\rho\,ds$ is suppressed in the following list. Missing upper-angular rows beyond $L$ are simply deleted.

* At $m=0$ only $d_0^2,d_1^2$ occur. They are independent by their pole orders.
* At $m=1$ the possible densities are $d_0d_1,d_1S_2$. They have orders one and three.
* At $m=2$ they are $d_1^2,d_0 S_2,d_1 S_3$. The first two have order two, but their leading coefficients have different sign patterns at the two poles. The third has order four. This proves independence.
* For $m\ge3$ they are $d_1 S_{m-1},d_0 S_m,d_1 S_{m+1}$. Again the first two have order $m$ with different sign patterns, and the third has order $m+2$.

Each retained subset is independent on the union of the two punctured polar neighborhoods by (RM2)–(RM3). Pair negative input frequencies by reality. For positive $m$ the listed rows represent independent complex coordinates: a high output of order $l\ge2$ can only use a positive input $l-j$, and its conjugate gives the corresponding negative output on the opposite basis member. Thus no additional linear identification of the rows is needed. Fourier testing of a real annihilator now makes it vanish in each block. Already smooth real motions on the open annuli span the full finite target by finite-dimensional duality. Fix finitely many such motions with an invertible square derivative. One may take small disks of support rather than entire annuli by a partition of unity and selection of independent columns. In particular they avoid a smaller closed polar disk for the trunk. There is no singular limit of an actual deformation at a pole.

The same calculation allows imposing, as extra genuine tests, any given finite band with one more unprescribed output available. Use the rank argument through $L+1$ and move the target of one mode at $L+1$ a small fixed amount while retaining the equations through $L$. More explicitly normalize the chamber basis by its order-zero and first harmonic coefficient matrix, which stays invertible. Require the **constant-normalized** column to have prescribed nonzero cosine moment at $L+1$ and keep the other new entries zero. The variation of the normalization multiplies only zero high coefficients at the center, so it preserves the rank. Then the entry gives an independent mismatch at a designated first untested harmonic, even with the full eigenspace at one. A positive lower bound for this discrepancy can be kept within each fixed finite problem. It is not asserted uniform in $L$.
