Run_id: 20261219T064514Z_8521e1f451d5. Statement: Let $k>0$, $d$ a prescribed real unit direction, and choose the z-axis parallel to d with origin at $d\cdot x=0$. Let $A,B$ be bounded nonempty connected open coaxial rotational materials meeting this axis in open material, with compact connected embedded one-sided $C^\infty$ full boundaries, connected own exteriors and $\overline A\subset B$. Suppose the entire axial Dirichlet spectrum on $\Omega=B\setminus\overline A$ at its first three levels counting multiplicity satisfies
\[
                      \lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4 .
\]
Let $\phi_1,\phi_2$ be a real basis of this axial doublet and $r_i=\partial_\nu\phi_i$ their traces of material-normal derivatives at $\Sigma=\partial B$. Write $\nu=(a,b)$ in $(\rho,z)$ components, $\tau=(-b,a)$, $H=\operatorname{div}_\Sigma\nu$. Let $\Lambda_1$ take the exterior outgoing Dirichlet solution for order-one angular data $e^{i\varphi}h$ to its $\partial_\nu$ with the same factor removed. On smooth real axial pairs define
\[
 S_{ij}=\int_\Sigma a r_i\{\Lambda_1(a r_j)+H a r_j+b\partial_\tau r_j\}\,dS,
 \qquad
 J=-\int_\Sigma ab(r_1\partial_\tau r_2-r_2\partial_\tau r_1)dS,
 \qquad M=\Im S
\]
(entrywise imaginary part). Use full area. All quantities use only the fixed outer material and the shell eigenspace.

If the sound-soft exterior Helmholtz total fields for the sole unit plane $p=e^{ikd\cdot x}$, with Sommerfeld outgoing corrections, have identical complete complex far fields, then $\det S=0$. This condition corresponds to the transverse block $L_B+iM_B$, and is necessary at either real rank of the shell pressure far transforms.

For **every** such exact spectral pair, fixed B and arbitrary open inner meridian patch away from the axis, there is a one-real-parameter analytic normal-graph deformation of A supported in that patch, through the given pair and staying at the exact indicated spectral position, such that the following three quantities are all nonzero at every sufficiently small nonzero parameter:
\[
 \det S,\qquad
 4\det M-J^2,\qquad
 \det\begin{pmatrix}
  \int_\Sigma r_1\cos(kz)&\int_\Sigma r_2\cos(kz)\\
  \int_\Sigma r_1\sin(kz)&\int_\Sigma r_2\sin(kz)
 \end{pmatrix}.                                                   \tag{J5}
\]
Their orders of vanishing at the base in an analytic basis are at most eight, eight and four, respectively. Along this arc the first quantity gives a strict physical exclusion, independently of the sign of the second. The third certifies real rank two. The simultaneous nonzero conditions are open dense among the indicated exact shells with fixed B, also locally with arbitrary such patch support. The arc can be chosen to break any common horizontal reflection. The construction can be localized about fixed positive wall separation, with at least half the initial distance retained. It does not assume a matching reference pair, a small inner body, or a spectral hypothesis on either material itself. It does not prove density **inside** the rank-one stratum and does not exclude the base point when the determinant vanishes.. Proof:
# Lemma 1. Local coordinates with a fixed outer material

## statement
Fix $k>0$ and choose the z-axis. Let $A,B$ be nonempty bounded connected open rotational materials meeting this axis in their interiors, with smooth compact connected embedded one-sided complete boundaries, connected own exteriors and $\overline A\subset B$. Use $\Gamma=\partial A$, $\Sigma=\partial B$, $\Omega=B\setminus\overline A$, and normals $\nu$ pointing out of each material, hence into the shell at $\Gamma$. Throughout, functions on either wall without an angular factor are axially symmetric, and wall integrals use full area $dS=2\pi\rho\,ds$ with meridian arclength $s$. Products in Green identities and derivatives of functionals are bilinear. In the **axial** Dirichlet spectrum of $\Omega$ suppose
\[
                  \lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4 .
\]
Take a real orthonormal basis $\phi_1,\phi_2$ of this eigenspace V, with traces $v_i=\partial_\nu\phi_i|_\Gamma$, $r_i=\partial_\nu\phi_i|_\Sigma$. Let I be any open patch of the inner meridian, of positive radius. We use arbitrary real smooth meridional graph velocities supported compactly inside I, with the corresponding rotations understood.

