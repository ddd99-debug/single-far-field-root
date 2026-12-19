Run_id: 20261219T064635Z_3ae7ad29da74. Statement: Fix any $k>0$ and real unit d in three dimensions. Use the sole coefficient-one incident $e^{ikd\cdot x}$, sound-soft exterior Helmholtz totals with Sommerfeld outgoing scattered parts, and their complete complex far fields. Consider any nonempty bounded connected open materials A and B with compact connected embedded one-sided complete smooth walls and connected own exteriors, $\bar A\subset B$, rotational about the same line parallel to d and both meeting it in open material. Suppose the axial Dirichlet eigenvalues of the shell satisfy $\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$, counting multiplicity. Use the matrices (D1) of Lemma 2 and the material normal conventions there, rotating and translating coordinates to this axis and $d=e_z$ with unchanged plane.

Fix A and prescribe any nonempty open meridian patch on the outer wall away from the poles. For every positive integer m there is an m-parameter real analytic family of smooth normal graphs supported in this patch through the given B, preserving the exact shell spectral condition, with independent velocities. For some constants $c,\eta>0$, at each parameter $t\in\mathbb R^m$ with $0<|t|<\eta$, every one of the six matrices in (D1) has smallest complex singular value at least $c|t|^2$ in the moving frames of Lemma 1. All these shells have two real independent pressure far patterns of Lemma 4, still have at least half the initial positive separation and do not match for the prescribed incidence. In particular simultaneous nonsingularity and real rank two hold on a relatively open dense subset of the exact shell class with fixed A, in smooth topology. The family can be chosen in any given smooth neighborhood of the starting shell.

The radiation obstruction itself applies at either real rank. Neither the starting shell nor an entire real rank stratum is excluded by this result. No existence of matching pairs is assumed.. Proof:
# Lemma 1. Exact spectral coordinates on an arbitrary outer patch

## statement
Let A and B be bounded connected open smooth materials in three dimensions, each with compact connected embedded one-sided full wall and connected exterior, $\bar A\subset B$, coaxial about the z axis and both meeting it in open material. Put $\Omega=B\setminus\bar A$. Assume the axial Dirichlet spectrum, counted with multiplicity, satisfies
\[
                 \lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4,
 \qquad k>0 .
\]
Choose an orthonormal real basis $\phi_1,\phi_2$ of this doublet and set $r_i=\partial_\nu\phi_i$ on the outer wall, using the material normal. Work in an arbitrary nonempty open patch along the generating arc away from the axis, rotating the patch and using smooth real axial graph functions supported there. In any such patch the moment map
\[
             v\longmapsto (\int_{\partial B}v r_i r_j\,dS)_{ij}
\]
is onto the real symmetric matrices. Every finite collection of velocities in its kernel can be realized simultaneously by a real analytic multi-parameter normal graph family through B preserving the displayed spectral condition, A fixed, using three additional graph directions in the patch. The full eigenspace has a smoothly varying real frame analytic in parameters in pulled-back coordinates, normalized by two fixed interior moments.

## proof
The shell is connected since every point can be joined in the exterior of A to a connected interior collar of the B wall by following a path to infinity up to first exit from B. Axial modes are ordinary solutions by averaging test functions under rotations. On no open subpatch can a nonzero linear combination of the $r_i$ vanish: extension of the combination of modes by zero and Cauchy uniqueness would kill it. In particular on an interval with $r_1\ne0$ the ratio $r_2/r_1$ is nonconstant on every subinterval. Thus no nonzero homogeneous quadratic vanishes on the pair there, proving surjectivity by testing with smooth bumps.

Here are details of the spectral reduction. Extend normal displacements linearly into a thin fixed collar by smooth cutoff, leaving a fixed interior region untouched. On the fixed shell the pulled-back Dirichlet energy and mass forms depend analytically in operator norm on the finite parameters, by the Jacobian and inverse matrix formulas. A contour about $k^2$ excluding all other axial spectrum yields the analytic two-dimensional projection: for each contour point the shifted energy minus spectral parameter times mass is invertible from axial $H^1_0$ to its dual by compact embedding and the spectral theorem, and a Neumann series gives uniform analytic dependence. Integrate the resolvent composed with mass. Applying to the two starting modes and orthonormalizing for the moving mass gives an analytic real frame; the real symmetric restricted energy matrix must equal $k^2 I$. The spectral gaps persist by min-max. The frames have the same analytic dependence in each fixed finite smoothness norm locally, by Dirichlet elliptic regularity and the same resolvent argument on higher Sobolev spaces (source in $H^j$, zero boundary value, solution in $H^{j+2}$). Here and below the size of a parameter chart may depend on the chosen finite family.

