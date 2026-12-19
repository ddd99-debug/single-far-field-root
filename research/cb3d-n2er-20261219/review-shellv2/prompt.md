Run_id: 20261219T065729Z_b44c20452577. Statement: 
For every prescribed $k>0$ and real unit direction d, consider only the coefficient-one plane $p(x)=e^{ikd\cdot x}$, the three-dimensional zero-Dirichlet exterior total on each complete wall and the Sommerfeld condition on its correction. There exist strictly nested nonempty bounded connected open materials with compact connected embedded one-sided smooth complete boundaries and connected exteriors, rotational about the same line parallel to d and meeting it in open material, with exactly one lower axial shell Dirichlet eigenvalue and an axial doublet at $k^2$, separated from index four. On the full doublet the transverse radiation tests of Lemma 1 satisfy
\[
                   2\sqrt{\det M_B}> |J|,\qquad M_B-M_A>0.          \tag{S6}
\]
Consequently the full complex far fields are different. The construction includes every fixed platform A of Lemma 3 as the inner material, with some outer material depending on it.

There are also examples with both walls real analytic in space, both nonspherical, both having arbitrarily many prescribed strict height reversals in the sense of at least that many turns, without a common horizontal reflection, and with A containing a ball of arbitrarily prescribed radius. One can require real rank two of the inner physical pressure transform of the real shell space. The strict tests persist on an open neighborhood relative to the exact spectral equations. These examples admit nonconstant real analytic parameter families of fixed positive separation bounded below along a compact parameter interval, still at the exact doublet. No wavelength-uniform lower bound on the separation is asserted.

On any connected finite-dimensional real analytic parameter manifold of exact doublets as above, locally realized by smooth ambient diffeomorphisms analytic in the parameters in every finite smooth norm, if $\det Z\ne0$ at one parameter then all matches lie in a proper real analytic zero set, discrete on a one-dimensional parameter manifold.. Proof:
# Lemma 1. The transverse test and a continuity principle

## statement

Use the following conventions throughout. Fix any $k>0$ and take $d=e_z$ by rotation. A legal material is a nonempty bounded connected open set in three dimensions, with compact connected embedded one-sided $C^\infty$ boundary and connected exterior. Use legal solids of revolution $A,B$ about the z-axis, meeting it in open material, with $\bar A\subset B$. A doublet means that the Dirichlet spectrum of $\Omega=B\setminus\bar A$, counted with multiplicity in angular order zero, satisfies
\[
 \lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4 .
\]
For a real orthonormal frame $\phi_1,\phi_2$ at the doublet let
\[
 P=\partial_{x_1}+i\partial_{x_2},\quad
 H_i=P\phi_i|_{\partial D},\qquad G_i=\partial_{\nu_D}(P\phi_i)|_{\partial D},
 \qquad D=A,B,
\]
always using the normal from the material into its own exterior. Thus $H_i=(\nu_1+i\nu_2)\partial_{\nu_D}\phi_i$ and both traces have the same angle factor $e^{i\varphi}$ with real meridian coefficients. Let $F_D H$ be the far coefficient with factor $e^{ik|x|}/|x|$ of the exterior outgoing Helmholtz solution with Dirichlet trace H. Put
\[
 (M_D)_{ij}=k\Re\int_{S^2}\overline{F_D H_i}\,F_D H_j,\qquad
 J=\int_{\partial D}(\bar H_1 G_2-\bar H_2 G_1)\,dS .
\]
Full surface area is used, in particular $dS=2\pi\rho\,ds$ after angular integration on a wall. Then J is real and independent of D, $M_D$ is positive definite, and a match for the sole incident plane $p=e^{ikz}$ requires
\[
          2\sqrt{\det M_B}\le |J|,\qquad
          \operatorname{tr}(G(M_B-M_A))=0
            \quad\text{for some real }G>0,\quad \det G=1 .        \tag{S1}
\]
A match means equality of the complete complex far fields of the two zero-Dirichlet exterior totals with Sommerfeld outgoing corrections.

The following continuity principle is also valid. On smoothly converging legal walls $D_n\to D$, suppose smooth complex boundary data $h_n\,dS$ have uniformly bounded total variation and converge weakly as measures to $\mu$ on the limit wall. Then the outgoing far fields converge uniformly, with limit depending linearly on $\mu$ and zero only if $\mu=0$.

## proof

The shell is connected. An exterior path for A toward infinity, up to first exit from B, brings every shell point to the common connected inner collar of the B wall. By the equations, Green's formula pairing $\overline{P\phi_1}$ with $P\phi_2$ gives the assertion on J, since after multiplication the angle factors cancel. For any nonzero real combination of the modes, the transverse trace cannot vanish identically. The transverse normal is nonzero on an open wall patch (for instance around a point of maximal radius). Zero Dirichlet and normal data on such a patch force zero by extension and continuation. Rellich uniqueness now gives positivity.