Keep B fixed. There are three such velocities $b_\alpha$ and local normal graph coordinates
\[
   g(h)=h+\sum_{\alpha=1}^3 t_\alpha(h)b_\alpha,\qquad
   h\in\mathcal T=\{h\in C_c^\infty(I;\mathbb R):
                     \int_\Gamma h v_i v_j=0,\quad i,j=1,2\}.
\]
These preserve the exact spectrum condition, with $t(0)=0$, $t'(0)=0$, and are real analytic in any finite list of parameters. A real basis on these shells can also be chosen analytically and normalized by two fixed linear observations at $\Sigma$ on each basis vector. Include a free right multiplication by $I_2+C$ with $C$ any small real matrix. Write $\mathcal R(h,C)$ for the pair of outer pressures in this chart. No assertion concerns variations preserving a particular real rank of the far transforms.

## proof
The shell is connected. Indeed, in the exterior of A any point of the shell has a path to infinity which up to first exit reaches the connected inner collar of the outer wall. If a linear combination of $v_i$ or of $r_i$ vanishes on an open patch then the corresponding mode has zero Cauchy data, so is zero by extension by zero and unique continuation. Consequently the three functions $v_1^2,v_1v_2,v_2^2$ are linearly independent even on I. On a subinterval where $v_1\ne0$, $v_2/v_1$ cannot be constant on any open subinterval. This argument also gives a nonempty smaller interval on which $v_1 v'_2-v_2 v'_1\ne0$.

For clarity, extend a small normal graph to a collar diffeomorphism by a fixed cutoff, identically the identity near $\Sigma$. Pull back the Dirichlet Laplacian, conjugating by the square root of the volume Jacobian for fixed $L^2$. It has common axial domain $H^2\cap H^1_0$ and depends analytically as a map of this domain to $L^2$ in the finite parameters, since all coefficient operations on small smooth graphs are analytic. A circle about $k^2$ separating this pair of eigenvalues gives an analytic rank-two spectral projection by a resolvent Neumann series. Projecting the base frame and orthonormalizing gives an analytic real frame. Elliptic estimates give the same finite-parameter regularity in every fixed Sobolev order: one may differentiate the pulled back eigencluster system using the Dirichlet inverse after a large positive shift, analytic on each fixed Sobolev scale by the same local inverse argument. The cluster matrix is real symmetric. At the double point its differential is $[\int_\Gamma h v_i v_j]$. Indeed the Eulerian derivative of $\phi_j$ has value $-hv_j$ on $\Gamma$ and zero on $\Sigma$, and the derivative of the system $(-\Delta-k^2)\phi_j=\sum_i\phi_i(\mathrm{cluster}-k^2 I_2)_{ij}$ paired with $\phi_i$ gives this formula by integration by parts. The shell outward normal at $\Gamma$ is $-\nu$.

Choose $b_\alpha$ so these three symmetric matrix derivatives span. The implicit function theorem gives the chart and $t'(0)=0$. The spectral gaps and the geometric hypotheses persist by continuity and the ambient diffeomorphism. This argument works in each finite list of graph variables with compatible jets by uniqueness. Finally use two fixed functionals on the outer pressures, namely integration against two smooth functions giving the identity matrix on $(r_1,r_2)$ by their independence. Renormalize the frame by the inverse of this observation matrix at nearby graphs, then allow the indicated free right multiplication. This proves the claims.

# Lemma 2. A smoothing first variation and a nonsmoothing second variation

