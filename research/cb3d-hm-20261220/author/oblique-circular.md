# Real-pole instability on circular and analytic rims without rotational invariance

HM author argument. We combine the leading shape Hessian (L5), the mixed edge flux (F3) and the transverse jet argument of oblique-radial.md. Tangential derivatives of the edge coefficients enter the proof for nonrotational graphs. The graph can have arbitrary angular dependence subject to the continuation hypothesis below.

## 1. Statement

Use the graph equation (O2) at a positive real pole $k$, with circular disk $D=\{r=|u|<R\}$ and
$$
          f=0,\qquad \partial_r f=1\quad\text{at }r=R .
$$
Suppose for each member $V$ of the kernel that its primitive trace $\mathcal B V$ from oblique.md §3 extends as a planar Helmholtz solution across the rim. Then the real pole admits an upward perturbation, meaning poles at frequencies $k_t\to k$ with $\Im k_t>0$ on graphs $f+t h+t^2 h_2$ for real smooth velocities $h,h_2$ supported strictly inside an arbitrarily thin full inner collar, for all sufficiently small $t>0$. In the one-dimensional kernel case one may take $h_2=0$. The proof in §§2–5 is first given for this case. Section 8 removes the dimension restriction. For a $J$-even graph the same conclusion applies to either parity sector, assuming the continuation in that sector and using $J$-even velocities.

The extension assumption holds for **all** kernel vectors if the rotation family
$$
             \gamma\longmapsto f(\operatorname{Rot}_\gamma u)
          \quad\text{is real analytic into }C^2(\bar D).             \tag{C1}
$$
In particular one may use a finite angular Fourier sum with arbitrary smooth radial profiles that yield a smooth graph. Condition (C1) does not require a real analytic surface. The proof of this sufficient condition is in §6.

The extension assumption also holds whenever $\mathcal B V$ is the specified plane. For genuine smooth physical matches the earlier theorem (F1) is stronger, with neither a circle nor a dimension restriction and no appeal to a Hessian. The new point of this note is that a family of **auxiliary** real poles without physical smoothness still cannot be stable against all real deformations.

## 2. If upward motion fails

With a one-dimensional kernel, a vanishing order of at least two of the reduced scalar determinant gives an upward perturbation by (P4) and oblique-flux.md §6, using any interior patch. Assume the scalar root is simple. Suppose there is no upward perturbation on the chosen collar. Write $\zeta=V|_f$, $q=\psi_{xx}|_f$ for primal and transposed traces, and $C=\partial_k B_{f,k}(V,\psi)\ne0$. By (L5)–(L6) on every interior patch with nonzero traces,
$$
 \zeta q/C\ \text{is real},\qquad
 d(\zeta/\overline{(q/C)})\ \text{is parallel to }d\arg q
                        \quad\text{where }d\arg q\ne0.              \tag{C2}
$$
For the second conclusion write $q/C=\rho\bar\zeta$ and apply (L6) to $\rho$ and the phase of $\zeta$. On $q\ne0$ the second conclusion extends through zeros of $\zeta$ by continuity as in oblique-levels.md §5. In particular the ratio is constant along every connected regular level of the phase. These conclusions require no persistence of the real pole on nearby graphs. In the parity version we only need a small subarc disjoint from its reflection. The reflected high-frequency test in (L5) gives the same leading integral again, since the two local expansions are supported on disjoint patches and the two products are even.

The field $Z=\psi_x=Z_b$ of (F6) has a nonzero singular coefficient $b$. By (F3) choose an open rim arc on which $\Im(\bar b\,c_b)>0$. Shrink the arc as needed. The argument after (L9) shows the phase of $b$ is constant there. In detail the ratio in (C2) tends to zero at the rim, since $q$ has order $r_{\rm edge}^{-5/3}$ and the local energy of $V$ bounds $\zeta$ by $O(r_{\rm edge}^{-1/2})$. If the phase of $b$ varied, an open set of regular levels would reach the rim and force $\zeta=0$ on an open patch. This is impossible by the Cauchy uniqueness used in (P5).

Using constant complex scalings of $Z$ and $V$, we can therefore arrange
$$
     b\ \text{real nonzero on the arc},\qquad
     \Im c_b\ne0,\qquad
     \zeta q\ \text{real},\qquad
     \zeta/\bar q\ \text{constant along regular levels of }\arg q.
                                                                    \tag{C3}
$$
Use the corresponding scaling of the primitive $W$ of $V$. The field $U=W+\mathcal B V$ is defined on a full rim neighborhood inside the lower domain by the extension hypothesis. It satisfies $U_x=V$, has finite energy, and is mixed with zero Dirichlet trace at the graph and zero Neumann trace on the exterior plane. Its first singular power $2/3$ is absent by (E2) and $V\in H^1$. It is locally $H^2$ up to this edge. We will use only these mixed conditions. No smooth extension of $U$ through the graph is being assumed.

## 3. The local coefficients including angular derivatives

Let $\ell=R\vartheta$ be arclength along the rim and $\kappa=1/R$. For each component of $U,Z$ use $y=\sqrt r$ times that component. Before transverse coordinate changes the equation is
$$
    \left[\partial_x^2+\partial_r^2+k^2+
                \frac{R^2}{r^2}\mathcal D\right] y=0,\qquad
    \mathcal D=\partial_\ell^2+\frac{\kappa^2}{4},\qquad
    \mathcal L=\mathcal D+k^2 .