Under a match, by Rellich and continuation the two totals agree in the exterior of B. Thus $u=U_A|_\Omega$ has zero trace on both walls. Its real and imaginary parts are independent, since otherwise a real projection would vanish throughout the connected exterior of A, impossible on the distant axis by the undamped unit incident wave and the outgoing decay. Uniqueness gives axial symmetry. Write $u=\sum c_i\phi_i$, $c=x+iy$, $C=[x,y]$, $\delta=\det C\ne0$. At either wall the transverse derivative $PU_D$ is outgoing since $Pp=0$, with traces $\sum c_i H_i,\sum c_i G_i$ by smooth continuation from the shell, also at B. The two outgoing derivatives coincide outside B. For real meridian data the far-field Gram before taking the real part is already real. Indeed outgoing solutions have the form $e^{i\varphi}v(\rho,z)$. Green's bilinear identity pairing one of them reflected in $x_2=0$ with the other gives transpose symmetry of the reduced exterior Dirichlet-to-Neumann pairing, since the outgoing bracket at infinity vanishes. Thus for two real meridian traces, the conjugated Green bracket on the wall is $2i$ times the imaginary part of that reduced pairing, and at infinity equals $2ik$ times the far-field inner product. This proves the claim with the stated normalization. The imaginary flux for $PU_D$ is therefore
\[
 \delta J=\Im\int_{\partial D}\overline{\sum c_i H_i}\sum c_i G_i\,dS
   =\operatorname{tr}(C C^t M_D).
\]
Taking $G=CC^t/|\delta|$ and applying the arithmetic-geometric mean inequality to $G^{1/2}M_B G^{1/2}$ proves (S1). This argument does not attribute outgoing data to the real shell derivatives separately.

Here and below smooth convergence of walls means convergence as normal graphs in every fixed smooth norm. We detail the continuity argument since no uniform bound for the pointwise conormal data in a closing gap will be needed. For a smooth source f compactly supported in the open limit exterior, let $w_{n,f}$ solve
\[
                 (\Delta+k^2)w_{n,f}=f
\]
there with the domain replaced by the exterior of $D_n$, zero Dirichlet data and outgoing behavior. On fixed compact subsets of the open limit exterior the source support is admissible for all sufficiently large n. If $v_n$ is the outgoing solution of trace $h_n$, Green's bilinear identity yields
\[
                  \int v_n f=-\int_{\partial D_n} h_n\,\partial_{\nu_n}w_{n,f}.
\]
After smooth identification the normal derivatives on the right converge uniformly to the limit ones and have a bound $C_K\|f\|_2$ for support in each such compact K.

Here are details of the estimates. Use a fixed enclosing sphere, the outgoing sphere Dirichlet-to-Neumann operator on it, and a pullback of the wall collars equal to identity away from them. The form $\int(\nabla w\cdot\nabla\bar v-k^2w\bar v)$ minus the sphere operator pairing is invertible on the inner-zero-trace space. Indeed the sphere operator is bounded $H^{1/2}\to H^{-1/2}$ with nonpositive real part by its spherical Hankel multipliers, giving coercivity after a positive mass shift, and the homogeneous problem is unique by outgoing Dirichlet uniqueness. For the sign one can use $|xh_l^{(1)}(x)|^2=\sum_{j=0}^l (l+j)!\binom{2j}{j}(2x)^{-2j}/(l-j)!$ from the spherical Hankel finite expansion. Pullback gives norm convergence of the forms, hence bounded and convergent inverses. Taking the collar disjoint from K, homogeneous local Dirichlet estimates after pullback give the claimed boundary derivative control and convergence by Sobolev embedding. The same argument with a smooth boundary lifting gives continuity of the outgoing map on smoothly converging Dirichlet data. Neither assertion needs an interior spectral gap.

Consequently $v_n$ are locally $L^2$ bounded by duality and have a unique distributional limit in the open exterior. Interior elliptic estimates give smooth convergence on compact sets. The sphere representation on a fixed large sphere gives outgoing behavior of the limit and uniform far convergence. If the limiting far field vanishes, the limiting exterior solution vanishes by Rellich and continuation. Hence $\int\partial_\nu w_f\,d\mu=0$ for all such f. This identity on the fixed limit domain extends to smooth compactly supported sources up to the boundary: approximate in $L^p$ for $p>3$ by interior sources in a common bounding ball. The zero-trace solution operator is continuous into $C^1$ near the wall by the preceding energy bound and local boundary $W^{2,p}$ estimates (first use $H^2$ and its bounded-function embedding in dimension three). Given any smooth wall function, prescribe it as the normal derivative of a smooth zero-trace function w compactly supported up to the wall by normal coordinates. Take $f=(\Delta+k^2)w$ to get $w_f=w$. Thus $\mu=0$, proving the principle.