## statement
Keep the hypotheses and coordinates of Lemma 1. Denote a chart point by $z=(h,C)$, with base $0$. On any sufficiently small inner subarc use a local smooth real coordinate x and take
\[
             u_n=e^{inx} \alpha(x),\qquad
             l_n=e^{-inx}\beta(x),\qquad n\to+\infty ,
\]
for arbitrary smooth compactly supported amplitudes there. In the following, subtract the three $b_\alpha$ corrections needed to put each input in the complexification of $\mathcal T$, and use zero frame increments. Complex tests mean complex-linear extensions of real differentials. Each correction is rapidly decreasing (faster than every inverse power of n) by integration by parts.

(i) $D\mathcal R(z)[u_n]$ and $D\mathcal R(z)[l_n]$, together with their derivatives at $z=0$ in any fixed finite list of chart directions of any fixed order, are rapidly decreasing in every smooth norm on $\Sigma$. For the mixed second differential $D^2\mathcal R(z)[u_n,l_n]$ the corresponding jets are at worst of polynomial growth.

(ii) Suppose smooth complex axial functions $F_i$ on $\Sigma$ annihilate all first differentials at 0:
\[
              \sum_i\int_\Sigma F_i\, D\mathcal R_i(0)[w]=0
                \quad\text{for every chart direction }w.
\]
If
\[
           \sum_i\int_\Sigma F_i\,D^2\mathcal R_i(0)[u_n,l_n]
                       =O(n^{-N})\quad\text{for every N}                 \tag{J1}
\]
for every such localized pair (in arbitrary local coordinates), then $F_1=F_2=0$. In fact it is enough in (J1) to have $o(n^{-3})$.

## proof
All inverses below are in the axial sector. At any tuned graph let $L=-\Delta-k^2$, let $\Pi$ be its orthogonal projection onto the axial kernel with Dirichlet conditions, and let $R$ be its reduced Dirichlet inverse, zero on the kernel. For arbitrary smooth boundary values define the reduced Poisson lift to have those values, to be orthogonal to the kernel, and to have L-image in the kernel. This is obtained by subtracting $RL$ of a smooth extension from the extension and taking out the kernel projection. The coefficients of the L-image are integrals of the data against the shell-outward pressures of an orthonormal frame, by Green's formula. These coefficients vanish for compatible data. This construction gives continuity in fixed smooth norms with a finite loss of derivatives by Dirichlet regularity, and allows smooth differentiation along the chart by the separated spectral projection and resolvent. In particular if the data are smooth, the lifts used below are smooth up to the boundary. The reduced normal map from inner Dirichlet data (outer zero) to inner $\partial_\nu$ is denoted D. It is bilinearly symmetric by Green's identity since each lift is orthogonal to the kernel. Here D differentiates into the shell.

For (i), the normal velocity corresponding to graph input $u_n$ at a nearby point is a smooth factor times its graph increment, namely the scalar product of the original and moving normals. The increment includes the tangent corrections from $t'(h)u_n$. At any tuned point the three Hadamard constraints continue to hold using the actual pressures, surface measure and normal velocity. These determine the corrections through a nonsingular three by three matrix, still nonsingular by continuity. Their right sides pair $u_n$ with smooth densities on the fixed patch. Thus the corrections are rapidly decreasing even after differentiation in any fixed smooth parameters. The Eulerian first derivative of a basis function solves $L\psi=0$ with outer value zero and inner value minus this normal velocity times its inner pressure, so it is the reduced Poisson lift up to a kernel combination.