$$
Apply the coordinate construction of oblique-radial.md §3 at each $\ell$, with the coefficients $\gamma_2,\gamma_3,\gamma_4$ now smooth functions of $\ell$. Write $w=s e^{i\theta}$ and $\alpha=3\pi/4$. We have
$$
       (r-R)-i x=w+\gamma_2(\ell)w^2+\gamma_3(\ell)w^3+\gamma_4(\ell)w^4+O(s^5).
$$
All derivatives in $\ell,s\partial_s,\partial_\theta$ of the remainder have the same order. At $\theta=0$ the Neumann endpoint is unchanged and at $\alpha$ the Dirichlet condition is exact. As in (R4) the graph traces of the physical $x$ derivatives are the corresponding $s^{-1} y_\theta|_\alpha$ times a common nonvanishing real function. The differentiation in $x$ here holds $\ell$ fixed.

Put $\tau=\log s$, and let $T_2$ be the real vector field on the transverse plane with complex velocity $w^2$. Thus $T_2=s(\cos\theta\,\partial_\tau+\sin\theta\,\partial_\theta)$ and
$$
              T_2\Re w^\mu=\mu s^{\mu+1}\cos((\mu+1)\theta).
$$
The derivative in $\ell$ at fixed physical transverse coordinates becomes
$$
           \partial_\ell-\gamma_2' T_2+O(s^2)(\partial_\tau,\partial_\theta).