# Lemma 2. Smooth two-stage spectral tuning and the small-hole calibration

## statement

Let $a_1<a_2$ be the first two positive zeros of $J_0$. Choose R and H positive by
\[
 (a_1/R)^2+(2\pi/H)^2=(a_2/R)^2+(\pi/H)^2=k^2 .
\]
Use height $y=z+H/4$ (independent of the two transverse coordinates $x_1,x_2$), the cylinder $Q=\{\rho<R,\ 0<y<H\}$, and $o$ on the axis at $y=H/4$. In the three-parameter family
\[
 \left(\frac{\rho}{R(1+\sum_{j=0}^2\lambda_j\cos^j(\pi y/H))}\right)^{2n}
             +(2y/H-1)^{2n}<1
\]
for each sufficiently large **fixed** n the unperforated outer body can be tuned to a doublet at axial indices 2 and 3, with invertible differential of the three independent entries of the symmetric compressed spectral equation. After fixing such a tuning, for all small $\epsilon>0$ it can be retuned nearby with the ball of radius $\epsilon$ about o removed. There is a branch real analytic at each positive small radius.

More generally, for any smoothly converging outer bodies and arbitrary legal axial inner bodies shrinking into one fixed interior axis point, assume the shells have exact doublets and the unperforated limit has the same isolated doublet at indices 2 and 3. In converging frames
\[
                    J\to0,\qquad M_B\to M_*>0 .                    \tag{S2}
\]
For ball holes also $M_A\to0$.

## proof

We give details ensuring differential stability, beyond a degree argument at the limiting cylinder. Extend the Dirichlet inverse of $-\Delta$ by zero, including restriction of the load, to the axial $L^2$ of a fixed large ball. For the unperturbed rounded cylinders these compact operators converge in norm to the inverse on Q. For smooth outer convergence and a vanishing hole the same holds with the unperforated limit. To see this, take any bounded weakly converging sequence of loads and extend the solutions by zero. Energy gives a common $H^1_0$ bound in the large ball. Every $L^2$ subsequential limit vanishes a.e. outside the limit domain and belongs to its zero-trace space by the Lipschitz extension characterization. Interior compact tests are eventually admissible, except that they should avoid the limiting hole point. That restriction preserves density by a cutoff at radius r of gradient cost $O(r)$ in squared $L^2$ norm in three dimensions. Average tests over rotations. Passing to the weak equation identifies the limit; compactness of the limit inverse and testing nearly maximizing loads give norm convergence.

We record a useful parameter refinement. When deforming a domain by a fixed finite set of smooth ambient vector fields, use the map identity plus their linear combination, equal to identity near the large enclosing sphere. Identify $L^2$ spaces by the square root Jacobian pullback. Dirichlet forms on the undeformed domain depend analytically on parameters. On a common small complex polydisk their bilinear extensions are uniformly small bounded-form perturbations of the Dirichlet energy, using Poincaré in the large ball and the uniform derivatives of the maps. Inverting by a Neumann series gives holomorphic uniformly bounded inverses in fixed pulled coordinates, extended by zero on the large ball. A fixed small isolating contour around $k^{-2}$ gives projections of rank two by the norm convergence at zero and uniformly small perturbations. Applying them to two fixed limit basis vectors and multiplying by the inverse square root of their bilinear Gram gives frames; the Gram is uniformly close to identity. Compress the inverse minus $k^{-2}I$ to these frames, obtaining a symmetric matrix L. For real parameters the frames are orthonormal and $L=0$ is exactly the doublet equation. The matrices converge in $C^1$ on smaller real parameter balls: for each real parameter the pulled-back variational convergence follows by the same compactness proof with the fixed transformed coefficients. Here the limiting test space has the stated compact-test characterization in each application, and the limiting weak equation follows by testing against those eventually admissible functions. Uniform bounds on the holomorphic matrices give uniform derivative bounds through order two on smaller balls by Cauchy estimates, so pointwise convergence implies $C^1$ convergence by compactness. This reasoning also works for support limits with a dense compact-test characterization of the zero-trace space, as used below.