The matrix derivative at zero for velocity v is the negative moment above. Indeed differentiate the moving orthonormalized energy minus $k^2$ times mass. The surface term contributes $\int v r_i r_j$. The two field terms, integrated by parts against base modes, contribute its negative twice because the fixed-position derivatives have traces $-v r_i$ and $-v r_j$. The analytic implicit function theorem with three fixed directions giving a moment basis proves the assertion. On the exact locus we renormalize the frame by fixed pairings against two smooth compactly supported real axial tests in the unchanged interior region, dual at zero to the modes. These exist by interior independence. Thus all positive order Eulerian derivatives have these two moments zero. The frame need no longer be orthonormal.

# Lemma 2. Six two by two matrices and their physical necessity

## statement
Use Lemma 1 and its moving real frames. Put $p_i^r=\partial_\rho\phi_i,\ p_i^z=\partial_z\phi_i$. For $\ell=r,z$ take $m=1,0$ respectively. Write $h_{Di}^\ell,g_{Di}^\ell$ for the reduced value and material normal derivative of $e^{im\varphi}p_i^\ell$ on each wall D, from the shell. Write $\Lambda_{D,m}$ for the outgoing exterior Dirichlet-to-material-normal map at wave number k after removing $e^{im\varphi}$. Define
\[
 D_D^\ell{}_{ij}=\int_{\partial D}h_{Di}^\ell(\Lambda_{D,m}h_{Dj}^\ell-g_{Dj}^\ell)\,dS
       +{\bf1}_{\ell=z}ik\int_{\partial D} b_D r_{Di} r_{Dj}\,dS ,
\]
where $r_{Di}=\partial_{\nu_D}\phi_i$, $b_D=\nu_D\cdot e_z$ and $dS=2\pi\rho\,ds$ with meridian arclength s. Pairings here are bilinear. Take the list
\[
 D_B^r,\ D_B^z,\ D_B^r+D_B^z,\quad
 D_B^r-D_A^r,\ D_B^z-D_A^z,\ (D_B^r+D_B^z)-(D_A^r+D_A^z).           \tag{D1}
\]
These matrices depend real analytically on the parameters of Lemma 1 and transform by real congruence with the frame. Each determinant must vanish if the two full complex far fields for exterior sound-soft scattering agree for the single unit plane $e^{ikz}$ and Sommerfeld outgoing corrections.

## proof
The fields of order one are the Cartesian derivatives $(\partial_x+i\partial_y)\phi_i$; opposite angular lifts use the minus sign. They and the z derivatives solve Helmholtz. For a match, Rellich and continuation give equality outside B and hence $u=U_A|_\Omega=\sum c_i\phi_i$ for the physical inner total, by axial symmetry and both zero traces. It cannot vanish identically by continuation to infinity. The transverse derivative of the total and $(\partial_z-ik)U_A$ are outgoing, by differentiation of the outgoing expansion with the incident plane killed. At either zero wall their reduced values are $\sum h_{Di}^\ell c_i$; their normal derivatives are $\sum (g_{Di}^\ell-{\bf1}_{\ell=z}ik r_{Di})c_i$. Since $h_{Di}^z=b_D r_{Di}$, all six matrices annihilate c. No separate modal derivative was assumed outgoing.