The outer trace of the normal derivative of this lift is rapidly decreasing in all smooth norms, including after any fixed parameter differentiations. Here are details of the separation estimate. For inner input b and outer zero, pair the reduced lift with an arbitrary $L^2$ function f supported in a fixed collar of $\Sigma$, disjoint from the moving support collar. By Green's identity this gives
\[
              -\int_{\Gamma(h)} b\,\partial_{\rm shell\ outward}R f .
\]
Take f axial, sufficient for the norm. The pulled-back reduced inverse is smooth in the fixed parameters $L^2\to H^2$ by shifting on the kernel, with unchanged input near $\Sigma$. Near $\Gamma(h)$ the equation for $Rf$ has smooth source $-\Pi f$ with smooth norms controlled by $\|f\|_2$. Local Dirichlet estimates on successively smaller collars give the same bounds for any fixed number of derivatives of $Rf$ near the inner boundary. The argument applies after fixed parameter differentiations by induction, since derivatives on the operator act on earlier such solutions, and the pulled-back homogeneous Dirichlet condition is fixed. Integrating by parts in x now gives rapid decrease of the lift in outer-collar $L^2$, with all those parameter derivatives. The L-image of the lift is also rapidly decreasing in smooth norms by its coefficient formula. Local homogeneous-boundary estimates on the fixed outer collar give rapid decay for the outer pressure. The kernel combination is determined by the two fixed outer observations, whose derivatives under a graph variation with fixed frame parameter vanish. Hence its coefficients also decay rapidly, proving the first assertion. Polynomial bounds for mixed jets follow by differentiating the graph pullback construction in Lemma 1 to any fixed order. Each such derivative is continuous multilinear in the graph increments in a sufficiently high finite smooth norm (use the differentiated resolvent and elliptic estimates at that order), and the implicit corrections solve fixed size invertible systems. Each input has polynomial growth in each such norm.

For (ii), variations of the frame show $\int_\Sigma F_i r_j=0$ for all i,j. Thus there are smooth Helmholtz functions $w_i$ on the shell with inner value zero, outer value $F_i$. Denote their inner $\partial_\nu$ by $p_i$. In any tuned graph direction u, the first derivative of $\phi_i$ has inner trace $-u v_i$ and outer trace zero. Green's identity gives
\[
                \int_\Sigma F_i D\mathcal R_i(0)[u]
                       =\int_\Gamma u v_i p_i .
\]
Since such u exhaust the three moment constraints in I, $\sum_i v_i p_i$ on I is a complex linear combination of the three products $v_i v_j$. Subtract suitable fixed combinations of the $\phi_j$ from the $w_i$ to get
\[
                         v\cdot p=0\quad\text{on I}.                    \tag{J2}
\]
All dot products here are bilinear.

The Eulerian mixed derivative of $\phi_i$ still solves the homogeneous equation and has outer value zero. For the two corrected velocities $u,l$, its inner trace by differentiating the normal graph zero condition twice is
\[
             -u\partial_\nu \phi'_{i,l}-l\partial_\nu \phi'_{i,u}
             -ul\,\partial_{\nu\nu}\phi_i-g''[u,l]v_i .
\]
These derivatives can equivalently be computed in pullback coordinates by the chain rule up to the wall. Here $\partial_{\nu\nu}\phi_i=-H_\Gamma v_i$ by the zero trace, $H_\Gamma=\operatorname{div}_\Gamma\nu$. The last two terms vanish after multiplying by $p_i$ and summing by (J2). In $\partial_\nu\phi'_{i,u}$ the reduced part is $-D(u v_i)$, and the kernel terms are rapidly decreasing for the oscillatory inputs by (i) and its proof. Green's identity pairs the mixed outer pressure with $F_i$ by integrating the **negative** inner trace against $p_i$. The symmetry of D then gives, up to rapidly decreasing terms, the following expression for the left side of (J1):
\[
          -\int_\Gamma l_n\sum_i
           \{p_i D(u_n v_i)+v_i D(u_n p_i)\}\,dS .                    \tag{J3}
\]
We can drop the rapidly decreasing corrections in (J3) by continuity and polynomial bounds.