By separation the cylinder has only the $(1,1)$ axial mode below $k^2$. An orthonormal doublet is
\[
 F_1=c_1 J_0(a_1\rho/R)\sin(2\pi y/H),\qquad
 F_2=c_2 J_0(a_2\rho/R)\sin(\pi y/H)
\]
with nonzero normalizing constants. At zero the derivative of L for a field X is
\[
                      k^{-4}\int_{\partial Q}(X\cdot\nu)
                          \partial_\nu F_i\partial_\nu F_j\,dS .        \tag{S3}
\]
Indeed frame derivatives cancel at the scalar eigenvalue. Inverse differentiation contributes $-k^{-4}$ times the derivative of energy minus $k^2$ times mass. The latter derivative is the integral of the divergence of
\[
 X(\nabla F_i\cdot\nabla F_j-k^2 F_iF_j)
 -(X\cdot\nabla F_i)\nabla F_j-(X\cdot\nabla F_j)\nabla F_i
\]
by the eigen-equations; terms from the density identification cancel by the weak equations. The cylinder modes are smooth up to the edges, which have zero area. Taking horizontal radial scaling with factors $\cos^j(\pi y/H)$ gives zero cap terms. On the side the three products are nonzero constant multiples of $\sin^2(\pi y/H)$ times $1,\cos(\pi y/H),\cos^2(\pi y/H)$ in some order, so the Gram is invertible. The same is true if the fields are all multiplied by a common nonnegative smooth cutoff supported in $H/4<y<3H/4$ positive on an interval. Ambient cutoffs may localize them near the side.

Apply the parameter refinement first to the rounded cylinders with full scaling on their closure. The zero persists with invertible derivative by $C^1$ convergence, for example by the contraction map $\lambda\mapsto\lambda-L'(0)^{-1}L_n(\lambda)$ using the limiting derivative on a sufficiently small fixed ball. Fix a tuned n and use the same three shape controls localized to a collar of this outer wall so that the ball at o remains fixed. The outer shapes as functions of the original parameters can be realized by ambient maps there, using the ratio of the new radial factor to the tuned one and a cutoff. These maps are analytic in the parameters and admit exactly the same form proof. At the tuned point the derivative stays invertible, since at a scalar compression a continuous change of orthonormal frame acts on its derivative by fixed congruence. The vanishing-hole convergence and the same contraction give the second tuning. At any positive radius one can move the hole by a local dilation with cutoff depending analytically on the radius parameter, so local analytic implicit solutions agree by local uniqueness with the nearby branch (continuity follows by uniqueness in the contraction ball).

For the general assertion, spectral projections yield real frames converging in $L^2$. Interior estimates and boundary estimates after smooth pullback in a fixed outer collar give convergence there with all derivatives. Lemma 1 and independence of the transverse traces on the limiting unperforated body give $M_B\to M_*>0$. Compute J on a fixed separating sphere about the vanishing hole by Green transfer. Its limit vanishes by Green's formula for the regular modes throughout that ball.

For the spherical hole use a small fixed concentric sphere where the modes are bounded and $j_0(kr)$ is positive throughout its interior, with first Dirichlet eigenvalue above $k^2$ ($j_0(s)=\sin(s)/s$). Comparison of each signed mode with a fixed multiple of $j_0$ gives uniform bounds in the annulus by testing the positive part of the difference. Rescaled boundary estimates on the unit sphere give $|\partial_\nu\phi_i|=O(\epsilon^{-1})$. The data $H_i$ on the unit angular sphere have only order one, hence degree $l\ge1$. The outgoing far multiplier in modulus is $1/(k|h_l^{(1)}(k\epsilon)|)$, uniformly $O(\epsilon^2)$ by the positive polynomial in Lemma 1. Thus the far norm is $O(\epsilon)$, proving the last assertion without dropping the pressure by a surface area argument.

# Lemma 3. Tuning a chamber above a fixed platform

## statement

Fix a smooth legal axial A with top at $y=0$, material below that plane, with its top face containing the closed disk $\rho\le R+6\delta$ in a planar patch for some $\delta>0$. Here y is the vertical coordinate and R, H are from Lemma 2 (the origin for this construction is chosen independently of o). There exist smooth legal outer bodies $B(t)$ for all sufficiently small $t>0$ with exact doublets, $\bar A\subset B(t)$, converging smoothly as $t\downarrow0$ to a smooth outer body $B(0)$ touching A on an annular region of that face. The three outer controls of the compressed doublet equation have invertible derivative at each chosen positive t. In the limit the doublet is supported in an upper chamber whose part of the A wall is a planar disk. The remaining lower collar has a strict Dirichlet gap above $k^2$.

## proof

Use a small outward normal collar of A of fixed thickness $\eta>0$, with $\eta<H/10$. Take it within the tubular radius and small enough that any function on this collar vanishing on A has
\[
               \int |v|^2 \ \le\ c_\eta\int|\nabla v|^2,\qquad
                            k^2 c_\eta<1/2 .                        \tag{S4}
\]
In fact integration from the base of each normal, with Jacobian uniformly comparable to one, gives $c_\eta\le C\eta^2$. This remains true for functions on subcollars extended by zero across their outer Dirichlet boundary.