$$
Indeed one differentiates the coordinate change at fixed physical point and inverts its transverse differential. The square of this expression has first corrections $-2\gamma_2'T_2\partial_\ell-\gamma_2''T_2$. Consequently the logarithmic equation through degree three is
$$
 \begin{split}
 0={}&(\partial_\tau^2+\partial_\theta^2)y+s^2\mathcal L y\\
     &+s^3\cos\theta\,(4\gamma_2\mathcal L-2\kappa\mathcal D)y
       -s^2 T_2(2\gamma_2'\partial_\ell+\gamma_2'')y+s^4\mathcal R y .
 \end{split}                                                       \tag{C4}
$$
Here $\mathcal R$ has order at most two with bounded smooth coefficients and bounded derivatives in the three strip variables, on smaller arcs. In deriving (C4), the transverse Laplacian has the same conformal factor as in (R4) and $R^2/r^2=1-2\kappa s\cos\theta+O(s^2)$. Keeping the term with $T_2$ matters when the second wall jet varies along the rim.

Let $\mu_0=-2/3$, $d=4/3$, $\mu_j=\mu_0+jd$. For a real component starting at exponent $\mu=\mu_j$, let $a(\ell)$ be the leading amplitude of $s^{-1}y_\theta|_\alpha$ after removal of $s^{\mu-1}$. On any smaller arc with $a\ne0$ the formula replacing (R6) is
$$
 \begin{split}
 \left.s^{-1}y_\theta\right|_\alpha
      &=s^{\mu-1}a\left(1+b_1s^d+E_2s^2+b_2s^{2d}
                                             +E_3s^3+o(s^3)\right),\\
 E_2(\mu,a)&=-\frac{\mathcal L a}{4(\mu+1)a},\\
 E_3(\mu,a)&=\sin\alpha\left[
      \frac{(4\gamma_2\mathcal L-2\kappa\mathcal D)a}{4(\mu+1)a}
                  -\frac{(2\gamma_2'\partial_\ell+\gamma_2'')a}{2a}\right].
 \end{split}                                                       \tag{C5}
$$
The free coefficients $b_1,b_2$ need no further restriction. For the term involving $T_2$, solve the angular equation with right side $-\cos((\mu+1)\theta)$. The solution with homogeneous endpoints is
$$
      \frac{\cos((\mu+3)\theta)-\cos((\mu+1)\theta)}{4(\mu+2)} .
$$
Its derivative at $\alpha$ divided by $-\mu\sin(\mu\alpha)$ equals $\sin\alpha/(2\mu)$. Multiplication by the coefficient $-\mu(2\gamma_2'\partial_\ell+\gamma_2'')$ gives exactly the final term of $E_3$. The other two corrections in (C5) use the angular equations already solved for (R6).

For the strip estimates in this argument first localize in $\ell$. The principal flat operator acts only in $\tau,\theta$, so this localization commutes with it. Initially the field and all fixed tangential derivatives belong to the weighted transverse $H^2$ spaces of oblique-radial.md §4, with square integrability also in $\ell$. This follows for $U$ from (E2) and its annulus estimates, and for $Z$ from (F7) and the tangential estimates preceding it. The coordinate changes preserve these bounds. Differentiation in $\ell$ of the new coordinates introduces bounded strip vector fields. Higher scaled derivatives needed for such compositions follow by the local annulus estimates on balls of relative radius, inducting in unscaled tangential order as after (L9). One can equivalently perform those estimates directly in the present coordinates. For clarity, an order-$j$ tangential derivative adds commutator terms involving at most two scaled derivatives of lower tangential orders in the scaled elliptic estimates. The homogeneous endpoints are preserved and all coefficient derivatives in the scaled charts are bounded.

Every shift of weight for the flat strip inverse now works with all fixed $\ell$ derivatives on smaller arcs, since (C4) uses only finitely many additional derivatives, and a finite iteration requires only a finite number at the start. In particular a remainder in a given weight in transverse $H^2$ has the differentiated right side in weight higher by two, in $L^2$, before subtracting the explicit forced terms. After subtraction the order counts are those of (R6). For uniform slice bounds upgrade the final weighted remainder from transverse $H^2$ to transverse $H^3$ on smaller arcs, with one additional tangential derivative as well. Keep the purely transverse second derivatives of the remainder in the left side of the exact equation (C4). This gives a uniformly elliptic two-dimensional operator on unit strips with smooth bounded coefficients, close to the flat one, with Dirichlet and ordinary transverse Neumann endpoints. All terms involving $\ell$ derivatives on the right use at most one transverse derivative, and so belong to transverse $H^1$ at the final weight by the existing weighted $H^2$ bounds with arbitrary fixed $\ell$ derivatives. Explicit residual powers have the same or better bounds. Local $H^3$ estimates on overlapping strips and summation give the upgrade. For one $\ell$ derivative differentiate this argument, using the already upgraded order for the commutator with the transverse coefficients. Sobolev embedding in $\ell$ and in the two strip variables now gives the uniform face expansion (C5). For the leading and first phase limits of $q$ with their derivatives we use the stronger estimates of (L9), which are unchanged in the needed leading orders by the present real smooth ray reparametrization.

## 4. A primal leading term must occur on the chosen arc

At least one component of $U$ has a first nonzero coefficient on a subarc. Otherwise the repeated shifts just described give decay in all powers of $s$ on every compact subarc, in particular uniformly by strip and tangential Sobolev bounds. This would give infinite-order vanishing at a point of the arc. We justify that this is impossible for this mixed solution.

Lift $U$ to a harmonic function by multiplication by $e^{kt'}$ in a new real variable $t'$. Near a point of the rim use coordinates along the edge, transverse sector coordinates and $t'$. Flatten the sector so that the pulled-back metric has zero tangential-normal cross entries at each of its planar faces. For this step only, modify the sector chart as follows. The arclength and transverse coordinates are orthonormal at the vertex and their first metric errors are $O(s)$. Keep its map on the two faces, and on each face project its angular derivative orthogonally to the normal line of the true face. This changes the angular derivative by $O(s^2)$, with the same order under $s\partial_s,\partial_\ell$. Extend this derivative correction by angular cutoffs vanishing at both faces and prescribing the required endpoint derivatives, just as in the construction before (R4). The added displacement has bounded second Cartesian derivatives, first derivatives $O(s)$ and value $O(s^2)$. Thus the chart is $C^{1,1}$ on a small sector and its symmetric divergence coefficient $B$ is Lipschitz with $B(0)=I$ at the chosen point. Keep the extra coordinate unchanged.

On this sector times the two edge variables apply the frequency calculation of oblique-flux.md §3 on balls intersected with the sector, centered at that point. The vector $BX/\mu$ of that proof is tangent to both faces because $X$ is tangent there and the cross blocks vanish. On the Dirichlet face the derivative along this vector vanishes. On the Neumann face the conormal vanishes. Thus the extra face terms in Green's identity and in the Rellich divergence are zero. The surface integration by parts for $H'$ also has zero edge terms because the angular correction vector on the sphere is tangent to the faces. The calculation is justified by the $H^2$ regularity of $U$ noted in §2 and the Lipschitz coefficient. A zero spherical mass would give zero energy in the sector ball and hence vanishing, impossible by continuation and $V\ne0$. The same frequency inequality and lower power bound follow. This excludes the all-weight alternative. As the exponent list is discrete, take the earliest nonvanishing order on the arc and shrink to a subarc where its leading coefficient does not vanish. The order is $\mu_p$ with $p\ge2$, since the powers $-2/3,2/3$ are absent for $U$.

## 5. The two coefficient equations contradict the positive frequency

Use (C5) for the real and imaginary parts of $Z$ and $U$. For $Z$ the real part starts at $\mu_0$ and the imaginary part at $\mu_1$, with real nonzero leading trace amplitudes $B$ and $D_1$ on the arc by (C3) and (F2). Put $d_0=D_1/B$. It is real, nonzero and of fixed sign on a smaller connected arc.

By reality of the product in (C3), the first coefficient of $U$ is real. Call its trace amplitude $A_0$ at order $\mu_p$. The first imaginary trace coefficient must then occur at order $\mu_{p+1}$ and equal $-A_0 d_0$, by comparing the two products contributing to the imaginary part. These statements use the traces of (C5) with the common real factor suppressed. A missing imaginary term through this order would contradict the nonzero leading term of the other product. Shrink the arc once more to stay off zeros.

On the same arc with $s$ small,
$$
 \frac{\Im q}{\Re q}=d_0(\ell)s^d(1+o(1)),\qquad
 \frac{\zeta}{\bar q}=\frac{A_0(\ell)}{B(\ell)}s^{pd}(1+o(1)).
$$
The first expansion is differentiable in the scaled sense, with nonzero transverse derivative for small $s$, by (L9). For each sufficiently small scalar $t$ of the sign of $d_0$, the level $\Im q/\Re q=t$ is a connected graph over a fixed compact subarc. By (C3) the second ratio is constant on that graph. Dividing the latter by $t^p$ and letting $t$ tend to zero shows
$$
                      A_0=c B d_0^p,\qquad c\ne0
$$
with $c$ a real constant. Hence the four leading real amplitudes at orders $j=0,1,p,p+1$ equal
$$
                         a_j=B d_0^j                               \tag{C6}
$$
up to nonzero constants independent of $\ell$. Such constants cancel from both $E_2$ and $E_3$ in (C5).

For $j=0,1,p,p+1$ write $E_{i,j}=E_i(\mu_j,a_j)$. The products of the real trace of $U$ with the imaginary trace of $Z$ and vice versa have opposite leading coefficients and identical normalized expansions. As in §5 of oblique-radial.md, the free powers cannot contribute to orders two or three. Thus
$$
                 E_{i,p}+E_{i,1}=E_{i,p+1}+E_{i,0},
                                    \qquad i=2,3.                   \tag{C7}
$$
The quotient $(2\gamma_2'\partial_\ell+\gamma_2'')a_j/a_j$ in the last term of (C5) is affine in $j$ by (C6), so it disappears in this difference. In that expression $\gamma_2'$ and $\gamma_2''$ denote derivatives of the transverse chart coefficient. Subtracting the $E_2$ relation times the appropriate scalar eliminates the contribution $4\gamma_2\mathcal L$ from the $E_3$ relation. As $\kappa\ne0$, (C7) now gives the same difference identity for both lists
$$
                 \frac{\mathcal L a_j}{(\mu_j+1)a_j},
             \qquad
                 \frac{\mathcal D a_j}{(\mu_j+1)a_j}.
$$
Subtracting them gives
$$
        k^2\left[
          \frac1{\mu_p+1}-\frac1{\mu_{p+1}+1}
          -\frac1{\mu_0+1}+\frac1{\mu_1+1}
           \right]=0 .
$$
The bracket is strictly negative since $p\ge2$ and consecutive gaps are the same positive $d$. This contradicts $k>0$. The assumption of no upward perturbation is false. Specifically the proof uses the first variation if some phase product is nonreal, and otherwise a positive imaginary second derivative from (L5) if parallelism fails. The contradiction shows these alternatives cannot both fail.

## 6. Angular analyticity implies planar continuation

Under (C1) consider the physical rotation of the graph, with the fixed disk and the fixed odd end condition. The pulled-back Fredholm family on a fixed truncation is real analytic in the angle, by the explicit vertical translations and form bounds in oblique-poles.md §2. Kernel dimension at the given $k$ is constant because the graph family consists of rotations, acting on the **full** space even when the chosen pole is in one parity. Choose a local analytic basis of the kernel by the finite-dimensional block reduction with constant nullity. One may take the pullbacks to be the identity near a fixed open ball well below all the graphs.

For any one vector $V$ the actual rotated solution has real analytic coordinates in this basis. Indeed, in that free ball choose finitely many smooth compactly supported tests whose volume integrals separate the basis at angle zero. Such tests exist by independence and unique continuation. Their integrals against the basis are analytic by the energy-space dependence. Their integrals against the actual rotations of $V$ are analytic because a Helmholtz solution is interior analytic and all those rotations of the compact support remain inside a common free region for small angles. Inverting the finite matrix gives the claim.

Consequently the pulled-back primitive graph traces also depend analytically in $L^2(D)$. Here are details about the integration constant. Start on a fixed plane $x=-H$ below all graphs, with the relevant bounded disk of horizontal variables. The rotated outgoing primitive there is just the rotation of $W$ by uniqueness of the primitive, so its trace is analytic in angle by interior analyticity on that compact disk. From this plane to the graph integrate the pulled-back $V$ times the vertical Jacobian. The translations preserve $u$, are the identity at the starting plane and have analytically varying bounded vertical Jacobians. The fixed-fiber integration is bounded from $L^2$ of the fixed bounded slab to $L^2(D)$ by Cauchy–Schwarz. This proves the assertion.

Thus the rotation orbit of $G=\mathcal B V$ is analytic in $L^2(D)$. Its angular Fourier components have norms bounded by $C e^{-\epsilon|m|}$ for some $\epsilon>0$, by extending the periodic orbit to a small complex strip and shifting the Fourier contour. The components themselves are multiples of $J_{|m|}(kr)e^{im\vartheta}$. On any fixed compact radial interval the Bessel series gives
$$
       J_n(kr)=\frac{(kr/2)^n}{n!}\,(1+O(1/n))
$$
uniformly for large $n$, by bounding the absolute sum of all terms after the first relative to that term. Thus increasing the radius from $R$ to $R'>R$ increases the component $L^2$ bound by at most a constant times $(R'/R)^{|m|+1}$. Take $R'/R<e^\epsilon$. The series converges in $L^2$ on the larger disk and solves the equation there by distributions, hence extends $G$ as required.

## 7. Scope of the disk argument

The circular assumption enters where the constant nonzero $\kappa$ permits subtraction of the two coefficient equations without derivatives of curvature. The extension condition enters the use of a genuine local mixed field $U$ across the rim. Neither argument supplies such a continuation for a general smooth graph and arbitrary auxiliary pole. Section 8 handles higher geometric multiplicities under the stated continuation hypothesis. Sections 9–10 localize the regularity assumption and treat variable rim curvature. Section 11 gives a shorter dependency for the covector sign (C2). Section 12 states the local conclusion for smooth nonanalytic rims. The result moves poles on nearby graphs, and would need an independent upper-half-plane exclusion near the positive axis for a conclusion at a fixed graph.

## 8. Removal of the dimension restriction

The one-dimensional restriction in §2 can in fact be removed if **every** primal vector at the pole has the stated planar continuation. In particular (C1) suffices at any finite multiplicity. More precisely there are arbitrarily small upward perturbations supported strictly within the chosen collar, on a path $f+t h+t^2 h_2$ with real smooth velocities. A straight line suffices in the simple case as above. No assertion is made here that the quadratic correction is unnecessary in every multiple case. The parity version is unchanged.

We give the details separately since a Hessian of a single differentiable root is unavailable at a general multiple point. Use a matrix reduction $M$ of the outgoing form at the fixed real pole, with rows indexed by the transpose basis, columns by the primal basis, and write
$$
                   C=M_k,\qquad H(h)=M_f[h]
$$
at the base point, so (P4) gives the entries of $H$. If $C$ is singular, the diagonal elimination and highest-order block argument of oblique-flux.md §6 gives upward displacement with no smoothness of the primal field. We therefore take $C$ invertible and identify the range with the column coordinates by $C^{-1}$.

Suppose no upward perturbation as stated is possible. Then for each real admissible $h$ the matrix $-C^{-1}H(h)$ has only real eigenvalues. Indeed the first-order scaled characteristic matrix at frequency $k+t z$ is $z C+H(h)$, and reversal of $h$ reverses the limiting roots. Root counting at an upper root would give the forbidden displacement. The real-spectrum statement is closed under matrix limits.

### Selection of a single pair

There is an admissible $h_0$ such that $-C^{-1}H(h_0)$ has a simple nonzero eigenvalue. To see this, let bumps tend to point masses in a chosen patch. The limiting matrices have the form
$$
                           D(u)=a(u)b(u)^\top ,
$$
where nonzero scalar factors have been absorbed into $a(u)$. Here $a$ consists of the transformed transpose traces and $b$ of the primal traces. Both families span on every open subpatch by (P5). In a parity sector use disjoint reflected patches, giving the same conclusion since both factors have the same parity. If some $D(u)$ has nonzero trace this is already a simple eigenvalue, which persists for sufficiently close bumps. If all traces are zero, choose $u$ with both factors nonzero. There exists $v$ with $(b(u)^\top a(v))(b(v)^\top a(u))\ne0$, since both nonvanishing requirements define open dense sets. For every real $s$ the matrix $D(u)+sD(v)$ has real spectrum by the bump limit. But its trace of the square is $2s(b(u)^\top a(v))(b(v)^\top a(u))$, which cannot be nonnegative real for both signs of $s$. This proves the selection.

Choose right and left eigenvectors $r,l^\top$ for the simple eigenvalue with $l^\top r=1$. They specify the paired primal $V$ with coefficients $r$ and transpose $\psi$ with row of coefficients $l^\top C^{-1}$. These vectors have frequency pairing one. Differentiating the simple eigenvalue of $-C^{-1}H(h_0+s h)$ at $s=0$ for every real $h$ gives
$$
                     -l^\top C^{-1}H(h)r\in\mathbb R .
$$
Thus the product $\zeta q$ for this **fixed pair** is real everywhere on the perturbation collar.

### Testing a second derivative with zero first matrix

For real $h$ with $H(h)=0$ exactly, put $K(h)=\tfrac12 M_{ff}[h,h]$ at fixed frequency. For any fixed real $s$ use the path $f+t h+t^2 s h_0$ and frequency $k+t^2 z$. The matrix divided by $t^2$ tends uniformly on compact $z$ sets to
$$
                          z C+K(h)+s H(h_0).
$$
As before root counting implies that $-C^{-1}(K(h)+s H(h_0))$ has no eigenvalue of positive imaginary part. Take $s\to+\infty$. Following the selected simple eigenvalue after division by $s$, its unscaled expansion is $s$ times the real selected eigenvalue plus the correction $-l^\top C^{-1}K(h)r+O(1/s)$. In particular
$$
                        -\Im\,l^\top C^{-1}M_{ff}[h,h]r\le0 .       \tag{C8}
$$
This step uses no assumption on a choice of eigenvectors for the other, possibly multiple eigenvalues.

For each local high-frequency velocity $h_\lambda$ in (L5), $H(h_\lambda)$ is rapidly small by integration by parts. Choose a fixed real linear right inverse on the finite-dimensional real image of $H$, using finitely many admissible velocities. Subtract the resulting rapidly small correction from $h_\lambda$ to obtain $\widehat h_\lambda$ with $H(\widehat h_\lambda)=0$. The correction is rapidly small in every fixed derivative norm. The second derivative in (C8) is continuous in a fixed finite differentiability norm by the analytic reduced form, so this change has rapidly small effect. The same construction applies with paired tests in the parity case.

### Local formula for the second derivative

For completeness choose the complementary spaces in the matrix reduction by finitely many smooth volume functionals supported in a fixed interior region away from the varying graph. They separate the respective finite-dimensional kernels by interior continuation. On the kernels choose dual coordinates, so the complementary spaces are their common null spaces on the respective primal and test sides. The complementary block is invertible at the base since it represents the induced operator on the quotient by the kernel and on the range annihilating the transpose kernel. This also follows by adding kernel vectors to the solutions and tests to meet the complementary conditions.

For each fixed velocity with $H(h)=0$, lift the basis vectors by adding analytic complementary corrections eliminating both off-diagonal blocks. In these coordinates the reduced entries are the full bilinear form on the lifted pairs. The primal and transpose residuals are combinations of the fixed interior functionals with coefficients $O(t^2)$, since $M=O(t^2)$. Hence on a neighborhood of the perturbation patch the lifted functions satisfy the **exact** homogeneous local equations on their current domain. The lift derivatives in the fixed coordinates also lie in the complementary spaces. Differentiating the reduced entries, the terms involving lift derivatives against the residuals therefore vanish. In computing the partial shape derivative of the form, the transport replacement by fixed physical fields costs only derivatives supported away from the interior functionals, hence also zero. Equivalently one can integrate by parts just on the collar where the exact local equations hold. The calculation in (P4) consequently yields for the second derivative paired with $l^\top C^{-1},r$ exactly the derivative of
$$
                    \int h A\,\zeta q\,du
$$
with these lifted functions following the fixed-frequency deformation. Their local Eulerian derivatives obey (P9) with zero frequency variation. Bounds polynomial in $\lambda$ for the corrected velocities follow from the fixed complementary inverse and smooth local estimates. Therefore the proof of (L2) applies to the left side of (C8), with $C$ there replaced by the scalar one. Replacing the corrected velocity by the original oscillation in the Dirichlet test and final pairing costs a rapidly small error by trace continuity and the fixed-order bounds. This gives precisely (L5) with a nonpositive sign for the selected pair.

It follows that (C2) holds for that pair. Its primitive has a planar continuation by the hypothesis on all primal vectors. The contradiction of §§3–5 now applies without any multiplicity restriction. The proof has used a shape path to displace an auxiliary pole and does not postulate a path of matched physical fields.

## 9. Arbitrary changes away from an angularly analytic collar

A local version of (C1) suffices. Suppose $f$ has analytic rotation orbit in $C^2$ only on some fixed annulus $R-\delta\le r\le R$, with arbitrary smooth graph inside. This permits arbitrary smooth changes of a positive hidden closing wall supported away from that annulus. The conclusion of §1 still holds at **any** real pole of this changed graph. No continuation of the field across the changed hidden wall is imposed.

To verify the local version, take a smooth radial cutoff $\chi$ supported away from $r\le R-\delta$, equal to one in a smaller annulus at $R$ and zero outside a slightly larger bounded radius. On the mirror coordinates put
$$
            T_\tau(r,\vartheta)=(r,\vartheta+\tau\chi(r)).
$$
The family $f(T_\tau u)$ is analytic in $C^2(\bar D)$. For example, the convergent rotation Taylor series on the prescribed annulus has its coefficient of order $n$ multiplied by $\chi^n$ in the new family. The $C^2$ norms of those multipliers cost at most a constant times $(n+1)^2$ for $0\le\chi\le1$. No rotation acts on the remaining unknown smooth graph.

Realize this horizontal change in a pullback of the **same physical domain**, adding a vertical correction near the compact graph so that its boundary is carried to itself. Explicitly, write $h$ for the zero-continued height as in oblique.md. In a large fixed box use
$$
 (x,u)\longmapsto
      \left(x+\eta(x)[h(T_\tau u)-h(u)],\ T_\tau u\right),
$$
where $\eta=1$ on all the graph heights and vanishes well below and well above them. Outside this height range taper the horizontal angle change smoothly to zero in $x$, keeping it equal to the stated formula wherever $\eta$ is nonzero. The resulting transformation is the identity near a sufficiently large artificial hemisphere and near some free open ball. It is bi-Lipschitz for small $\tau$ by closeness to the identity, preserves the graph and the exterior plane and thus takes the same lower domain onto itself. The height difference is analytic in $W^{1,\infty}$ by zero extension from the disk. The graph term pulls back with smooth angular coordinates, analytically varying drift multipliers in $C^1(\bar D)$ and analytic Jacobians, using the same zero-trace extension as in (O3). Hence the pulled-back forms are analytic in operator norm.

Use the kernel argument of §6 with these pullbacks. In the fixed free ball the actual pullbacks of any fixed kernel vector are constant there, so their basis coordinates are again analytic. Choose the starting plane $x=-H$ below the entire graph, where $\eta=0$ but the angular taper is still one. On the smaller ring with $\chi=1$, the whole fiber integral from that plane to the graph gives the **ordinary rotation** of $\mathcal B V$ there, since the horizontal change is the same rotation all along each such fiber. The primitive term on the starting plane depends analytically by interior regularity as before. This gives an analytic angular orbit in $L^2$ of the smaller annulus. Its angular coefficients on the complete disk are still regular Bessel modes. Their norms on the smaller annulus control their norms on the full disk with a uniform factor by the same large-order series, since a fixed outer annulus contains a fixed fraction of the radial $r^{2n+1}$ mass. Section 6 now proves the required continuation.

When the outer graph has the explicit angular factors of (G) on a collar, this argument does not require the distant interior positive wall to retain those factors. This applies to the oblique spectrum even in situations where the original back face is replaced and a separate analytic-arc obstruction is unavailable.

## 10. Extension to every real analytic rim

The preceding proof also yields the following version in which $D$ need not be a round disk. Suppose the rim of the smooth disk is a closed real analytic embedded curve, the graph meets it with $\partial_{n_D} f=1$, and **every** primal vector at the positive real pole has primitive trace continuing through the rim as a planar Helmholtz function. Then the upward perturbation conclusion of §1 holds, at arbitrary finite multiplicity. It includes the parity version for a symmetric graph and the continuation hypothesis in that sector. A sufficient condition for the continuation is analytic dependence on translations of arclength in a fixed collar in the $C^2$ norm, with the signed normal coordinate held fixed. The graph may still be merely smooth in the normal variable, and its interior beyond the collar can be arbitrary smooth.

### Variable curvature in the coefficient equation

Let $\ell$ be arclength on the rim with period $P_0$, $\gamma(\ell)$ its position, $n_D$ its outward planar normal and $\kappa(\ell)$ defined by $n_D'=\kappa\gamma'$. Write
$$
            u=\gamma(\ell)+v n_D(\ell),\qquad
            J(v,\ell)=1+v\kappa(\ell)
$$
in a fixed tubular neighborhood. The metric is $dx^2+dv^2+J^2d\ell^2$. Replace the multiplier $\sqrt r$ of §3 by $\sqrt J$. The Laplacian on the multiplied function is
$$
 \partial_x^2+\partial_v^2+
 J^{-2}\left(\partial_\ell^2+\frac{\kappa^2}4\right)
 -2J_\ell J^{-3}\partial_\ell
 +\frac54 J_\ell^2 J^{-4}-\frac12 J_{\ell\ell}J^{-3}.
$$
Indeed the normal first derivative cancels against the multiplier, and the tangential term is $J^{-1/2}\partial_\ell(J^{-1}\partial_\ell(J^{-1/2}y))$ on a multiplied function $y$. Thus the new operators in the expansion before the transverse coordinate change are
$$
  \mathcal D=\partial_\ell^2+\kappa^2/4,\qquad
  \mathcal L=\mathcal D+k^2,\qquad
  \mathcal D_1=-2\kappa\mathcal D-2\kappa'\partial_\ell-\kappa''/2,
$$
where the transverse equation has terms $\mathcal L+v\mathcal D_1$ through degree one. In the conformal polynomial use $v-i x$ instead of $(r-R)-i x$. Thus in (C4)–(C5) replace $-2\kappa\mathcal D$ by $\mathcal D_1$ and retain the same term with derivatives of $\gamma_2$. No other term of these degrees changes. The weighted-strip proof and the sector frequency calculation of §4 both apply in these arclength coordinates, since their metric is orthonormal at $v=0$ and the same regularity and endpoint properties hold.

The reduction of §8, (C3), (C6) and the coefficient comparison (C7) therefore give, for each $\mathcal P=\mathcal L,\mathcal D_1$ on the small arc in §5,
$$
         G_p+G_1=G_{p+1}+G_0,\qquad
         G_j=\frac{\mathcal P a_j}{(\mu_j+1)a_j},\qquad
         a_j=B d_0^j .
$$
In these quotients one may use $|d_0|$ for $d_0$ since the sign is constant. At each $\ell$ the numerator $\mathcal P a_j/a_j$ is a polynomial in $j$ of degree at most two, by the logarithmic derivatives of $B |d_0|^j$. Division by $\mu_j+1=(1+4j)/3$ gives an affine polynomial plus a constant times $(1+4j)^{-1}$. The affine part cancels in the four-term difference, whereas the reciprocal has nonzero difference since $p\ge2$. Hence the numerator must vanish at $j=-1/4$. With $F=B |d_0|^{-1/4}$ this proves on a nonempty open arc
$$
              F''+(\kappa^2/4+k^2)F=0,\qquad
               (4k^2\kappa-\kappa'')F-4\kappa' F'=0.               \tag{C9}
$$

The first equation extends $F$ uniquely to a nontrivial real analytic solution on the whole arclength line by the real analytic curvature. The second equation then holds everywhere by the identity theorem, without requiring continuation of $B$ or $d_0$. It gives
$$
                  (\kappa' F^4)'=4k^2\kappa F^4.
$$
Multiply by $\kappa$ and integrate over one full period beginning at a point with $\kappa'=0$. Both endpoint terms vanish even though $F$ need not be periodic. We obtain
$$
               -\int (\kappa')^2 F^4\,d\ell
                        =4k^2 \int \kappa^2 F^4\,d\ell .
$$
This is impossible since the curvature of a closed regular planar curve is not identically zero and the zeros of $F$ are isolated. This proves the claimed extension.

For a merely smooth rim the same local derivation gives (C9) on the flux arc when a mixed primitive is available. The analytic propagation of its second equation is a separate step and has not been assumed for such a rim.

### A sufficient continuation hypothesis confined to a collar

Suppose $f(v,\ell+\tau)$ depends analytically on $\tau$ as a $C^2$ function on the closed inner collar. Adapt §9 by replacing the radial rotation with
$$
                 (v,\ell)\longmapsto(v,\ell+\tau\chi(v))
$$
in the collar and taking the identity elsewhere, with $\chi=1$ near zero. The arclength parametrization and normal are real analytic there, so the physical horizontal transformation and its derivatives are analytic in the parameter in the fixed norms. The cutoff power estimate and vertical correction of §9 work without change. They give an analytic translation orbit in $L^2$ of the annulus for $G=\mathcal B V$, hence
$$
             \|\partial_\ell^n G\|_2\le C N^n n!
$$
with fixed $C,N$. The collar norm can use $dv\,d\ell$ since $J$ is uniformly positive and bounded.

We give the short regularity argument that replaces the Bessel step. In the open inner collar
$$
      \partial_v(J\partial_v G)
         =-\partial_\ell(J^{-1}\partial_\ell G)-k^2 J G .
$$
The right side has an analytic translation orbit in $L^2$ by the tangential bounds. This assertion follows by the ordinary product rule and the estimates of derivatives of analytic coefficients on the compact collar. Integration from one fixed interior $v=v_0$ gives the same property for $\partial_v G$ on $v_0<v<0$, since $G$ is interior analytic at that compact inner curve. Normal integration is a bounded operator in $L^2$ on this strip. Thus the desired factorial bounds hold for zero and one normal derivative.

To see them for all derivatives, write the equation as
$$
     \partial_v^2 G=\sum_{(i,j)} c_{ij}(v,\ell)\,
                          \partial_v^i\partial_\ell^j G ,
      \qquad (i,j)\in\{(0,2),(0,1),(1,0),(0,0)\},
$$
with coefficients whose derivatives of total order $b$ are bounded by $C_0 C_1^b b!$. Choose $N>2C_1$ large enough for the initial bounds and then $M\ge N$ sufficiently large. Induct on the number $p$ of normal derivatives to get
$$
           \|\partial_v^p\partial_\ell^n G\|_2
                              \le C M^p N^n (p+n)!
                     \qquad(p,n\ge0).
$$
For $p\ge2$ apply $p-2,n$ derivatives to the equation. In the term with $a$ normal and $b-a$ tangential derivatives on the coefficient, the bound relative to the desired right side is at most
$$
 C_0 M^{i-2}N^j(C_1/N)^b
   \binom{p-2}a\binom n{b-a}
       \frac{b!\,(p+n-b)!}{(p+n)!}.
$$
The sum of the last combinatorial factors over $a$ is at most one. Summing the geometric series in $b$ and then choosing $M$ large compared with $N$ closes the induction. All equations may first be read in distributions, the previous bounds giving the next derivatives in $L^2$ up to the rim. Sobolev embedding using two further derivatives, and enlargement of the exponential constants, gives uniform factorial bounds in supremum norm up to the closed rim. Taylor's formula extends $G$ analytically across the rim, and the continued equation holds by analyticity. This proves the sufficient condition without angular Fourier separation of the Helmholtz equation on the noncircular disk.

## 11. Short dependency for the covector sign

Only the rank-one Hessian symbol at order $-1$ is needed for (C2) and (C8). To avoid dependence on the finer level-curvature calculation of oblique-levels.md, here is a direct verification using (P9)–(P10).

Write $Q=q/C$ in the simple case, and $Q=q$ for the normalized selected pair in §8. Set $\zeta=R_0 e^{i\theta}$ and $Q=\rho R_0 e^{-i\theta}$ on a nonzero patch, using $\zeta Q$ real. In the simple case the imaginary second variation, and in the multiple case the left side of (C8), reduce up to rapidly small errors to the imaginary part of
$$
           -\int h_\lambda A (Q\dot\zeta+\zeta\dot Q)\,du ,
            \qquad h_\lambda=\chi\cos(\lambda\xi\cdot u).
$$
Here $\chi$ is real smooth with compact support in the patch, $\xi$ is a fixed nonzero vector and $Q$ is differentiated with scalar normalization frozen. The omitted scalar normalization derivative in the simple case multiplies a rapidly small integral. The $\dot A$ product is real. In the multiple case apply §8 first with $\widehat h_\lambda$ satisfying the exact matrix constraint. Its correction is rapidly small in every fixed derivative norm, so the local expansion is unchanged by (P3).

Compare the two trace contributions with their conjugates, complexifying the cosine and sine tests **after** conjugating real variations. At the real base frequency these four local equations all have the form (P9). All zeroth and first amplitude derivative terms of (P10), and the transport terms, cancel from the difference by $\zeta Q$ real and its first derivatives, as in the calculation before (P11). At order $-1$ the Hessian $\partial_\xi^2 l$ is real and unchanged under $\xi\to-\xi$. The imaginary part of
$$
                Q\nabla^2\zeta+\zeta\nabla^2 Q
$$
is $-2R_0^2$ times the symmetric product of $\nabla\theta$ and $\nabla\rho$. Contributions of derivatives on $\chi$ are real. Pairing each sign of the oscillation with the opposite sign gives the factor $1/2$ for the cosine. The doubled phases are rapidly small to any required order by the same local parametrix and integration by parts as in (P10). The resulting imaginary second variation is
$$
 -\frac1{2\lambda}\int A\chi^2 R_0^2
           \,\partial_\xi^2 l[\nabla\theta,\nabla\rho]\,du
                      +O(\lambda^{-2}).
$$
As verified after (P11), $-\partial_\xi^2 l$ is a positive rank-one matrix with null space spanned by $\xi$. Varying the direction and the real cutoff gives $e(\theta)e(\rho)\le0$ for every direction $e$ on the patch. This proves the parallelism used here, independently of (L3) and its lower-order coefficients.

## 12. Smooth rims and a local necessary equation

There is also a local consequence for a merely smooth rim, under the same planar continuation hypothesis. Define the following smooth functions of arclength
$$
  P=k^2+\kappa^2/4,\qquad A_0=4k^2\kappa-\kappa'',\qquad
  \mathscr E=4\kappa' A_0'+16(\kappa')^2 P+
                                   (A_0-4\kappa'')A_0 .
$$
If the rim contains no nonempty open arc on which $\mathscr E$ vanishes identically, then the upward perturbation conclusion of §1 holds.

Indeed under the assumption of no upward displacement, apply the selection and local argument leading to (C9), starting with any open subarc of $\Im(\bar b c_b)>0$. Differentiate $4\kappa' F'=A_0 F$ and use $F''=-P F$. Multiplying by $4\kappa'$ and substituting again gives $\mathscr E F=0$. Since $F$ is nonzero on a smaller arc, this contradicts the stated condition. By localizing before choosing the leading amplitude, the same proof shows that in the absence of upward motion $\mathscr E$ must vanish on the entire open set $\Im(\bar b c_b)>0$ for the selected pair. The conclusion holds on its closure as well. That closure therefore cannot contain a point with $\kappa'=0$, $\kappa\ne0$ and $\kappa\kappa''\le0$, because the two factors in the last term then have the same strict sign.

The condition includes, for example, every smooth rim with no nonempty real analytic arc. On an interval with $\kappa'\ne0$, the identity $\mathscr E=0$ solves for $\kappa'''$ as an analytic function of $\kappa,\kappa',\kappa''$. Hence the curvature and the unit-speed curve are real analytic on that interval. On an interval with $\kappa'\equiv0$ the identity forces $\kappa=0$, a straight arc. Neither alternative is possible for the indicated rims. The planar continuation hypothesis remains separate. In particular this local argument does not establish it for arbitrary auxiliary poles on such smooth curves.