We compute the first noncancelling term in (J3). Use planar conformal coordinates $(x,y)$ on a neighborhood on the shell side of an inner subarc, flattening the arc to $y=0$, with $y>0$ on the shell side. Such a chart is obtained by choosing y positive harmonic on a smooth local planar subdomain sharing the arc, with zero boundary values on the arc and nonnegative nonzero data elsewhere, and then taking its local harmonic conjugate x. Boundary regularity and the Hopf lemma ensure a nonsingular smooth chart up to the arc. Put $\kappa=|\nabla y|$ in Euclidean meridian coordinates. With $\rho$ the cylindrical radius, conjugating an axial field $\psi$ by $\Psi=\sqrt{\rho}\,\psi$ changes the homogeneous equation into
\[
     (\partial_x^2+\partial_y^2+W)\Psi=0,\qquad
     W=\kappa^{-2}(k^2+1/(4\rho^2))>0 .
\]
The 3D measure in (J3) is $2\pi\rho\, dx/\kappa$ on the arc, and the original normal derivative is
$\kappa\rho^{-1/2}\partial_y\Psi-(\partial_\nu\rho)/(2\rho)\,\psi$.
In particular the sign of $\partial_y$ is positive here.

For a fixed smooth compactly supported boundary amplitude a in this coordinate, use data $e^{inx}a$ for $\Psi$, and zero away from this arc. Up to an $O(n^{-4})$ error in local boundary $L^2$, the inward derivative of $\Psi$ for the reduced solution is
\[
 e^{inx}\left[-n a+i a'
       +\frac{W_0 a}{2n}
       +\frac{D_1 a}{n^2}
       +\frac{-\tfrac12 W_0 a''+D_2 a}{n^3}\right],                 \tag{J4}
\]
where $W_0=W(x,0)$ and $D_1,D_2$ are fixed differential operators of order at most one, independent of n. To verify this expansion directly use
\[
 e^{inx-ny}\sum_{j=0}^{J} n^{-j} A_j(x,t),\qquad t=ny,\qquad A_0=a,
\]
cut off smoothly in y away from zero. Let $A_j$ for $j>0$ be polynomials in t with $A_j(x,0)=0$. Equating powers gives
\[
 (\partial_t^2-2\partial_t) A_j
    =-2i\,\partial_x A_{j-1}-\partial_x^2 A_{j-2}
        -\sum_{m=0}^{j-2} W_m t^m A_{j-2-m},
 \qquad W_m=(\partial_y^m W)(x,0)/m!,
\]
where negative indices vanish. Each right side admits one such polynomial solution, by descending degree. All coefficients remain compactly supported in x. After division by $\sqrt\rho$ this gives a trial lift with actual boundary values and residual $O(n^{1-J})$ in $L^2$ for L. Indeed Taylor remainders and finite polynomial factors in t are bounded with the exponential weight, while derivatives of the cutoff are supported away from zero. The trial projection on V (here referring to the eigenspace of Lemma 1) is rapidly decreasing by x integration by parts. Removing it and applying the reduced inverse to correct the residual changes the normal derivative by $O(n^{1-J})$ in boundary $L^2$. Taking $J\ge6$ suffices.

For the coefficients in (J4), the terms in $\partial_t A_j(x,0)$ have total weight j if x derivatives count one and $W_m$ counts $2+m$, by the displayed recursion. Terms without W are those for the harmonic equation. Their inward derivative acts as $-n+i\partial_x$ through every finite order. In fact for the constant-coefficient computation one may substitute $a=e^{i\xi x}$ and Taylor expand
\[
                -\sqrt{(n+\xi)^2-W_0}
           = -n-\xi+\frac{W_0}{2n}
             -\frac{W_0\xi}{2n^2}
             +\frac{W_0\xi^2/2+W_0^2/8}{n^3}+O(n^{-4}).
\]
The corresponding decaying exponential in y, on factoring out $e^{-ny}$, has formal polynomial coefficients in t satisfying exactly the recursion and boundary normalization. Thus this checks all terms with no derivative of W by polynomial comparison in $\xi$, including the sign at $a''$. Any derivative of W has weight at least three, so through $j=4$ such terms involve at most one derivative of a. This proves (J4) without assuming an invertible unreduced shell map.