The outer parallel body has the horizontal top patch $y=\eta$ above the disk under consideration. Replace its top sheet over $\rho<R+5\delta$ by the graph
\[
           y=f_m(\rho)+t\chi(\rho)+\eta(1-\chi(\rho)).
\]
Here $0\le\chi\le1$ is smooth, one up to $R+2\delta$, zero from $R+3\delta$ on, strictly between the two in between. Let $f_m$ equal H on $[0,R-\epsilon_m]$, decrease smoothly and strictly from H to zero on $(R-\epsilon_m,R)$, and be zero from R on, with $\epsilon_m\downarrow0$. These profiles may be obtained by integrating a smooth positive bump flat at both ends of the transition and normalizing. Choose $0<t<\eta$. The replacement is smooth at the joins and the axis. The remaining wall below this disk is disjoint from the replacement: the material has a fixed inward collar below its top disk, all its heights are nonpositive and the entire parallel body above zero over the indicated disk has that horizontal top. The modified boundary is an embedded surface isotopic to the parallel wall by interpolating heights. It bounds a connected material with connected exterior, and for $t>0$ strictly encloses A. At zero the outer wall itself stays smooth.

First set $t=0$. The open difference outside $\bar A$ consists of
\[
                   C_m=\{\rho<R,\ 0<y<f_m(\rho)\}
\]
and the remaining subcollar L, independent of m. Their closures are disjoint: there is an annulus of width $2\delta$ of exact face contact, and the lower collar away from the top disk is separated from the central closed disk by compactness and small tubular radius. Both domains have the following zero-trace characterization in a larger ball: an $H^1_0$ function vanishing a.e. outside the domain belongs on restriction to its $H^1_0$. Indeed the only exceptions to the local smooth boundary argument are the seam circles $\rho=R$ or $\rho=R+2\delta$ in the plane. Bounded truncations converge in $H^1$. For a bounded truncation remove a tube around the exceptional circle, using cutoff zero through distance $s^2$ and one from distance s, linear in log distance in between. The squared gradient cost is $O(1/|\log s|)$ by the tubular volume element; the other error tends to zero by absolute continuity of the integrals. Away from these circles use the ordinary smooth zero-trace characterization with a partition of unity. The same holds for the separated union. Thus no extra transmission condition is silently used at the contact set. The collar spectrum is above $k^2$ by (S4).

Now apply the three ambient side controls of Lemma 2 with common cutoff in $H/4<y<3H/4$ and near the cylinder side, identical to the stated scaled velocities on that side where the height cutoff acts. They fix the collar and a neighborhood of A. As $m\to\infty$, the compact Dirichlet inverses on $C_m\cup L$ converge to those on $Q\cup L$ by the compact-test proof of Lemma 2: every compact interior set of Q is eventually retained, $C_m\subset Q$, and the lower component is fixed. The parameter refinement applies. The limiting differential is invertible by (S3), so for every sufficiently large m the upper doublet can be tuned at zero gap, still with invertible differential. The two modes vanish throughout L by (S4).

Fix one such m. At $t\downarrow0$ and before applying side controls, every compact test of the separated limit is admissible eventually. Every weak $H^1_0$ limit of zero extensions vanishes a.e. outside the union, since the additional closed contact set is on a surface of zero volume. The preceding trace argument identifies the limiting test space. Hence the inverse convergence applies again with convergent first parameter derivatives. Retune by the contraction argument near the zero-gap tuned point. This yields a branch with full-rank derivative and parameters tending to that point. The deformed outer walls have smooth convergence since m is fixed. The chosen maps preserve the unmodified annular strip and all the lower collar. The spectral frames can be chosen converging strongly in the ambient $L^2$, by the pulled-back projections and strong continuity of composition on $L^2$ under converging smooth diffeomorphisms with uniformly bounded Jacobians and inverses. Interior estimates and local smooth Dirichlet estimates give convergence of all derivatives on compact subsets of the limiting fluid and up to each fixed regular wall patch away from the contact. The modes in the upper chamber are independent, and the chamber after deformation remains connected by construction.

# Lemma 4. A strict two-wall comparison

## statement

In Lemma 3 the tuned frames satisfy, as $t\downarrow0$,
\[
                 J\longrightarrow0,\qquad M_A\longrightarrow0,\qquad
                          M_{B(t)}\longrightarrow M_*>0.           \tag{S5}
\]
In particular the two tests in (S1) fail separately for small positive t. The complex matrix
\[
 Z_{ij}=\left[\int_{\partial D}\bar H_i(\Lambda_D H_j-G_j)\,dS
                                             \right]_{D=A}^{D=B(t)}
\]
is then nonsingular. Here $\Lambda_D$ is the full outgoing exterior Dirichlet-to-Neumann operator in the material normal.

## proof

