## J1. The spectral chart

Work in finite collections of smooth normal speeds of compact support in the open buried face, with support allowed to vary between constructions. They are implemented by ambient diffeomorphisms supported at positive distance from the exposed face, with the reflected changes on the other body. In the symmetric case require invariant speeds and use equivariant extensions by averaging. All deformations used below are sufficiently small in such charts.

On a small circle in the complex spectral parameter isolating the eigenspace at one, the initial Dirichlet resolvent is bounded from the dual of $H^1_0$ to $H^1_0$ by the spectral theorem and the gap, since $|\lambda-z|/(1+\lambda)$ is bounded away from zero. On pullback to the initial room the mass and energy forms depend smoothly in operator norm on the parameters by change of variables. Thus the inverse remains bounded and smooth by Neumann series. Contour integration after composition with the mass form gives a smooth family of projections. Project the initial basis and mass-orthonormalize by inverse square root of its Gram matrix. In the parity case all these operations preserve the blocks. Subtract the identity from the restricted energy matrix. Its vanishing is the exact condition for preservation of the complete cluster at one in this chart.

At zero the frame derivatives in the energy-minus-mass matrix pair with a solution of the eigenvalue equation, so contribute zero. For a speed extended by $X$, and basis elements $u,v$, the differentiated integrand is the divergence of
$$
 X(\nabla u\cdot\nabla v-uv)-(X\cdot\nabla u)\nabla v-(X\cdot\nabla v)\nabla u
$$
by direct differentiation and $\Delta u=-u,\ \Delta v=-v$. Thus the differential is the negative of (J1). For $m=1,2$ without parity, no nontrivial quadratic form in the $p_i$ can vanish on an open subset of $I$. In the doublet case on a connected subpatch with $p_1\ne0$ a quadratic relation forces the ratio $p_2/p_1$ into a finite set, hence constant, contradicting boundary Cauchy uniqueness. The simple case follows directly from that uniqueness. This proves automatic surjectivity as stated.

Choose finitely many restoring speeds giving a basis for the range required in (J1). The implicit function theorem now realizes every finite family of speeds in its kernel as tangent coordinates, with exact nonlinear restoration by the fixed speeds, whose first-order coefficients vanish on these kernel directions. The gap and full rank persist by openness. The chamber modes in such a chart are smooth in energy and have normal traces smooth in parameters as $L^2(\Sigma)$ functions. Indeed near $\bar\Sigma$ the chart is fixed and the equation is homogeneous at the same frequency, so parameter differences and derivatives have the local $H^2$ estimate of G2. The ordinary smooth-patch estimates apply on each fixed compact subset of $I$ after pullback. The same norm-continuity arguments apply on approaching a base geometry in a compact smooth family in fixed common charts. In that case near the edge the equations on pullback can have varying coefficients. They converge smoothly and the zero boundary condition is fixed. The local $H^2$ estimates are uniform by G2 or by absorption of a small perturbation of the principal part on smaller boxes. More explicitly one may subtract the limiting solution in these estimates, placing coefficient differences times its derivatives through order two in the right side of the equation. This proves continuity in local $H^2$ including for derivatives in finitely many new compact speed parameters. Cutoffs require only the preceding $H^1$ convergence. The Robin solutions and shape derivatives are continuous by the pulled-back form argument in the first part.

The trace space $N$ has dimension $m$ by boundary Cauchy uniqueness. For any positive uniformly bounded and boundedly invertible $D$ as in the assertion, the minimizer in (J2) exists uniquely and varies smoothly in each spectral chart by the finite Gram equations. In the parity case we take $D$ commuting with $J$, so the minimizer is invariant by uniqueness, since $g$ is invariant by exterior uniqueness. Write $F_1,F_2$ for the real modes with normal traces $f_1,f_2$, and put
$$
                 r=g-f,\qquad b=D r.
$$
Each $b_j$ is orthogonal to all of $N$. By the physical gluing proof, $\Psi=0$ is equivalent to equality of the full complex far fields: restriction gives the modes, and conversely the two modes glue to the true exterior solution with the same value and normal derivative on $\Sigma$. This is the same equivalence as for $\Phi$.

## J2. Integer expansions and finite leading order in the chamber

Here and below $b$ is the prescribed pair of test traces in this part, unrelated to the Robin solution's buried conormal. Use the coordinates and $O_*$ convention of (R3), writing $\rho$ for transverse distance in those coordinates. Every Dirichlet mode $U$ in the cluster has a full expansion with smooth coefficients in $\theta,\varphi$, with terms of integer field degrees at least two times polynomials in $\log\rho$. Both face derivatives have the corresponding integer expansions starting at power one. The same holds for the actual exterior field $Z$ and its pressure since the calculation is local with homogeneous Dirichlet conditions on both faces.

