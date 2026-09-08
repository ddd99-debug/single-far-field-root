# Exact analytic elimination of the real boundary equations

This author-derived local reduction integrates the scalar real-root step, without assuming that the coupled phase equation can be inverted. Its field norms use finite complex angular neighborhoods, so it does not impose the disproved entire-angular restriction on exact physical fields.

# lemma lem:uniform-holomorphic-radial-root-chart

## statement

Let A_0(r) be holomorphic near a real r_0>0, real on the real axis, with A_0(r_0)=0 and c=A_0'(r_0)!=0. Let Omega be a bounded conjugation-invariant complex neighborhood of[-1,1]. Choose delta>0 such that the disk |r-r_0|<=2delta lies in the holomorphy region and

\[
 |A_0'(r)-c|\leq |c|/4\quad (|r-r_0|\leq2\delta).
\]

If V(r,mu) is bounded and holomorphic on that radial disk times Omega, has real values for real r,mu, and $\|V\|_\infty<|c|\delta/4$, then A=A_0+V has a unique root r=R_A(mu) within |r-r_0|<=delta/2. The root is holomorphic on Omega, real on the real interval, and satisfies

\[
 \|R_A-r_0\|_\infty\leq2\|V\|_\infty/|c|.
\]

The map from V to R_A is real analytic on this open Banach ball (complex analytic before restriction to the real-conjugation subspace). There is no loss of angular domain in this root map.

## proof

For |r-r_0|<=delta, Cauchy's derivative estimate gives $|\partial_r V|\leq\|V\|_\infty/\delta$. Define

\[
 \Phi_A(r,\mu)=r-\frac{A_0(r)+V(r,\mu)}c.
\]

Its r derivative has magnitude at most1/2 on that disk, while its displacement at r_0 is at most delta/4. It maps the closed disk of radius delta/2 into itself and is a contraction there, uniformly in mu. Iteration beginning with r_0 gives its unique fixed point, which is exactly the required root. The estimate follows from the contraction inequality at r_0. Iterates are holomorphic in mu and converge uniformly, proving holomorphy; conjugation symmetry proves reality.

The same contraction acts on the Banach space of bounded holomorphic functions on Omega. The composition map (V,R) to V(R(mu),mu) is analytic on the stated smaller radial ball: its expansion in R-r_0 has coefficients bounded by Cauchy's estimates on the larger radial disk and converges geometrically in the sup norm. Thus the iterates are analytic in V, and their locally uniform convergence gives analytic dependence. Equivalently differentiate the fixed-point equation, whose R derivative has norm at most1/2, and use its convergent Neumann inverse; the same uniform holomorphic bounds give every higher analytic derivative. No angular derivative has been taken.

# definition def:two-real-root-phase-map

## statement

Work at k1. For the actual seed $U_0=\gamma_*[f_0(r)+ivf_3(r)P_3(\mu)]$, use the auxiliary coordinates $\widehat U=\overline{\gamma_*}U$, so that

\[
 \widehat U_0=A_0+iB_0=f_0(r)+i v f_3(r)P_3(\mu).
\]

The real part A_0=f_0 has simple zeros at a and b with derivatives c_a,c_b nonzero. For a nearby actual complex field U, write the real-conjugation components A and B of the auxiliary coordinate field $\widehat U$: on real r,mu they are its real and imaginary parts, and off the real set they are their holomorphic extensions. The actual field U and its incident coefficient are unchanged; multiplication by $\overline{\gamma_*}$ is used only to define these coordinates. Restrict fields to finite product neighborhoods in complex (r,mu) containing both radial disks in the preceding lemma. Define R_a(U),R_b(U) as the two roots of A, and define the real phase residual pair

\[
 F(U)=(B(R_a(U),\mu),\ B(R_b(U),\mu)).
\tag{55}
\]

For sufficiently small field perturbations, these maps are real analytic in the indicated field sup norms, their real graphs are positive and strictly nested, and those enclosed domains are admissible. The full two-sphere zero-boundary problem for that field is locally equivalent to F(U)=0. Any prescribed incident/outgoing decomposition of U is unchanged by this elimination.

## proof