Use coordinates of the thin annular gap where $R<\rho<R+2\delta$ and $0<y<t$ above the top face. All references to this gap are local to the top normal collar. Other parts of A may fold in height. For a shell mode $\phi$ with norm one, a cutoff $\zeta$ which equals zero in the upper chamber and one in the lower collar, changing only across a fixed middle subannulus in the thin gap, satisfies
\[
 \int_\Omega(|\nabla(\zeta\phi)|^2-k^2|\zeta\phi|^2)
                           =\int_\Omega|\nabla\zeta|^2|\phi|^2.
\]
Indeed this is the weak equation tested with $\zeta^2\phi$. Such a cutoff can be constant one everywhere in the remaining lower part, varying radially in the strip and constant zero toward the raised central graph. The only connection between the two pieces is this strip. The product on the left is supported in the original parallel collar and obeys (S4) by zero extension with the cut made inside that collar. The right side is bounded by $C_\zeta t^2$ times the energy $\int|\nabla\phi|^2$ in the transition subannulus by one-dimensional Poincaré in y. For any integer N choose N successively more outward disjoint transition intervals between $R+\delta/4$ and $R+\delta$, each lying in the previous cutoff's one set. Starting from $\int|\nabla\phi|^2=k^2$ this gives
\[
          \|\phi\|_{H^1(\text{lower side beyond }R+\delta)}
                                 \le C_N t^N .
\]
The lower side includes the entire rest of the subcollar down around A, with the indicated radial cut only in the flat top strip.

On the A wall away from the open top disk of radius $R+3\delta/2$, Dirichlet estimates in balls of radius $ct$ give convergence to zero of derivatives of every fixed order. Indeed on this part the balls lie away from the upper chamber, are covered on their fluid side by the preceding estimate, and can be chosen to avoid the outer wall. On the flat transition part the graph height is at least t, with uniform slopes; away from the contact region the distance has a positive limit on compact sets. The A boundary is fixed and smooth. Rescaling to unit size costs only fixed powers of $t^{-1}$, for instance $C_j t^{-3/2-j}$ times the local $L^2$ norm for derivatives of order j on a smaller boundary patch, absorbed by choosing N large. On the omitted disk $H_i$ is identically zero as the transverse normal vanishes. Therefore the A traces $H_i$ tend to zero in every smooth norm, and J computed there tends to zero since on the disk its integrand vanishes and off it both first and second derivatives decay. The outgoing continuity gives $M_A\to0$.

To analyze the outer wall, for each real normalized mode the two conormal measures $r_D\,dS$, $r_D=\partial_{\nu_D}\phi$, have uniformly bounded total variation. Put $\Psi_\epsilon(s)=s/\sqrt{s^2+\epsilon^2}$. Testing the equation with $\Psi_\epsilon(\phi)$ gives
\[
                  \int \Psi_\epsilon'(\phi)|\nabla\phi|^2
                          \le k^2\int|\phi|.
\]
For each fixed smooth shell the limit inferior on the left is at least $\int_{\partial\Omega}|\partial_n\phi|$. In an inward normal collar, at every point with nonzero derivative, integrate in the normal variable over a sufficiently short monotone part. The change from distance to $|\phi|$ gives the limiting contribution $|\partial_n\phi|$ because $\int_0^b\Psi_\epsilon'(s)\,ds\to1$ for every fixed $b>0$ and the mass concentrates at zero. Keep only the normal gradient and use Fatou, with zero required at the other points. Thus the bound is uniform by Cauchy-Schwarz in the fixed housing ball.

The measure limits for $H_i\,dS$ on B are unique. For every smooth ambient test v,
\[
         \int_{\partial B} v r_B-\int_{\partial A}v r_A
                          =-\int_\Omega\phi(\Delta+k^2)v.
\]
The right side converges. Any two subsequential limits of the A conormals agree off the contact annulus by local regularity, and likewise for B. More precisely their differences as ambient measures coincide by this equation and are supported in the intersection of the limiting walls. There $\nu_1+i\nu_2$ on the limiting B wall vanishes. Multiplying on the B side by that factor gives the same limit on every subsequence because the normals converge smoothly under identification and total variations are bounded. Thus the principle of Lemma 1 applies. Here we use a smooth extension of the limiting transverse normal off the wall; uniform convergence on moving walls makes the resulting error vanish. On an open upper wall patch with nonzero transverse normal (take a sloping part of the rising graph outside the support of the controls), any nonzero real combination of the limiting upper modes has non-identically-zero normal derivative by Cauchy uniqueness. Hence the corresponding limiting transverse trace measure is nonzero. Injectivity in Lemma 1 proves positive definiteness of the limiting Gram, giving (S5).

Finally the bilinear reduced outgoing pairing is transpose symmetric, and the skew part contributed by the $H_i,G_j$ terms cancels in the difference because J is conserved. Thus Z is complex symmetric with entrywise imaginary part $M_B-M_A>0$ for all small positive t. This is also its Hermitian imaginary part, precluding any complex null vector.

# Theorem. Exact axial doublets with a fixed thick inner material and strict radiation obstruction

## statement