In (J3) apply (J4) with $a=\sqrt\rho\,\alpha v_i$ or $\sqrt\rho\,\alpha p_i$. All multiplication terms and first derivatives cancel by (J2) and its derivative. The second derivatives give
\[
       p\cdot v''+v\cdot p''=-2 p'\cdot v',
\]
where primes are x derivatives. Thus (J3) equals
\[
           -\frac{2\pi}{n^3}\int \rho W_0\,\alpha\beta\,
                    p'\cdot v'\,dx+O(n^{-4}).
\]
It follows that $p'\cdot v'=0$ on each tested arc. On a subarc where $v_1v'_2-v_2v'_1\ne0$, write $p=\lambda(-v_2,v_1)$ by (J2). Then $\lambda'=0$. On this subarc the Cauchy data of $w_i$ are therefore constant combinations of those of the two shell modes. Cauchy uniqueness and continuation on the connected shell imply the same identities for the functions everywhere. In particular both outer values $F_i$ vanish, proving (ii).

# Lemma 3. A finite jet for any regular trace polynomial

## statement
Let $\mathcal P$ be a complex-valued real-variable polynomial of degree d on pairs of smooth real axial functions on $\Sigma$, given by continuous multilinear forms in the smooth topology. Require that, with all other slots fixed smooth, each slot is integration against a smooth complex axial function, depending continuously in the smooth topology on the other entries. Suppose $\mathcal P$ is not the zero polynomial. Then some derivative of $\mathcal P(\mathcal R(z))$ at $z=0$ of order at most $2d$, including order zero, is nonzero. If the polynomial transforms by a nonzero scalar character of the real basis change, the free frame increments are unnecessary in this conclusion.

## proof
We show that if the chart jets of a polynomial vanish through order $m\ge2$, then for any fixed smooth pair b the chart jets of its **ambient** directional derivative $\partial_b\mathcal P$ vanish through order $m-2$. Write F(z) for the smooth gradient pair of $\mathcal P$ at $\mathcal R(z)$, using the bilinear surface pairing. It suffices to show that the jets of F itself vanish through order $m-2$. All jet statements can be tested along finitely many chart directions at a time, with real directions extended multilinearly to complex test vectors.

Induct on $j=0,\ldots,m-2$. Suppose all lower-order jets of F vanish. For any j fixed directions let $F^{[j]}$ denote their derivative of F at zero. Differentiating
\[
             D(\mathcal P\circ\mathcal R)[w]
                 =\langle F,D\mathcal R[w]\rangle
\]
in those directions gives $\langle F^{[j]},D\mathcal R(0)[w]\rangle=0$ for every chart w. Next use
\[
 D^2(\mathcal P\circ\mathcal R)[u_n,l_n]
   =\langle F,D^2\mathcal R[u_n,l_n]\rangle
      +\mathcal P''(\mathcal R)[D\mathcal R[u_n],D\mathcal R[l_n]] .
\]
The left side after those j differentiations is zero at zero for each n. The last term after the differentiations is rapidly decreasing by Lemma 2(i), since all other fixed jets are smooth, and the continuous multilinear forms require only finitely many smooth seminorms. Only the term with all j derivatives on F remains from the first term by induction. This gives (J1) with $F^{[j]}$, hence it vanishes by Lemma 2(ii). This proves the descent. Iterating it d times starting with $m=2d$ would force every d-th ambient derivative to vanish, impossible for degree d. Degree zero is immediate. Under the character assumption the frame merely multiplies the chart function by a smooth nowhere-zero factor equal to one at the base, so it cannot reduce its order of vanishing.

# Theorem. Fixed outer wall, arbitrary inner patch, exact doublet and an order-eight obstruction

