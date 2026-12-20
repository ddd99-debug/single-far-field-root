# Internal countertests of channel.md

Separate reader's checks on the physical, geometric and spectral steps. This is not an independent native verification receipt. I did not find a counterexample under the fixed-section, fixed-direction, access, decay and polynomial bounds in §2. The most important point to keep explicit is how the approximation in the pulled-back \(H^1\) norm becomes a bound for high derivatives in **physical** coordinates. There is also a minor choice to make explicit in the smoothing of the convex background.

## 1. Quantitative check of the nonproduct argument

Let \(P_L=D\times(-L,L)\). Write \(\kappa_L=C e^{-cL^\sigma}\), and allow \(L^M\) to absorb a fixed polynomial bound for the actual total. The unit-frequency equation and the zero traces give \(\|\nabla w\|_{L^2(\Omega)}=\|w\|_{L^2(\Omega)}\). Thus no uniform trace or Poincaré constant of the long room is needed. The trace assertion uses that every boundary point of \(\Omega\) in \(G_A\) belongs to \(\partial E\), hence to \(\partial B\). A point in the open common fluid would have a connected ball of common fluid around it and could not be a boundary point of \(E\). At an own wall point one has the true Dirichlet value. This does not identify the two solutions inside an enclosed common fluid.

For \(J=|\det D\Psi|\) and \(G=J(D\Psi)^{-1}(D\Psi)^{-T}\),
\[
 \|G-I\|_\infty+\|J-1\|_\infty\le C\kappa_L,\qquad
 \|v\|_{H^1(P_L)}\le C L^M.
\]
For \(\varphi\in H^1_0(P_L)\), extend \(\varphi\circ\Psi^{-1}\) by zero from the image into the room. Testing and subtracting gives the unweighted product residual bounded by \(\epsilon_L\|\varphi\|_{H^1}\), where \(\epsilon_L=C L^M\kappa_L\). No derivative of \(G\) occurs. The lateral zero trace follows by approximating \(w\) by compactly supported tests in \(\Omega\), restricting and pulling back, since the lateral boundary maps into \(\partial\Omega\).