By (R3)–(R4) applied on the room side the first term is $c(\theta)\rho^2\sin 2\varphi$. In the step with remainder $O_*(\rho^{j-\delta})$, $j\ge3$ and $\delta=1/16$, expand $\mathcal D$ acting on the known terms in transverse powers. The source of transverse Laplacian degree $j-2$ is polynomial in $\log\rho$, with error $O_*(\rho^{j-1-\delta})$. The lower terms have already been matched. To subtract a particular field term of degree $j$ solve
$$
 [\partial_\varphi^2+(j+\partial_\ell)^2]P(\ell,\varphi,\theta)
          =S(\ell,\varphi,\theta),\quad
          \ell=\log\rho,\quad P|_{\varphi=0,\pi/2}=0 .
$$
On the complement of the angular kernel solve downward in polynomial degree by the Dirichlet inverse of $\partial_\varphi^2+j^2$. In the kernel solve $2jP'+P''=S$ as polynomials. Now (R3) with exponent $j+1-\delta$ leaves only a possible homogeneous term of degree $j$ and the improved remainder, since lower degrees are excluded by the starting bound. This yields all finite expansions. Before the first nonzero degree there is no source, so such a degree is even and its term is precisely $c(\theta)\rho^j\sin(j\varphi)$.

A nonzero mode must have a first such degree somewhere on the seam. We spell out the boundary order argument, adapting the weighted frequency calculation of R1743 to **two** faces. If every coefficient vanishes identically, all ordinary derivatives decay to every order toward the edge by the above conormal bounds. Lift a real mode to a harmonic function $v(X,t)=e^t U(X)$ in the four-dimensional product with an interval. Center coordinates at a point of the lifted edge. For every small $r$ take an interior center $z$ displaced by $a_0=A r^2$ along the internal angle bisector. On **both** faces within distance $r$ of zero one has $(x-z)\cdot\nu\ge0$ if $A$ is fixed sufficiently large. Indeed $x\cdot\nu=O(r^2)$ by smoothness and the displacement has strictly negative dot product, bounded above by a negative constant times its length, with both outward normals.

Put $X=x-z$, $w=(s^2-|X|^2)_+$,
$$
 H_z=\int v^2w,\quad I_z=\int|\nabla v|^2 w^2,\quad
 K_z=\int (X\cdot\nabla v)^2w
$$
over the local domain for $0<s\le r-a_0$. Integration of the divergences of $v\nabla v\, w^2$, $Xv^2 w$ and $(|\nabla v|^2 X-2(X\cdot\nabla v)\nabla v)w^2$ gives in dimension $d_*=4$
$$
 I_z=4\int v(X\cdot\nabla v)w,\quad
 sH_z'=(d_*+2)H_z+I_z/2,\quad
 sI_z'=(d_*+2)I_z+8K_z+
                 \int_{\partial}(X\cdot\nu)|\nabla v|^2 w^2 .
$$
The sphere weights vanish and both faces contribute with the indicated sign by the Dirichlet condition. One can cut out the edge and pass to the limit using the assumed flatness. Thus $I_z/H_z$ is nondecreasing by Cauchy–Schwarz, and $\log H_z$ is convex in $\log s$. Positivity follows by interior continuation.

Use $s_1=r/4-a_0$, $s_2=r/2+a_0$, $s_3=r-a_0$. For $H_0$ centered at zero the triangle inequality compares these three weighted integrals from above, below, above by $H_0(r/4),H_0(r/2),H_0(r)$ respectively. For example $(s^2-|x-z|^2)_+\le ((s+a_0)^2-|x|^2)_+$ by expansion on the support, and conversely upon exchanging centers. Hence
$$
 \log\frac{H_0(r/2)}{H_0(r/4)}
 \le (1+C r)\log\frac{H_0(r)}{H_0(r/2)}
$$
since $\log(s_2/s_1)/\log(s_3/s_2)=1+O(r)$. Iteration on dyadic radii bounds the logarithmic decrements by a finite constant, contrary to infinite-order decay. This proves the assertion. In particular the first normal trace on the buried face is nonzero as a function of angle at the corresponding degree minus one, since the angular sine has a simple zero at $\pi/2$.

## J3. A fixed norm on the pressure residual

Work first in the real pair space on $\Sigma$, restricting to invariant functions in the parity case. Let $(\phi_l)$ be smooth real pair tests compactly supported inside the open face, chosen from a countable dense set with each test used twice, once with output coordinate $i(l)=1$ and once with output coordinate $i(l)=2$. Use consecutive positive integers $l$ to number the list. In the parity case take invariant tests by symmetrization, dense in the invariant space. With $\xi_i$ the two coordinate vectors put
$$
 \begin{split}
 \alpha&=3/4,\qquad z_l=\alpha+i l,\\
 A_l&=\xi_{i(l)}\,\chi(s)\Re(s^{z_l}),\\
 D&=\mathrm{Id}+\sum_{l\ge1}\delta_l
              (A_l\otimes\phi_l+\phi_l\otimes A_l).
 \end{split}                                                       \tag{J3}