We recall the standard exterior analytic-dependence argument to specify regularity used below. Work inside an enclosing sphere with a free collar using its exact outgoing map $\Lambda_S$, with outward radial derivative. This bounded $H^{1/2}\to H^{-1/2}$ map has nonpositive real part, by the spherical Hankel multipliers (the squared modulus of $h_l^{(1)}(t)$ is a positive sum of terms $t^{-2-2j}$ for $0\le j\le l$, by the spherical finite Hankel expansion, equivalently the classical Nicholson formula). Alternatively the real-part bound follows by the multiplier argument below. The variational form with term $-\int_S u\Lambda_S v$ in bilinear convention is Fredholm on the space with inner Dirichlet data zero by adding a sufficiently large volume mass and using compact embedding. Its kernel vanishes by continuation to the true exterior and outgoing uniqueness. With prescribed traces lift the traces and use the bounded inverse. Pullback by the identity near S now gives analytic dependence via Neumann series as in Lemma 1, and local boundary regularity at the moving wall gives derivatives in any needed finite Sobolev order. More explicitly use the fixed inverse mapping sources smooth in a wall collar to solutions two orders smoother on a smaller collar, with global $H^1$ control. The perturbation is supported strictly inside this smaller collar and maps back to sources in the larger one by zero extension. This proves the high norm assertion by a second Neumann series. Congruence follows by linearity.