## statement
Let $k>0$, $d$ a prescribed real unit direction, and choose the z-axis parallel to d with origin at $d\cdot x=0$. Let $A,B$ be bounded nonempty connected open coaxial rotational materials meeting this axis in open material, with compact connected embedded one-sided $C^\infty$ full boundaries, connected own exteriors and $\overline A\subset B$. Suppose the entire axial Dirichlet spectrum on $\Omega=B\setminus\overline A$ at its first three levels counting multiplicity satisfies
\[
                      \lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4 .
\]
Let $\phi_1,\phi_2$ be a real basis of this axial doublet and $r_i=\partial_\nu\phi_i$ their traces of material-normal derivatives at $\Sigma=\partial B$. Write $\nu=(a,b)$ in $(\rho,z)$ components, $\tau=(-b,a)$, $H=\operatorname{div}_\Sigma\nu$. Let $\Lambda_1$ take the exterior outgoing Dirichlet solution for order-one angular data $e^{i\varphi}h$ to its $\partial_\nu$ with the same factor removed. On smooth real axial pairs define
\[
 S_{ij}=\int_\Sigma a r_i\{\Lambda_1(a r_j)+H a r_j+b\partial_\tau r_j\}\,dS,
 \qquad
 J=-\int_\Sigma ab(r_1\partial_\tau r_2-r_2\partial_\tau r_1)dS,
 \qquad M=\Im S
\]
(entrywise imaginary part). Use full area. All quantities use only the fixed outer material and the shell eigenspace.

If the sound-soft exterior Helmholtz total fields for the sole unit plane $p=e^{ikd\cdot x}$, with Sommerfeld outgoing corrections, have identical complete complex far fields, then $\det S=0$. This condition corresponds to the transverse block $L_B+iM_B$, and is necessary at either real rank of the shell pressure far transforms.

For **every** such exact spectral pair, fixed B and arbitrary open inner meridian patch away from the axis, there is a one-real-parameter analytic normal-graph deformation of A supported in that patch, through the given pair and staying at the exact indicated spectral position, such that the following three quantities are all nonzero at every sufficiently small nonzero parameter:
\[
 \det S,\qquad
 4\det M-J^2,\qquad
 \det\begin{pmatrix}
  \int_\Sigma r_1\cos(kz)&\int_\Sigma r_2\cos(kz)\\
  \int_\Sigma r_1\sin(kz)&\int_\Sigma r_2\sin(kz)
 \end{pmatrix}.                                                   \tag{J5}
\]
Their orders of vanishing at the base in an analytic basis are at most eight, eight and four, respectively. Along this arc the first quantity gives a strict physical exclusion, independently of the sign of the second. The third certifies real rank two. The simultaneous nonzero conditions are open dense among the indicated exact shells with fixed B, also locally with arbitrary such patch support. The arc can be chosen to break any common horizontal reflection. The construction can be localized about fixed positive wall separation, with at least half the initial distance retained. It does not assume a matching reference pair, a small inner body, or a spectral hypothesis on either material itself. It does not prove density **inside** the rank-one stratum and does not exclude the base point when the determinant vanishes.

## proof
Exterior uniqueness gives axial totals. Equality of the full far fields identifies the two totals outside B by Rellich and continuation. The restriction $u=U_A|_\Omega$ vanishes at both walls, with outer normal derivative the true pressure $q$ of B. It is a complex combination of the given real basis with nonzero coefficient column c. Indeed vanishing on an open set in the exterior of A would contradict the unit wave and decay of the scattered field at infinity. The Cartesian derivative $\partial_x+i\partial_y$ kills p, so its application to the total outside B gives an outgoing field, since differentiating the fixed-source exterior representation preserves the Sommerfeld expansion. The resulting field is $e^{i\varphi}\partial_\rho U_B$. Its wall value after removing the angular factor is $a q$. The normal derivative is $-H a q-b\partial_\tau q$ by the wall Hessian, since $\partial_{\nu\nu}U_B=-Hq$ and $\mathrm{Hess}(U_B)(\nu,\tau)=\partial_\tau q$. The same pressure comes from u by smoothness of $U_A$ across $\Sigma$. Thus $Sc=0$. This uses the transverse consequence of the actual incidence only, and does not claim to distinguish it from all other incident waves.