Apply the preceding root chart on disjoint radial disks about a,b, reducing their sizes if necessary to preserve positivity and separation. The imaginary component B is holomorphic on the larger radial disks, so its composition with the root graphs is analytic by the same Cauchy estimate. On the real interval the functions are real; the roots yield real analytic radial graphs. Their enclosed domains are bounded, with smooth analytic boundary and connected exterior. A vanishes on both graphs by construction, so U vanishes there exactly when both entries of F vanish. The roots are unique among nearby real graphs. This changes neither the field nor its incoming or outgoing parts.

# lemma lem:actual-fixed-flux-projection-for-phase-residual

## statement

Restrict the previous field neighborhood to actual Helmholtz fields on a region containing the moving annulus. Put

\[
 \lambda_0(f_a,f_b)=b^2c_b\int_{S^2}f_b\,d\omega
                    -a^2c_a\int_{S^2}f_a\,d\omega,
 \qquad Y_0=(0,1),
\]
\[
 \Pi_0 F=F-Y_0\lambda_0(F)/\lambda_0(Y_0).
\]

Then, after shrinking the field neighborhood in a fixed C1 norm on the real annulus if necessary,

\[
 \Pi_0 F(U)=0\quad\Longleftrightarrow\quad F(U)=0.
\tag{56}
\]

This is an actual nonlinear equivalence on the stated field neighborhood, not just a coefficientwise identity.

## proof

Both A and B solve the real-wavenumber Helmholtz equation. Green's identity in the moving annulus gives $\int_{\partial\Omega}(A\partial_\nu B-B\partial_\nu A)=0$. Since A vanishes on both root graphs, it follows that the oriented integral of $B\partial_\nu A$ is zero. Pulling the two graphs back to S2 defines a real linear functional $\lambda_U$ on the phase residuals with $\lambda_U(F(U))=0$. Its value at the seed is lambda_0, up to an irrelevant common sign convention.

If the projected residual is zero then $F(U)=sY_0$ for a real scalar s. Hence $s\lambda_U(Y_0)=0$. The latter factor is the outer integral of its normal derivative of A. At the seed this is $4\pi b^2 c_b!=0$, and by C1 continuity it remains nonzero on a sufficiently small neighborhood. Thus s=0. The reverse implication is immediate. Angular C1 control on the real sphere follows from the holomorphic bounds on a fixed complex neighborhood, so the earlier chart and this neighborhood are compatible.

# lemma lem:derivative-of-the-real-root-phase-map

## statement

For a first field variation $\dot U=\dot A+i\dot B$ at the phase-rotated seed, the graph and phase derivatives are

\[
 \dot R_j=-\dot A_j/c_j,
 \qquad \dot F_j=\dot B_j-(d_j/c_j)Y\dot A_j,
\]

where $\partial_r B_0|_{r_j}=d_jY$. If dotF=0 and a second field variation is specified, the second phase variation has the exact form

\[
 \ddot F_j=\ddot B_j-(d_j/c_j)Y\ddot A_j
 +2\dot R_j\left(\partial_r\dot B_j-(d_j/c_j)Y\partial_r\dot A_j\right).
\tag{57}
\]

## proof

Differentiate A(R_j,mu)=0 and B(R_j,mu). The first formulas follow immediately. At second order eliminate ddotR using the twice-differentiated A equation. The remaining pure quadratic radial term is $\dot R_j^2(B_0''-(d_j/c_j)Y A_0'')$. At a zero sphere the radial Helmholtz equation gives $A_0''=-2c_j/r_j$ and $B_0''=-2d_jY/r_j$, so this term is exactly zero. This yields(57). The first-order zero condition identifies these graph derivatives with the original common-boundary first displacements.

# First unresolved implication after this reduction

The real boundary graphs and the omitted flux condition have now been eliminated by actual analytic maps on fixed finite complex field neighborhoods. This is a legitimate local field chart with radial room for composition. It is not an inverse for the physical outgoing-field parametrization. One must still solve the projected coupled phase equation while prescribing exactly the incoming homotopy and allowing the moving interior singularities exhibited by the translated-ball test. C8 proves formal linear invertibility in its weighted entire coefficient setting; it does not supply the needed uniform nearby-state inverse between these finite-neighborhood field spaces. Proving that inverse, or finding a physical obstruction to it, is the immediate task.