For every prescribed $k>0$ and real unit direction d, consider only the coefficient-one plane $p(x)=e^{ikd\cdot x}$, the three-dimensional zero-Dirichlet exterior total on each complete wall and the Sommerfeld condition on its correction. There exist strictly nested nonempty bounded connected open materials with compact connected embedded one-sided smooth complete boundaries and connected exteriors, rotational about the same line parallel to d and meeting it in open material, with exactly one lower axial shell Dirichlet eigenvalue and an axial doublet at $k^2$, separated from index four. On the full doublet the transverse radiation tests of Lemma 1 satisfy
\[
                   2\sqrt{\det M_B}> |J|,\qquad M_B-M_A>0.          \tag{S6}
\]
Consequently the full complex far fields are different. The construction includes every fixed platform A of Lemma 3 as the inner material, with some outer material depending on it.

There are also examples with both walls real analytic in space, both nonspherical, both having arbitrarily many prescribed strict height reversals in the sense of at least that many turns, without a common horizontal reflection, and with A containing a ball of arbitrarily prescribed radius. One can require real rank two of the inner physical pressure transform of the real shell space. The strict tests persist on an open neighborhood relative to the exact spectral equations. These examples admit nonconstant real analytic parameter families of fixed positive separation bounded below along a compact parameter interval, still at the exact doublet. No wavelength-uniform lower bound on the separation is asserted.

On any connected finite-dimensional real analytic parameter manifold of exact doublets as above, locally realized by smooth ambient diffeomorphisms analytic in the parameters in every finite smooth norm, if $\det Z\ne0$ at one parameter then all matches lie in a proper real analytic zero set, discrete on a one-dimensional parameter manifold.

## proof

For fixed A use Lemmas 3 and 4 and choose a sufficiently small **positive** t. The inequalities are strict and do not require the limiting domains as input once that shell is given. Either inequality contradicts a separate part of (S1). This comparison concerns auxiliary exterior radiation computed from the given shells. No auxiliary physical incidence or prescription of a trial far field is used.

We give the geometric details for the remaining assertions. Start with a large sphere of radius L with center at height $-L$, far larger than the desired contained ball radius and the platform radius. Replace its upper graph $-L+\sqrt{L^2-\rho^2}$ by that graph times a smooth cutoff zero through the desired platform (with spare margin), one before $\rho=L/2$, between zero and one otherwise. The material contains the original ball. On a short regular arc of the lower hemisphere away from the pole and equator, use radius as parameter and add to height a small smooth cutoff times a sine of sufficiently high fixed frequency in radius. Use a nondegenerate interval with cutoff one to obtain the required number of alternating signs of the height derivative. The perturbation has support away from the axial endpoints and keeps the two graphs disjoint, all perturbed heights strictly between the old extrema, and the desired smaller ball inside. This gives a legal smooth A. If desired use a scale arbitrarily close to one so $k^2$ is not an interior Dirichlet eigenvalue of A by discreteness and scaling, retaining the margin and turns. Choose $\eta$ sufficiently small in Lemma 3 to preserve the strict derivative signs on the parallel lower sheet, since the offset is $C^1$ close. The outer wall has distinct midpoint of its extreme heights from A since its top is $H+t$, its bottom is lower by $\eta$, and the controls do not change heights. A common horizontal reflection would require equal midpoints. All these strict conditions persist for small perturbations.

At this fixed smooth separated shell one can approximate both walls in smooth topology by real analytic surfaces and restore the three spectral entries exactly. We justify this step in detail. On an ambient compact ball take smooth rotation-invariant defining functions equal to signed distance in disjoint small wall collars and constant away from slightly larger collars on either side. Approximate in each finite smooth norm by real polynomials, then average over rotations to recover invariance. Such approximation follows by extending smoothly with a cutoff, Gaussian smoothing and truncating its entire series on compact sets with derivatives. A diagonal choice gives smooth convergence. The zero sets in the collars are real analytic normal graphs as embedded surfaces (analyticity follows from the polynomial equations, with the graph over a smooth reference only required to be smooth). The signs outside the collars in the ball remain strict. Take their bounded insides, ignoring any polynomial zeros outside the ball. Smooth collar closeness preserves legality, axial meeting and strict separation.

The three independent outer controls can first be replaced by polynomial equivariant velocities on the outer wall. Approximate ambient components as above and average the vector fields equivariantly, including reflection in a meridian plane. Independence is open by the form derivative or (S3) on a smooth boundary. Use a smooth localization equal to one on the outer wall collar and zero near A; the maps applied to the approximating outer walls are therefore analytic in space on their neighborhoods. Pulling back to the fixed shell by smooth collar identifications gives $C^1$ convergence of the three compressed spectral equations in the control parameters, by bounded form convergence and the same contour proof as in Lemma 2. The invertible derivative yields exact nearby zeros converging to the original parameters (center the new velocities at the fixed tuned shell). At these zeros the controls still have full rank. Smooth convergence in a separated shell gives convergence of the eigenframes in all boundary derivatives by elliptic estimates and hence of J and the radiation Grams by Lemma 1. The strict signs, gap, geometry and the nonresonant interior choice therefore persist. This continuity proves relative openness at the separated examples.