Each quantity in (J5) is a polynomial in the two pressure traces, of degree at most four, four and two respectively. Under right basis change by R, the first two transform by $(\det R)^2$ and the third by $\det R$, by congruence of S, M and alternation of J. The regularity of their slots in Lemma 3 follows as follows. The exterior outgoing Dirichlet map takes smooth data continuously to smooth Neumann traces by exterior well-posedness and boundary regularity. For the bilinear transpose in order one, use Green's identity with the opposite angular factor and the reflection $\varphi\mapsto-\varphi$. Both radial amplitudes use the same operator and the outgoing bracket at infinity vanishes. Thus the $\Lambda_1$ term is symmetric. At the poles, $e^{i\varphi}a$ is the smooth Cartesian normal component $\nu_x+i\nu_y$, and the product of the output with $a e^{-i\varphi}$ is smooth axial. The vector $ab\tau$ is smooth on the full surface since $a\tau$ is the surface projection of the unit axial vector. Hence the first-order term can be transposed by integration by parts on the closed surface without pole terms. Real and imaginary parts for real inputs and their polynomial products have the same smooth-slot property.

To check the first two polynomials are nonzero as ambient polynomials, choose two nontrivial smooth real bumps on disjoint subarcs with $a\ne0$ (there is such an arc near a positive maximum of radius). Use them as $r_1,r_2$ for this check only. Then $J=0$ and S is complex symmetric since both cross terms involving local derivatives are zero. Its entrywise imaginary part M is real symmetric positive definite. Indeed the quadratic flux on a real linear combination r is the imaginary part of
$\int_\Sigma \overline{e^{i\varphi}ar}\,\partial_\nu U_{ar}$ with $U_{ar}$ the outgoing solution for those data. By exterior Green's identity this is $k\int_{S^2}|(U_{ar})^\infty|^2\,d\omega$ in the $e^{ik|x|}/|x|$ convention, strictly positive for a nonzero combination by Rellich and nonzero data. Therefore S is invertible by the imaginary part of its sesquilinear quadratic form, and $4\det M-J^2>0$ for this ambient check. The third polynomial is nontrivial since $\cos(kz),\sin(kz)$ are independent on the wall, whose heights contain a nondegenerate interval. Nonvanishing implies real independence of the two complex polar values of
$-(4\pi)^{-1}\int_\Sigma e^{-ik\omega\cdot y}r_i(y)\,dS_y$
at the single direction $\omega=d$, hence independence of the full patterns. These are also the inner patterns by applying Green's identity to each shell mode and the free testing plane. Ambient tests by themselves are not spectral realizations.

Use Lemma 3 on the three polynomials after orthonormalizing the initial basis. The first nonzero homogeneous chart jets have the asserted degree bounds, and no free frame parameter is needed. By real polarization each nonzero jet has a nonzero diagonal evaluation on some tangent vector. In the finite span of these vectors, enlarged by any nonzero tangent direction if necessary, the product of the three diagonal polynomials is not identically zero since each factor is nonzero. Choose a nonzero real h there on which the product does not vanish. The graph $g(th)$ of Lemma 1 gives the required analytic arc. For sufficiently small t each nonzero leading coefficient gives a lower bound in modulus by half its modulus times the corresponding power of $|t|$. No sign continuation for the energy inequality is being used. All geometric and spectral requirements persist. Openness follows from continuity of the pressure frame on the separated cluster restricted to tuned graphs. Existence of arcs at every point gives density in the smooth topology; the argument works equally after restricting all graph changes to a smaller open patch. For a bounded B there is at most one horizontal reflection plane preserving B, since two would give a nonzero translation. If A shares that reflection, work on a small subpatch off that plane disjoint from its reflection. The nonzero graph supported there breaks it by uniqueness of tubular normal coordinates. An initially absent common reflection stays absent locally. Keeping the original positive distance up to a factor two follows by uniform convergence. These conclusions apply conditionally to every exact doublet geometry, including the nondegenerate fixed pairs, with no assertion of universal nonvanishing on the full locus.


Use AGENTS.md to verify the above proof for the statement.