$$
The cutoff is real and radial as before. Here tensor products use the real $L^2$ pairing. In the parity case the formula on the full space is identity on the anti-invariant subspace.

Take $0<\delta_l\le e^{-l^2}/(1+\|\phi_l\|_{C^l})$ with a common reduction so that $2\sum_l\delta_l\|\phi_l\|_2\|A_l\|_2\le\varepsilon$. The series converges in operator norm and is self-adjoint. Terms with $\phi_l$ as output sum in every smooth norm with all jets zero on the edge. Terms with $A_l$ as output converge in $H^1$ and satisfy bounds after any finite number of $s\partial_s,\partial_\theta$ derivatives by a constant times $s^\alpha$. This uses $\alpha>1/2$ and only polynomial losses in $l$ in differentiated powers. All these conclusions hold for an arbitrary fixed $L^2$ input.

For the actual residual the zeroth term $r$ is smooth on the open face and $O_*(s)$ at the edge by J2. Thus $b=D r$ has an $H^1$ trace lift into the room with zero data on $I$. In the edge collar one may multiply the boundary function of $(\rho,\theta)$ by a smooth angular cutoff equal to one at $\varphi=0$ and zero near $\pi/2$, and piece together with ordinary lifts elsewhere. Solve for a pair of real interior Helmholtz fields $Y$ with these traces. Subtracting a lift leaves the Dirichlet problem at one, with Fredholm solvability exactly by $b_j\perp N$ by Green's formula with all the modes. Fix the ambiguity by mass orthogonality to the full eigenspace. These solutions are invariant when that is required.

Their outward normal derivatives on $I$ satisfy
$$
 \partial_{\nu_Q}Y
   =\sum_l \delta_l\langle\phi_l,r\rangle\,\xi_{i(l)}
          \Re\!\left(-\frac{z_l}{\sin(z_l\pi/2)}y^{z_l-1}\right)
                            +O_*(y^{-\delta}),\qquad\delta=1/16 .
                                                                    \tag{J4}
$$
Indeed the transverse harmonic lifts of the nonintegral terms are the corresponding real parts of
$$
    \rho^{z_l}\sin(z_l(\pi/2-\varphi))/\sin(z_l\pi/2).
$$

All their conormal derivatives cost at most polynomial factors in $l$ after extracting $\rho^\alpha$, and they converge with the indicated weights. To see the error, first obtain $Y=O_*(1)$ by the difference and scaled estimates preceding (R3). For nonzero Dirichlet data subtract the above angular-cutoff lift in the weak tangential estimates. Its angular derivatives in $\theta$ are in $H^1$, and scaled open-face Dirichlet data and all scaled derivatives are bounded on the annuli. Now subtract the harmonic powers and a lift of the remaining $O_*(s)$ trace by an angular cutoff. The result has homogeneous DD traces, is $O_*(1)$ and has transverse Laplacian $O_*(\rho^{-1})$ by the coefficient error estimate preceding (R3). Apply (R3) at $1-\delta$. No homogeneous term occurs. The upper derivative there is $\rho^{-1}\partial_\varphi$ up to first derivatives times $O(\rho)$, giving (J4) with its sign. For the ordinary norm $D=\mathrm{Id}$ this proof gives just the error bound. All these normal derivatives are in $L^2$ on the two faces and agree with the weak conormals, by cutting away the edge with a radial cutoff and using the positive degrees just proved.

## J4. Differentiation on the exact cluster

Differentiate along an exact spectral chart with tangent $h\in\ker(\mathrm{J1})$. Each Eulerian derivative $F_j'$ is Helmholtz, has value zero on $\Sigma$ and $-h\partial_{\nu_Q}F_j$ on the buried face. This follows by differentiating in the interior and differentiating the pulled-back zero values on the moving wall. Near $\Sigma$ the pullback is fixed, so differentiation commutes with the conormal there. Contributions from derivatives of the coefficients of the fitted modes are allowed in this calculation. Bilinear Green's identity for $F_j'$ and $Y_j$ gives
$$
    D_h\Psi=-2\sum_j\int_\Sigma b_j\partial_{\nu_Q} F_j'
      =2\int_I h\sum_j\partial_{\nu_Q}F_j\partial_{\nu_Q}Y_j .       \tag{J5}
$$