For the rank statement, if a nonzero real mode had
\[
       -\frac1{4\pi}\int_{\partial A} e^{-ik\omega\cdot y}
                      \partial_{\nu_A}\phi(y)\,dS_y=0
                                 \quad\text{on }S^2 ,
\]
the outgoing single layer of its conormal density would vanish outside A by Rellich. Its continuous zero trace and interior nonresonance give zero inside, so the normal jump forces zero density, contradicting Cauchy uniqueness. This is rank two for the map on the shell space, independently of the ranks of the tested matrices. The argument for (S6) itself did not require this choice.

Finally, at an analytic separated example scale only the inner body about an axis point near factor one and retune the outer wall by the three analytic controls. This is a nonconstant analytic family by the same analytic implicit equation (cut off the inner dilation away from its collar); the inner volume changes. Take a sufficiently small closed interval around one to retain all strict inequalities and a common positive wall distance. For the general parameter assertion a given ambient diffeomorphism need not preserve the axial subspace. We give the spectral selection on the full space. Choose fixed coordinates with the third direction d. If the common line can move, its transverse coordinates are those of the centroid of A, analytic by the change of variables formula on a fixed A chart. A transverse translation can thus fix the axis analytically without changing the plane, spectra or the pairings, using translated angular coordinates. Work locally from a base domain, with ambient maps equal to the identity at the base (precompose with the inverse of the fixed base map). For a fixed enclosing sphere the identifications can be cut off away from the moving walls by multiplying the displacement by a fixed smooth cutoff; near the base these are still diffeomorphisms by smallness in $C^1$.

On the physical full shell take the Dirichlet form with domain $H^1_0$,
\[
   \int_\Omega \left(|\nabla u|^2+\tau |Xu|^2\right),\qquad
   X=-x_2\partial_{x_1}+x_1\partial_{x_2},\qquad \tau>k^2 .
\]
It is bounded and coercive in the form norm on this bounded domain. Rotational invariance yields the orthogonal Fourier decomposition for mass and form. The order m block shifts the ordinary Dirichlet eigenvalues by $\tau m^2$, as $X$ acts there by $im$. Thus at every parameter the only modes at $k^2$ for this form are the desired two axial modes, even if the unmodified Laplacian has other modes at $k^2$. On pulling back to the **full** fixed form space the extra term has analytic coefficients by the chain rule (the pulled vector field uses the inverse Jacobian matrix and the coordinates of the ambient map). Choose a small circle around the isolated double eigenvalue at the base; the resolvents of the pulled form minus contour parameter times pulled mass exist locally uniformly by the inverse Neumann series, as operators from the form dual to the form space. Contour projection composed using the pulled mass therefore selects an analytic rank-two bundle locally, which must consist exactly of the axial doublet since those two modes persist by hypothesis. Project and orthonormalize a real base frame in the moving mass. No symmetry of the coordinate changes is needed. The pulled eigenmodes are analytic also in every fixed Sobolev norm by boundary regularity in analytic parameter form: for example invert the shifted Dirichlet operator $-\Delta+1$ after pullback from $H^j$ to $H^{j+2}\cap H^1_0$ by a local Neumann series, starting at $j=0$ and iterating with right side $(k^2+1)\phi_i$ in pulled coordinates. Here use plain composition for the differential equation after undoing any Jacobian density factors. Boundary data and normals thus depend analytically in the required norms. For the lifted transverse data use the full Cartesian derivatives $(\partial_{x_1}+i\partial_{x_2})\phi_i$ and their material normal derivatives. This avoids division by the radius at the poles or preservation of the angular factor by the pullback. The exterior sphere form of Lemma 1 after pullback is an analytic family of invertible operators locally, choosing collar identifications supported inside the sphere. Its inverse and a fixed trace lifting give analytic dependence also of the pulled exterior Neumann pairing by the weak form. Consequently $\det Z$ is analytic and invariant under orthonormal frame changes since Z transforms by orthogonal congruence. At a match the coefficient vector c in Lemma 1 satisfies $Zc=0$ by the full transverse outgoing condition. The identity theorem applied to $|\det Z|^2$ proves the assertion; it does not propagate the strict signs of (S6) through the parameter manifold.

Rotate the examples to any prescribed d. The proof constructs exact spectral shells, not incident-calibrated coincident fields. It provides no universal failure of (S1) at arbitrary thickness and no lower bound of two lower levels for all matches.


Use AGENTS.md to verify the above proof for the statement.