For the stated spherical bound put $y=t h_l^{(1)}(t)$ and $L=l(l+1)$. Then $y''+(1-L/t^2)y=0$. Starting with the spherical outgoing mode of order zero, the recurrence for spherical Hankel functions gives $|y|^2$ an even polynomial in $1/t$ with constant term one. From $w=|y|^2$ one gets $w'''+4(1-L/t^2)w'+4Lw/t^3=0$ and the coefficients of $t^{-2j}$ satisfy $c_{j+1}=(2j+1)(L-j(j+1))c_j/(2j+2)$. Thus the modulus decreases after division by t. The logarithmic derivative of the modulus of $h_l^{(1)}$ has size at most $(l+1)/t$, its phase derivative at most 1 by the Wronskian $1/t^2$. These give the stated sign and boundedness. Symmetry of $\Lambda_S$ for the bilinear pairing follows from opposite harmonics or the outgoing Green identity.

# Lemma 3. A high frequency variation with the spectral constraint enforced

## statement
Use Lemmas 1 and 2. Pick a fixed real smooth bump $\chi$ compactly supported on the open meridian patch. Take the graph velocity
\[
 v=v_n=\chi(s)\cos(ns)+e_n,\quad n\to\infty ,
\]
where $e_n$ is in a fixed finite span of smooth functions in the patch and decays faster than any power in every fixed norm, chosen to cancel the three moments. Use linear graph parameter t in this direction plus the three corrections from Lemma 1. For either individual block one has
\[
 (D_B^\ell)''(0)=-2 n^3\int_{\partial B}\chi^2 r_i r_j\,dS
                       \ \text{entrywise}\ +o(n^3),\qquad
 (D_A^\ell)''(0)=o(n^3).                                           \tag{D2}
\]
Here the first matrix expression is understood in entry $(i,j)$. The estimates are uniform on a bounded set of coefficients in a fixed finite span of bumps, with uniform rapid bounds on the corrections.

## proof
All spatial estimates in this proof are at the fixed base domains. Constants are independent of n. Denote fixed-position derivatives by a dot and a double dot, with boundary values obtained by differentiating pulled-back traces. Denote the scalar normal graph acceleration by w. Thus the position on B has velocity $v\nu$ and acceleration $w\nu$ along the original normal. By exact tuning
\[
 (\Delta+k^2)\dot\phi_i=(\Delta+k^2)\ddot\phi_i=0,\quad
 \dot\phi_i=-v r_i,\quad
 \ddot\phi_i=-2v\partial_\nu\dot\phi_i-w r_i-v^2\partial_{\nu\nu}\phi_i
 \quad\text{on }\partial B ,
\]
where the equation holds in the shell and both traces on A vanish. The two interior normalizing moments fix these solutions uniquely. We use Dirichlet estimates also at resonance: the usual inhomogeneous estimates with an added $L^2$ norm give estimates with that term replaced by the two absolute moments, by compactness and uniqueness on the zero-moment subspace. For example for smooth solutions with zero moments the $H^j$ norm, $j=1,2,3$, is controlled by the source in $H^{j-2}$ and trace in $H^{j-1/2}$ (at $j=1$ use the weak zero-Dirichlet dual norm after lifting). We also use the usual bounded normal derivative from $H^1$ Dirichlet data to $L^2$ for homogeneous solutions, with the moments fixed. To see the endpoint, the Rellich multiplier $2X\cdot\nabla u$ with a smooth vector field equal to the outward normal at the walls gives
\[
 \|\partial_n u\|_2^2\le C(\|\nabla_\Gamma u\|_2^2+\|u\|_{H^1}^2)
\]
by integration by parts using the equation. Use a compactly supported collar field in the exterior. The same bound on differentiated solutions with source in $L^2$ includes the source norm squared. In particular solutions with boundary $H^2$ data have normal derivative in $H^1$ by tangential differentiation with smooth vector fields on the fixed walls and the $H^2$ volume estimates. These arguments use the full smooth surfaces, not a singular meridian potential.

Consequently $\|\dot\phi_i\|_{H^1}=O(n^{1/2})$, $\|\dot\phi_i\|_{H^2}=O(n^{3/2})$, $\|\partial_\nu\dot\phi_i\|_{L^2(\partial B)}=O(n)$ and $\|\partial_\nu\dot\phi_i\|_{H^1(\partial B)}=O(n^2)$. Compatibility of the second boundary data with both base modes by Green's identity gives $\int w r_i r_j=O(n)$. Since w is in the three fixed tuning directions, it is $O(n)$ in every fixed norm. The second boundary data are then $O(n^2)$ in $H^1$, so $\ddot\phi_i$ is $O(n^2)$ in volume $H^1$ and its normal derivative is $O(n^2)$ in boundary $L^2$. Near fixed A, all required wall jets of these two derivatives are respectively $O(n^{1/2})$ and $O(n^2)$ by smooth local estimates on nested fixed collars. This proves the inner assertion, and the same bound for the derivatives of any fixed continuous bilinear form on those inner jets. Also $\int b_D r_{Di}r_{Dj}$ is wall independent by the shell bracket of $\phi_i,\partial_z\phi_j$, so its second derivative costs $O(n^2)$ even at B.

For the rest of the proof take one $\ell$. Let p denote the lifted shell derivative and V the exterior outgoing field with the same Dirichlet data, with i suppressed. Lift the tested factor with negative angular order, and the other with positive order. Reflection gives the same reduced exterior operator on both orders. All derivatives below use the fixed Cartesian operator $P=\partial_z$ or $\partial_x\pm i\partial_y$. Let $E_{\rm in}$ denote the bilinear energy
$\int_\Omega(\nabla p_i\cdot\nabla p_j-k^2 p_i p_j)$ with these lifts. Let $E_{\rm out}$ be the analogous integral for $V_i,V_j$ between B and S minus $\int_S V_i\Lambda_S V_j$. Green's first identity shows
\[
 (D_B^\ell)_{ij}=-E_{\rm out}-E_{\rm in}
       -\int_{\partial A}h_{Ai}^\ell g_{Aj}^\ell\,dS
       +{\bf1}_{\ell=z}ik\int_{\partial A} b_A r_{Ai}r_{Aj}\,dS.    \tag{D3}
\]
In particular the two variable-domain energies have the same sign in this formula.

On B differentiate $V=p$ along the normal graph:
\[
 \dot V=\dot p+v\partial_\nu(p-V),\quad
 \ddot V=\ddot p+2v\partial_\nu(\dot p-\dot V)
               +w\partial_\nu(p-V)+v^2\partial_{\nu\nu}(p-V).
\]
Both first derivatives $\dot p,\dot V$ have boundary $H^1$ norm $O(n^2)$ and $L^2$ norm $O(n)$ on B. Also $\partial_\nu\dot p$ costs $O(n^2)$ in $L^2$: use the mixed and tangential Hessian formulas and the equation for $\dot\phi$ to bound its second derivatives on B by the boundary $H^2$ data and $H^1$ normal derivative. For $\partial_\nu\dot V$ use the exterior multiplier estimate just given. Thus $\ddot p=P\ddot\phi$ and $\ddot V$ on B cost $O(n^2)$ in $L^2$.

Differentiating the two energies twice gives twice the fixed-domain bilinear energy of the respective first derivatives, up to $O(n^2)$. In detail, for each volume integral with integrand e the second derivative is the volume integral of $\ddot e$ plus the moving wall integral with orientation sign of
\[
               2v\dot e+w e+v^2(\partial_\nu e+He).
\]
This follows by integration over the signed normal strip with volume Jacobian $1+Ht+O(t^2)$ at signed distance t. These wall terms are $O(n^2)$ by the first derivative bounds. In the volume and fixed sphere terms involving one double dot, integrate against the smooth base solution by parts. The sphere contributions cancel by the fixed outgoing map and its symmetry. Only pairings of second trace derivatives with smooth normal derivatives remain, also $O(n^2)$. These differentiations can equivalently use smooth finite-order extensions across a fixed collar in pulled-back coordinates.

It remains to evaluate the leading first-derivative energies. In a fixed normal collar use y for unsigned distance into the relevant domain. Cut off smoothly in y by $\theta=1$ near zero, supported strictly in the collar. In the shell an approximation to $\dot\phi_i$ is
\[
          -\theta(y)e^{-ny}\chi(s) r_i(s)\cos(ns).
\]
Its Helmholtz residual in volume $L^2$ is $O(n^{1/2})$. Indeed the normal second derivative cancels the leading arclength second derivative at $y=0$ in the coefficient sense, leaving a pointwise bound $C(n^2 y+n+1)e^{-ny}$ plus exponentially small cutoff contributions. All coefficients are smooth on the chosen positive-radius patch, with arclength principal coefficient $1+O(y)$. The boundary error is rapidly small and the interior moments bounded. Thus by the fixed estimates the error in volume $H^2$ is $O(n^{1/2})$. Applying P shows that $\dot p_i$ differs in $H^1$ by $O(n^{1/2})$ from
\[
 L_i^\pm=\theta(y)n e^{-ny}\chi r_i\,e^{\pm im\varphi}
                     \big(-A_\ell\cos(ns)+B_\ell\sin(ns)\big),       \tag{D4}
\]
where $(A_r,B_r)=(a,-b)$ and $(A_z,B_z)=(b,a)$. In fact the normal derivative toward B's exterior is $-\partial_y$ on the inside. The coefficients of the tangential derivative at distance y differ by $O(y)$ from their wall values; differentiating the smooth amplitudes costs only the stated error. The sign of the sine term comes from differentiating $-\cos(ns)$.

Use exactly (D4) also on the exterior, now with exterior distance. The boundary difference from $\dot V_i$ is $O(n^{1/2})$ in $H^{1/2}$ by the preceding trace bound and $v\partial_\nu(p-V)$. The exterior volume Helmholtz residual is $O(n^{1/2})$ in the dual of $H^1$ tests with zero B trace. To check, its coefficients multiplying sine or cosine have $L^2$ norms $O(n^{3/2})$ even after a single s derivative of the coefficients alone: the bound before taking norms is $C(n^3 y+n^2+n)e^{-ny}$ plus exponentially small terms. Integrate the oscillating factor once by parts in s, gaining $1/n$ with no boundary terms. This includes the smooth volume Jacobian and any angular term. The cutoff vanishes near the free sphere. The fixed exterior estimate now gives volume $H^1$ error $O(n^{1/2})$ from (D4), including control of the outer sphere trace.

For both domains the leading energy is therefore the energy of (D4) with error $O(n^2)$, since its $H^1$ size is $O(n^{3/2})$. In the normal and meridian tangential gradient products the leading trigonometric sum is
\[
 (-A_\ell\cos(ns)+B_\ell\sin(ns))^2+
 (A_\ell\sin(ns)+B_\ell\cos(ns))^2=1 .
\]
Terms from derivatives of smooth amplitudes, angular derivatives, metric differences $O(y)$ and volume Jacobian differences $O(y)$ cost $O(n^2)$ or less after integration. The leading normal integral is $\int_0^\infty n^4 e^{-2ny}dy=n^3/2$. Each energy of first derivatives is thus $n^3\int\chi^2 r_i r_j\,dS/2+O(n^2)$. The second derivative doubles this on each side. Formula (D3) proves (D2). This calculation uses the outgoing boundary condition on the exterior solution and keeps the shell field independent of that solution.

# Lemma 4. Controlling rank and first variations

## statement
In Lemma 3 the corrections may additionally enforce zero first variations of every matrix in (D1), in the fixed frame convention. On any smaller open subpatch one can choose arbitrarily many nonzero disjoint bumps, with one such corrected velocity per bump. For all sufficiently large fixed n the resulting exactly tuned family has the following property. For every sufficiently small nonzero parameter its two shell far patterns
\[
       g_i(\omega)=-(4\pi)^{-1}
          \int_{\partial A}e^{-ik\omega\cdot y}\partial_{\nu_A}\phi_i(y)\,dS_y
\]
are linearly independent over the reals.

## proof
Use a finite real linear map on graph velocities consisting of the moments and all matrix derivatives after automatic first-order tuning (project a velocity to the moment kernel with the three fixed correctors). Its components are integrals against smooth densities on the open patch. Here is one justification that also avoids high frequency assumptions on the shape derivative. For a moment-zero velocity, differentiate (D3) once. Integrating base solutions by parts leaves smooth multiples of v and integrals of traces of $\dot p$ on both walls against smooth functions, since $\dot V=\dot p+v\partial_\nu(p-V)$ on B. For the A terms or $D_A^\ell$ themselves one can move the exterior map onto the smooth testing factor by reduced bilinear symmetry. At A, derivatives of the shell jets there are tangential differential expressions in $\partial_{\nu_A}\dot\phi$ (and its zero boundary value), by the equation. At B the first derivative traces use $-v r_i$ and $\partial_\nu\dot\phi$. Integrate tangential derivatives by parts, using full smooth angular lifts if needed at a pole. A functional $\int_{\partial\Omega}l\partial_{n_\Omega}\dot\phi$ for smooth l is a smooth pairing with the Dirichlet data. Indeed solve for an axial test solution with trace l (take its axial average) and with Helmholtz source in the span of the two interior moment tests, choosing the coefficients to satisfy the two Green compatibility conditions. The Dirichlet Fredholm alternative gives a smooth solution. Green's identity and the zero interior moments then give the pairing with its smooth normal derivative. This proves the smooth-density statement including the finite-rank projection to the moment kernel. The image of the finite real linear map has a basis supplied by finitely many fixed smooth compactly supported velocities. Subtract an image right inverse applied to the oscillatory velocity. Integration by parts in s gives rapid smallness in all fixed norms of this correction. Thus Lemma 3 applies. Choose supports of the main bumps pairwise disjoint. They can all be taken within the specified smaller subpatch, while all corrections stay within the original patch.

It remains to verify actual rank. Write $\mathcal R$ for the material normal traces on A of its real axial Dirichlet eigenspace at $k^2$, possibly zero. A silent real combination of the shell far patterns forces the same combination of inner normal traces into $\mathcal R$. Indeed its outgoing single layer with density the combined normal trace has zero far field and is zero in the connected exterior by Rellich. The trace is continuous and the exterior minus interior normal derivative equals negative density. The interior solution is real by Cauchy uniqueness, and is an axial Dirichlet eigenfunction with that normal trace. These jump statements follow as well from the distributional equation with negative surface density and the usual continuous trace of the weakly singular single layer.

Put $\mathcal L=\mathcal R+\operatorname{span}\{\partial_{\nu_A}\phi_i|_{\rm base}:i=1,2\}$. It is finite-dimensional. For each unit real parameter direction $\alpha$ combine velocities linearly to $v_\alpha$. For any real unit column d the derivative $\psi=\sum d_i\dot\phi_i$ has zero interior moments, zero A trace and B value
\[
                      -v_\alpha \sum d_i r_i .
\]
The B values of *all* smooth real axial Helmholtz solutions with zero A trace and A normal derivative in $\mathcal L$ span a fixed finite-dimensional subspace: the map to that A derivative is injective by continuation. Uniformly in both unit vectors the displayed B values have distance bounded below from this subspace for large n. They approach zero weakly in boundary $L^2$ uniformly, by the oscillations and finite number of amplitudes. Their squared norms equal
\[
       \tfrac12\sum_j\alpha_j^2\int\chi_j^2(\sum d_i r_i)^2\,dS+o(1)
\]
uniformly. Each Gram is strictly positive definite by patchwise independence. Thus $\partial_{\nu_A}\psi\notin\mathcal L$. For fixed sufficiently large n, continuity on the two compact unit spheres gives a strictly positive minimum distance of this derivative from $\mathcal L$, possibly very small and dependent on n. Project the two moving inner traces to $\mathcal L^\perp$. Their base values are zero and the linear term has that uniform lower bound times the parameter norm on real unit columns. The Taylor remainder is quadratic. Hence no nonzero real column can be silent at sufficiently small nonzero parameters. By Green's second identity with the testing plane the two-wall pattern definitions coincide. No use was made of nonresonance of A.

# Theorem. Outer-patch exclusion through every exact axial doublet

## statement
Fix any $k>0$ and real unit d in three dimensions. Use the sole coefficient-one incident $e^{ikd\cdot x}$, sound-soft exterior Helmholtz totals with Sommerfeld outgoing scattered parts, and their complete complex far fields. Consider any nonempty bounded connected open materials A and B with compact connected embedded one-sided complete smooth walls and connected own exteriors, $\bar A\subset B$, rotational about the same line parallel to d and both meeting it in open material. Suppose the axial Dirichlet eigenvalues of the shell satisfy $\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$, counting multiplicity. Use the matrices (D1) of Lemma 2 and the material normal conventions there, rotating and translating coordinates to this axis and $d=e_z$ with unchanged plane.

Fix A and prescribe any nonempty open meridian patch on the outer wall away from the poles. For every positive integer m there is an m-parameter real analytic family of smooth normal graphs supported in this patch through the given B, preserving the exact shell spectral condition, with independent velocities. For some constants $c,\eta>0$, at each parameter $t\in\mathbb R^m$ with $0<|t|<\eta$, every one of the six matrices in (D1) has smallest complex singular value at least $c|t|^2$ in the moving frames of Lemma 1. All these shells have two real independent pressure far patterns of Lemma 4, still have at least half the initial positive separation and do not match for the prescribed incidence. In particular simultaneous nonsingularity and real rank two hold on a relatively open dense subset of the exact shell class with fixed A, in smooth topology. The family can be chosen in any given smooth neighborhood of the starting shell.

The radiation obstruction itself applies at either real rank. Neither the starting shell nor an entire real rank stratum is excluded by this result. No existence of matching pairs is assumed.

## proof
Use an origin on the axis with $d\cdot x=0$. At the starting frame consider every singular matrix D of complex rank one in (D1). Choose a nonzero left null row $l^t$ and right null column u for each such matrix. The complex functions
\[
                  (l^t r)(r^t u),\qquad r=(r_1,r_2)^t,
\]
are each nonzero on an open dense subset of the patch by Cauchy uniqueness. Take a common smaller interval on which, after separate constant phase rotations, each has real part bounded below by a positive constant. This step is vacuous if none have rank one. Choose m nonzero disjoint bumps there. Use Lemma 4 for simultaneous cancellation of the first derivatives and the spectral tuning directions of Lemma 1. By disjointness, oscillatory norms and small corrections the velocities are independent for large n. A continuous finite-dimensional projection onto their span in graph coordinates and the inverse function theorem ensure a local parametrized submanifold.

For each unit direction $\alpha$ the first derivative vanishes and by (D2) the second derivative of each matrix has the form
\[
      -2e n^3\sum_j\alpha_j^2\int\chi_j^2 rr^t\,dS+o(n^3),
\]
where $e=1$ for a single derivative block or its wall difference and $e=2$ for a sum or difference of sums. Errors are uniform because the span is fixed in the estimate of Lemma 3. For starting rank zero the displayed leading matrices are uniformly definite after division by $n^3$, so the second derivative is uniformly invertible for sufficiently large n. For starting rank one its pairing between $l^t$ and u is bounded away from zero by construction, uniformly on unit directions. The differential of determinant on the matrix space at rank one is a nonzero scalar multiple of this pairing, by the adjugate identity.

Fix n sufficiently large for all these requirements and Lemma 4. For starting rank one the determinant therefore has modulus at least a positive constant times $|t|^2$ for all small nonzero t, by Taylor's formula with uniform remainder. Divide by a uniform upper bound on the larger singular value. For starting rank zero apply the second derivative estimate to the matrix itself. Initially invertible matrices remain so with a uniform positive lower bound. This proves the asserted common estimate. A further shrinking preserves smooth embedding, the separation and all stated topology by the collar diffeomorphisms, and places the family in the given neighborhood. Lemma 2 excludes matching.

The spectral and exterior maps are continuous under smooth graph perturbations by the same pullback estimates, with locally continuous frames under the exact spectral constraint. Real rank two is open by the positive determinant of the real Gram. Density follows from the constructed families at every starting shell, including those with interior material resonance. The constants are local; the argument never transports equality of far fields from one parameter to another.


Use AGENTS.md to verify the above proof for the statement.