There is a related formula at $f=0$. Now $b=Dg$. Let $L=(L_1,L_2)$ be any fixed nonzero pair of modes in the permitted subspace, varied in a smooth frame, and write $P_L=\sum_j\int_\Sigma b_j\partial_\nu L_j$ with $b$ held fixed. Then $P_L(0)=0$ and
$$
     D_h P_L=-\int_I h\sum_j \partial_{\nu_Q}L_j\partial_{\nu_Q}Y_j .
                                                                    \tag{J6}
$$
All formulas hold with full control of the spectral corrections because the matrix differential vanishes on $h$ and the correcting coordinates have zero first derivative.

We claim that for $r\ne0$ and any nonzero permitted pair $L$ the functional with density
$$
                   K_L=\sum_j \partial_{\nu_Q}L_j\partial_{\nu_Q}Y_j
$$
cannot vanish on $\ker(\mathrm{J1})$. Otherwise by finite dimensional linear algebra $K_L$ would be a linear combination of the products $p_i p_l$ on $I$. This is a pointwise assertion by using all compactly supported tests and smoothness on the open face. In the parity case both sides are invariant so averaging each test proves the same assertion with only within-block products.

Let $m_0\ge2$ be the smallest nonzero field degree of the two components of $L$, as established in J2, taking the smallest over the entire seam. Write
$$
 \partial_{\nu_Q}L=y^{m_0-1}a(\theta)+O_*(y^{m_0-\delta})
$$
where $a$ is not identically zero. By (J4)
$$
 K_L=y^{m_0+\alpha-2}
       \left[\sum_{l\ge1}\delta_l\langle\phi_l,r\rangle\,a_{i(l)}(\theta)
             \Re\!\left(-\frac{z_l}{\sin(z_l\pi/2)}e^{i l\log y}\right)
           +o(1)\right].                                           \tag{J7}
$$
The bracket apart from $o(1)$ is a continuous periodic function of $\log y$.

All constraint products have expansions with only integer powers times log polynomials. Equality would require all their combined terms below $m_0+\alpha-2$ to vanish, since a first nonzero such polynomial could not give a bounded quotient by this power. No integer equals that exponent. Thus the periodic function in (J7) must vanish identically at every angle by taking sequences with fixed log phase. Each positive Fourier coefficient is a nonzero constant times $\langle\phi_l,r\rangle a_{i(l)}(\theta)$. Choose a coordinate nonzero at one angle. Since every test occurs in that coordinate, density would give $r=0$, a contradiction. This proves the claim for the fixed metric (J3).

Moreover this functional and the Robin differential are linearly independent on that kernel. Indeed $K_L=O(y^{3/4})$ and every constraint product is $O(y^2)$. A dependence with nonzero Robin coefficient would make its density $O(y^{3/4})$. But all ten pair powers of the four-power operator lie below $3/4$, with largest $88/128$. The expansion and coefficient separation of the first part then give $VV^t=0$ and hence $\Phi=0$, contrary to mismatch. This proves independence. For $D=\mathrm{Id}$ the same comparison applies whenever the corresponding differential is nonzero on the kernel, because its density is $O(y^{1-\delta})$.

## J5. True joint moves

At a positive mismatch $r\ne0$. If $f\ne0$ take $L=F$. Two compactly supported kernel directions give full rank onto the pair of differentials by J4. On their two-coordinate chart with exact matrix restoration, use the inverse function theorem to prescribe both stated linear functions of time on a small interval. Both losses stay positive there, and the construction at the updated point uses the same data and metric. The small interval can be made uniform on the specified compact families by a finite cover. Indeed the finite directions and restoring controls in any one chart transport continuously to all nearby geometries. The Jacobians of the joint finite maps (matrix and two scalar rows) are invertible at the chart center and continuous together with the first derivatives in the speed parameters by J1. The local inversion radii are bounded below on a smaller neighborhood by the contraction proof with the center inverse. Use finitely many such neighborhoods, and boundedness of both losses on the family.

If $f=0$ use any nonzero permitted pair $L$, available by hypothesis, in (J6). Prescribe a negative Robin derivative and a nonzero $P_L$ derivative on the kernel by independence. In the restored chart the true pressure improvement is the squared $D$-norm of the projection of $g$ onto the new trace space (at zero parameter this projection vanishes). This is bounded below by
$$
 \frac{|P_L(t)|^2}{\langle n_{L(t)},D n_{L(t)}\rangle}
$$
by Cauchy–Schwarz, writing $n_{L(t)}$ for the varying pair of normal traces. The denominator is positive and bounded. The projection varies smoothly from zero, so the improvement is of exact quadratic order, with positive leading coefficient. The Robin decrease is linear to leading order. Thus after one sufficiently small actual step the nonzero-fit case applies. All assertions follow. There is no quantitative persistence claim when the residual tends to zero, the matrix map loses rank or the geometry leaves a compact smooth set.