For an open mode, testing with \(u_j\varphi(y)\) costs a factor at most \((1+\lambda_j)^{1/2}\) times the scalar \(H^1\) norm. Riesz representation using the full \(H^1_0(-L,L)\) norm gives \(a_j''+\beta_j^2 a_j=f_0+f_1'\), up to harmless signs, with \(\|f_0\|_2+\|f_1\|_2\le C_D\epsilon_L\), independently of the length. With \(K=\mathbf 1_{y>0}\sin(\beta_j y)/\beta_j\) one has \(K'=\mathbf 1_{y>0}\cos(\beta_j y)\) and \(K''=\delta_0-\beta_j^2K\). On \((-L,L)\) the particular solution \(K*f_0+K'*f_1\) for the zero-extended loads therefore has \(H^1\) norm at most \(C_D(1+L)\epsilon_L\). Possible endpoint distributions from extending before differentiating do not affect the equation on the open interval. The homogeneous remainder is a combination of the two exponential waves. Their Gram matrix on any fixed nonempty interval is positive definite for fixed \(\beta_j>0\), giving the polynomial bound for both coefficients.

For the closed modes let \(\lambda_c>1\) be the first closed section eigenvalue and put \(a_c=(\lambda_c-1)/(\lambda_c+1)\). The longitudinal and transverse gradients are orthogonal between the open and closed projections since the basis diagonalizes the section form and the projections do not depend on \(y\). For a cutoff equal to one on \(|y|\le l\), zero past \(l+1\), \(0\le\zeta\le1\), \(|\zeta'|\le C_0\), testing against \(\zeta^2v_c\) gives
\[
 a_c E(l)\le a_c\|\zeta v_c\|_{H^1}^2
   \le C_0^2 [E(l+1)-E(l)] + C L^M\epsilon_L,
 \qquad E(l)=\|v_c\|_{H^1(D\times(-l,l))}^2.
\]
The coefficient \(a_c\) follows by \(\|\partial_{x,z}(\zeta v_c)\|^2\ge\lambda_c\|\zeta v_c\|^2\). Hence for \(\theta=C_0^2/(a_c+C_0^2)<1\),
\[
       E(L/2)\le C L^{2M}\theta^{\lfloor L/2\rfloor-1}
                        + C_D L^M\epsilon_L .
\]
This proves the asserted exponential with a reduced constant in the exponent after the square root. With all open terms assembled, say \(W_L=\sum u_j(c_j^+e^{i\beta_j y}+c_j^-e^{-i\beta_j y})\), the bound is at most
\[
 C_D\big((1+L)\epsilon_L + L^M e^{-c_D L}
                     +(L^M\epsilon_L)^{1/2}\big)
\]
in \(H^1\) on the middle product. It continues to hold if there are no open modes.

**Physical derivative check.** Fix two nested interior cylinders \(K_0\Subset K_1\) of the product near the tested point, with bounded \(y\) range, enlarged enough to include both reflected points when needed. On \(K_1\), the inverse image by \(\Psi\) lies inside a slightly enlarged interior cylinder for all large \(L\); the inverse exists there by the small-displacement contraction on interior balls. In these Euclidean coordinates
\[
 w-W_L=(v-W_L)\circ\Psi^{-1}
                 +(W_L\circ\Psi^{-1}-W_L).
\]
The first term costs a bounded factor in \(L^2\) by change of variables. The second has \(L^2\) norm \(O_D(L^M\kappa_L)\) by the smooth modal bounds on the larger cylinder. The difference on the **left** solves the constant-coefficient Helmholtz equation at unit frequency on \(K_1\). Interior estimates there yield bounds for every fixed derivative on \(K_0\), still \(O(e^{-c' L^{\min(1,\sigma)}})\). Differentiating the right side repeatedly would be invalid for a merely bi-Lipschitz \(\Psi\). This argument uses only its first-order bounds and interior smoothness of the true and modal solutions. Uniform constants hold for the possible \(y_*\) in the fixed compact interval in §2. An explicit version of this two-term identity would remove the main ambiguity about (38).

## 2. Checks on the physical contradiction

* For the star-shaped sufficiency the multiplier's inner flux uses the normal into the fluid, with a minus sign after applying the divergence theorem to that fluid. The cutoff can be centered about the star center, in a polynomially enlarged ball. On the exterior part past \(T\) the gradient square with \(i\hat X\) has the required sign for \(e^{ir}\). The fixed-unit-frequency estimate needs no uniform boundary chart constants. The positive-part argument with a cutoff of thickness one controls the wall source by the local \(L^1\) norm, which is polynomial since both the \(L^2\) bound and volume are polynomial. Formula (36) follows by zero extension and the entire outgoing uniqueness identity. These steps would fail if one only assumed an arbitrary interior guide eigenfunction and had no actual exterior bound or incoming field.
* In the separating case the pullback current uses \(G\), not a bare longitudinal derivative. Its correction is bounded by \(C\kappa_L\|v\|_2\|\nabla v\|_2\). Taking imaginary parts kills the mixed wave terms in the one-mode current. For \(r_\pm=|c^\pm|\), \(|r_+-r_-|^2\le|r_+^2-r_-^2|\), so no coefficient lower bound is required. Once their phases are aligned at \(y_*\), the reflected difference is a multiple of \(2i\sin(\beta_1(y-y_*))\) with coefficient of size \(|r_+-r_-|\). If one coefficient vanishes, both are exponentially small. The reflected point stays in the same clear vertical passage by the bounded \(y_*\) and the \(\sqrt L\) width. If a fixed interval is substituted, it must accommodate the reflection center and its small two-sided neighborhood; the phase-alignment positions are spaced by \(\pi/\beta_1\).
* The four-dimensional harmonic lift is essential for the stated elementary three-ball inequality. The change of center is \(6r/8\) and the next radius \(9r/8\), so the next ball fits since their sum is \(15r/8\). The lifted norm cost on the largest quadrupled ball has logarithm \(O(\log L + L^\gamma)\). Iterating the logarithmic inequalities with factor \(1/2\) incurs a geometric sum, giving the claimed exponent \(s_0-\gamma\log 2/\log(9/8)>\gamma\), with \(s_0=\min(\sigma,1)\). An ordinary inverse-power error on the middle cylinder would not support this step. The result does not follow from smallness in a fixed ball alone if the connecting passage is obstructed.
* For the horizontal frequency test let the source variation bound be \(O(L^{M_1})\). On a small fixed frequency disk about \(u\), where \(-d_z>0\) separates it from the unit circle, the outgoing contribution is bounded by \(C_N L^{M_1}D^{-N-3}\): integrate \(|\xi-u|^{N+1}(1+D|\xi-u|)^{-s}\) in dimension two with \(s>N+3\). Away from that disk the inverse square root at grazing is locally integrable; choose \(s\) still larger than the polynomial order of \(P_N\) and the fixed differential multiplier, with \(\gamma s>M_1\). Taking \(N\) first with \(\gamma(N+3)>M_1\) suffices. Reflection only changes the source locations horizontally, not the vertical height gap or the TV bound. The incoming multiplier is \(-2i(-d_z)\) times a phase of modulus one and the fixed nonzero differential factor when applicable. In the reflection case the second incident phase is separated horizontally by \(2|d_y|>0\). There is no valid cancellation with the outgoing contribution at that order.

## 3. Geometry and small choices worth making explicit

The roots in (33) pass the sign checks. At \(\cos(qX)=-1\) the first-order coefficient on the lower end is \(\pi-e^{-\sqrt3\pi/2}-e^{\sqrt3\pi/2}<0\), which would have the opposite sign without the second harmonic. At either seam the mixed Hessian entry is zero, the trace is zero by the equation, and the \(Z\) entry is negative. The analytic labels are exchanged at each crossing and the ordered cell is positive inside. The frequency of the first section state after dilation is \(\lambda_1(D)=\alpha^2\), and the proposed \(\beta^2\) gives \(\alpha^2\lambda_2(D_0)=(\lambda_2(D_0)+1)/2>1\). The incident coefficient of \(-2i\sin(\alpha z)e^{i\beta y}\) is exactly one in the downward direction. This infinite periodic field is not a bounded-body Sommerfeld example.

For the convex background use a **radial mollifier in the space of the three constraint values**, or at least one invariant under interchange of the last two entries. If “symmetric” meant only central evenness, the smoothed maximum need not be invariant under this interchange. It is harmless to choose the radial kernel. A positive disk about \(cn\) survives because the two other constraints there are strictly negative, with margins \(1-c^2\) and \(2c\beta^2\). For sufficiently large fixed \(C_*\) the entire elongated support stays in that flat disk and on the positive-\(Y\) plateau, and the corresponding image stays on the negative plateau. Near \(Y=0\) the background is exactly spherical. The gradient of the height correction is tangential to that sphere, so even a nonzero derivative of \(\vartheta\) does not spoil the positive radial normal there.

On the disk rim \(H_0'(\ell^2)=-1/(2\ell)\) and \(M'(\ell^2)=0\). The proposed positive factor gives \(|\nabla h|=1\) there. The gradient of \(v=x^2+\psi(|y|-2L)\) is nonzero on the entire rim, with a uniform lower bound in a neighborhood of the level by the fixed end profile and the straight middle. On the central strip the factor is one as claimed. The normal offsets are bounded with first derivatives bounded independently of \(L\); in the flat region the large positive term \(Sc\) dominates the tangent term of size at most \(C(2L+O(1))\) by the choice of \(C_*\). This ensures the stated star-shaped property. The components of the difference in the tube use separate components of the positive height-difference set. The cap disk cannot join the other positive region through its rim. A separator on that component can be taken to be \(\chi(y)\) itself. A fixed interior interval of heights at the strip center remains in \(G_A\) with clearance, and all larger heights along that local vertical up to the top of the body are still in the flat patch chart. Above the global supporting height they are in free fluid. This argument uses the fixed scale factor \(C_*\) after the grating parameters have been fixed.

On the perturbed middle section write \(a_0(x)<b_0(x)\) for the original heights, \(a_1,b_1\) for their small changes and \(\lambda=(z-a_0)/(b_0-a_0)\). The map
\[
    (x,y,z)\mapsto (x,y,z+(1-\lambda)a_1(x,y)+\lambda b_1(x,y))
\]
has deviation in \(W^{1,\infty}\) bounded by \(C(\|a_1\|_{W^{1,\infty}}+\|b_1\|_{W^{1,\infty}})\) because \(b_0-a_0\) has a fixed positive lower bound on the supports away from the folds. It is strictly monotone on each vertical interval, leaves \(x,y\) unchanged, and the inverse satisfies the same type of estimate. A global Lipschitz bound also follows by extending the change to the whole box, cutting off in \(z\) outside the fixed height range and in \(x\) before reaching a fold. No such bound would follow directly from small heights alone if the support approached a fold. With the fixed margins the star sign and the passage persist and the separator is unchanged.

## 4. Quantifier countertests

1. If one omits the separator, the longitudinal flux need not vanish. On the auxiliary periodic product \(D\times(\mathbb R/(2L\mathbb Z))\) with \(2L\beta_1=2\pi n\), \(u_1e^{i\beta_1 y}\) carries strictly positive current. This is a test of the topology step, not a legal bounded scatterer.
2. With two open modes even zero integrated current need not give any reflection center. On the straight strip
\[
      u_1 e^{i\beta_1 y}
       +\sqrt{\beta_1/\beta_2}\,u_2 e^{-i\beta_2 y}
\]
has zero total longitudinal current for orthonormal \(u_1,u_2\) and is not even about any \(y_*\), by projection onto \(u_1\). It does not supply an outgoing solution of the original experiment.
3. At threshold a coefficient \(a+by\) replaces the pair of waves, and a real nonconstant linear coefficient has zero current but no even reflection center. If \(d_y=0\) the reflected incident terms cancel. Uniformity in \(D\), in the section gaps or in a varying incident direction is therefore not implicit in the derivation.
4. In the abstract nonresonance conclusion (35) the separator is not used, since the differential test kills every open mode. The stronger exclusion at resonance uses it. Neither argument makes the model plane and its nondecaying specular partner into a compact-body solution.

These countertests do not reject the stated fixed-parameter perturbative theorem. They describe why an extension to other types of closing or weaker approximation would require new input.
