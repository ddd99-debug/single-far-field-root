# Removing the possible finite deficiency on a real patch

Continue **sp14-upgrade**. This chapter proves that arbitrarily close to the starting regular physical solution there are order-\(N\) solutions with \(\mathscr R_L\) the whole normalized target. It is essential to retain the room terms even in local changes of just one face.

## 1. Tangent integration, minimum codimension and a second derivative

Use the order-\(N\) regular parametrization of the already solved (AR20), with the finite normalizations there. Allow an extra prescribed smooth vector displacement on the parameter sphere, flat at the equator, added to the output embedding after all smoothing operations. There is no analyticity requirement on this extra input for now. The estimates of (AR22)–(AR24) use just finitely many flat seminorms for each fixed Banach scale. Thus for small such inputs the original order-\(N\) solution persists, with the same two regular inverses. Along any smooth finite-parameter family of inputs the result is smooth in the parameters and the wall coordinates, by applying the conjugation argument in §3 of **airy-glue** with the parameters present. In particular the auxiliary input can make arbitrary small changes supported on the free patch. The term in the conjugated equation coming from this new prescribed displacement has smooth parameter and translation derivatives flat on the seam. The translation argument also gives continuity in all smooth orders for inputs converging smoothly with these flat seminorms, by applying it successively to the translated implicit equation.

At any such point a smooth seam-flat wall velocity \(W\) in the kernel of the old physical derivative is tangent to a smooth path of these exact order-\(N\) solutions. Indeed add the independent input \(tW\) in the current parameterization. With all profile coefficients and finite parameters held fixed, the derivative of the true pulled-back field has zero jets through \(N+1\) on the seam. To check this, the operator jets have zero variation and the bottom trace stays zero, so the zero rows through \(N\) give every required jet by (AR5). The derivative is smooth and belongs to the old field space. In the differentiated (AR20) take this derivative as the field variation and zero for the profile and finite variations. The true differentiated physical equation is precisely the fixed-point relation in (AR16) with this trial derivative. The finite physical derivatives and the artificial normalizations are all zero. Uniqueness under the old augmented inverse proves the tangent claim. This argument uses a true regular zero, including the old finite controls. One cannot infer it from a formal pressure calculation.

Take a small open set of these independent inputs where all margins and the finite jet determinant of (UP2) hold, inside any prescribed neighborhood of the starting material. Choose an input at which the nonnegative integer codimension of \(\mathscr R_L\) is minimal in this set. Work at its solution and take a finite augmentation realizing the range as in (UP3). Along every smooth path in this set the same finite augmentation, transporting the fixed smooth columns by the parameterization, has locally constant codimension at the chosen point. Indeed it cannot decrease by minimality for the full range, and cannot increase by the open invertibility of a Fredholm map with a fixed complementary target added and the kernel removed by finitely many normalizations. All the columns and the profile derivative are differentiable as established after (UP3).

Let \(\ell\) be a continuous real functional annihilating \(\mathscr R_L\). For two smooth seam-flat velocities \(W,Z\) in the kernel of the full \(\mathscr T_L\), one has
\[
                     \ell\, D^2\mathscr Q_L^{\rm norm}[W,Z]=0.    \tag{UP4}
\]
Here the superscript means applying \(\mathcal C_L\) on the rows and no change on the finite coordinates. The second derivative is on smooth inputs in the local chart of additive changes of the embedding, with fixed seam jets. To prove (UP4) integrate \(Z\) by the old equation as above. The normalized output of \(W\), transported along that path, belongs to the moving range of the finite augmentation. It vanishes at zero. The projections to the ranges are differentiable by the finite augmentation and the preceding inverse construction, so its derivative belongs to the range at zero. The velocity-transport correction is another smooth flat column and is killed by \(\ell\). This proves (UP4) without differentiating any choice of an adjoint distribution. In particular \(Z\) need only be tangent to the enlarged kernel, not integrable in that kernel.

Use a relatively compact smaller free patch \(P_-\) and take arbitrary \(H\in C^\infty_c(P_-;\mathbb R)\). The column for \(H\nu\) has a smooth kernel in its wall variable with values in smooth target functions. The pressure rows come from the separated Poisson kernel from the patch to the seam, the finite fluid rows are separated too, and the matrix entries use the smooth local pressures. The multiplier \(\mathcal C_L\) preserves smoothness with a fixed finite loss. Every column of this kernel belongs to the range \(\mathscr R_L\) by approximating point masses with smooth densities and using closure. Therefore the inverse on the range after (UP3) produces velocities \(R(H)\) with
\[
    H\nu+R(H)\in\ker\mathscr T_L,\qquad
    R(H)(X)=\int_{P_-}R(X,Y)H(Y)\,dS_Y,                           \tag{UP5}
\]
where the kernel is jointly smooth for \(X\) on the entire wall and \(Y\) in the patch, and flat in \(X\) at the seam. Work on an arbitrarily slightly smaller patch for uniform estimates. Both \(W\) and \(Z\) in (UP4) can be taken in this form.

## 2. The physical transpose

On smooth outputs \(\ell\) after normalization is represented by a real part of complex distributions for the derivatives of pressure on the seam, by complex coefficients for the finite point derivatives, and by a real symmetric matrix \(C\) paired by trace against the chamber matrix. The distributions have finite order since \(\mathcal C_L\) has at most polynomial growth and we restrict the functional to smooth functions. Use the invertible triangular conversions at the fixed seam to express the first part as a functional of the normal trace of a complex Euler field. The tangential \(U\) derivatives give precisely a wall distribution \(D\) supported on the seam. Independent arbitrary smooth normal trace jets there can be prescribed by an ordinary finite polynomial in \(U\) with smooth coefficients and a cutoff, so this encoding is injective. Let \(b_j\) denote the complex fluid coefficients.

Write \(G\) for the outgoing Dirichlet Green function of \(-\Delta-1\) in the true own exterior. The normal always points from the material into the fluid. The Poisson solution on that side uses \(+\partial_{\nu_Y}G(X,Y)\) against its Dirichlet data. Define a transposed outgoing field \(W_0\) by applying minus the complex observation functional in the source coordinate to \(G\). Thus it is the outgoing solution with boundary distribution \(-D\) and with the corresponding negative point dipoles \(-b_j\partial_{x_j}G(\cdot,X_j)\), where the derivative is in the specified mirror-normal source direction. Reciprocity here uses the bilinear Green formula without conjugation. The two outgoing terms give zero in that bilinear boundary formula at infinity. On \(P_-\) let \(g=\partial_\nu W_0\). This trace is smooth and \(W_0\) has zero Dirichlet data there.

These formulas can equivalently be obtained by applying the distributions to the separated smooth Green kernels only. For later injectivity, if such a field vanishes away from the fluid points, the separate dipole singularities first force \(b_j=0\). The Poisson boundary distribution then vanishes as well. Here is a direct check of the last assertion. For an arbitrary smooth wall function \(f\), solve for a compactly supported smooth test function \(v\) on the closed outer side, with value zero and inward-to-fluid derivative \(f\) at the wall, and with \((-\Delta-1)v\) vanishing there through an arbitrarily high prescribed finite order. Construct its normal Taylor polynomial recursively from the equation in a normal collar, then cut it off in the collar. For the source \(S=(-\Delta-1)v\), the outgoing zero-boundary inverse gives \(v\). Cut \(S\) off to zero in a width-\(\delta\) strip at the wall. The resulting inverse converges in the finite smooth norm needed by \(D\) by taking enough initial vanishing orders and using the bounded inverse and local regularity. For each cut-off source Green representation pairs its solution's normal trace with \(D\) by integrating against the negative of \(W_0\), hence gives zero when \(W_0=0\). Passing to the limit gives \(D(f)=0\). This avoids requiring a pointwise trace on the singular seam.

The first shape variation on the free patch consequently gives
\[
                   \Re(qg)+p^t C p=0,\qquad p=(p_1,p_2)^t .        \tag{UP6}
\]
Indeed the Euler field has datum \(-H q\). The chamber velocity \(H\nu\) has **outward room speed** \(-H\), so the derivative of the room matrix at the double eigenvalue is \(+\int H p p^t\,dS\). No variation of a second chamber face is present on this patch. We justify the variation beyond first order next.

## 3. The entire reduced eigenspace in the second variation

For smooth deformations of the whole pair use a real orthonormal frame \(v_i\) of the isolated spectral projection, with symmetric matrix \(D_Q\), equal to the identity at the reference point of this calculation. Such a smooth frame follows by fixed-domain form pullback, the isolated contour and positive square root normalization as in **receiver**. Near the free patch it is smooth in spatial variables up to the wall, by local boundary estimates. No smoothness of room eigenfunctions through the edge is required. Denote the skew connection by
\[
                 \Gamma_{ki}(H)=\int_Q v_k\,\dot v_{i,\rm Eul}.
\]
Here the Euler derivative is in \(L^2\) by pullback differentiability in \(H^1\) and subtraction of the transport term. Skewness follows by differentiating the mass identity with zero boundary traces. Rotate the frame so \(\Gamma=0\) at our base material for all velocities. Explicitly in a local embedding chart rotate by \(\exp(-\Gamma(\delta p))\) using the connection linearized at that base, with \(\delta p\) the displacement from the base. This does not alter the derivative of the matrix at the double eigenvalue. On two velocities in its kernel it does not alter the second derivative either, since all extra commutators have a scalar matrix or a zero first derivative as a factor.

For \(H\nu\) supported in the free patch, differentiation of
\(-\Delta v_i=\sum_k v_k(D_Q)_{ki}\) gives
\[
                  \dot D_Q=\int H p p^t\,dS+[D_Q,\Gamma(H)] .
\]
Indeed pair the differentiated equation with \(v_k\). On that patch \(\dot v_{i,\rm Eul}=-H p_i\), and the integration by parts boundary contribution is
\(\int(-H p_i)(-p_k)\,dS\). Elsewhere the derivative has zero trace. This identity also follows weakly by subtracting a smooth lifting of that localized trace and using the variational form on \(H^1_0(Q)\). When the patch or parametrization moves, use the actual normal component and area element. The derivative of the commutator at the base is zero by the frame choice. For velocities with disjoint supports on this patch the variation of these local area and normal factors on the other support is zero.

Let \(G_Q^\perp\) be the reduced zero-boundary Green kernel for \(-\Delta-1\) on \(Q\), inverse on the orthogonal complement and zero on the complete two-dimensional kernel. At the base the Euler derivative for \(K\nu\) supported on the free patch is orthogonal to that kernel. Its interior source is in the kernel, exactly \(\sum_k v_k(\dot D_Q)_{ki}\), and its boundary data are \(-K p_i\). By the reduced Green formula its value in \(Q\) is therefore the Poisson expression using \(G_Q^\perp\) with these data. Equivalently subtract a lifting and apply the reduced inverse, using the orthogonality to fix the missing projection. At a point \(X\) on the patch off the support of \(K\), the pressure derivative is
\[
       -\int \partial_{\nu_X}\partial_{\nu_Y}G_Q^\perp(X,Y)
                                      K(Y)p_i(Y)\,dS_Y .          \tag{UP7}
\]
This is why simply deleting the room variation from the mixed second derivative would be incorrect.

## 4. The singular coefficient forced by a persisting deficiency

For two disjointly supported normal fields on the patch, differentiate the physical shape gradient in (UP6). In this differentiation it is the formula for the gradient that is varied, without assuming that it stays zero at changed bodies. The Euler derivatives of the two physical fields \(U_A,W_0\) for the second variation \(K\nu\) have data \(-Kq,-Kg\) on the patch and no new dipoles or other boundary data. For \(W_0\) this follows directly by differentiating the separated Green kernels: the wall, normal and coefficients at the seam and the fluid source positions are fixed, and differentiation of the zero boundary data on the patch gives the indicated trace. The outgoing inverse yields the derivative. With (UP7) the kernel of the mixed variation, off the diagonal, is
\[
 \begin{split}
       &-\Re\big[(q(X)g(Y)+g(X)q(Y))\, K_A(X,Y)\big]\\
       &\hspace{8mm} - 2 p(X)^t C p(Y)\,K_Q(X,Y),\\
       & K_A=\partial_{\nu_X}\partial_{\nu_Y}G,\qquad
         K_Q=\partial_{\nu_X}\partial_{\nu_Y}G_Q^\perp .
 \end{split}                                                       \tag{UP8}
\]
The same signs occur in both terms. In particular the full matrix \(C\) enters, with its off-diagonal coefficient counted by the trace pairing.

By (UP4)–(UP5) this kernel extends smoothly through the diagonal, in the sense that its off-diagonal values are the restriction of a smooth function on the product patch. To see this, expand the two corrected velocities in (UP4). The term with both corrections has a smooth kernel by their joint smoothness with values in smooth, seam-flat fields and continuity of the second derivative there. For a term with only the first correction, fix its smooth velocity at one kernel parameter. Differentiate the first variation for the other, localized velocity along that fixed smooth change. Its density on the patch is smooth, including all parameter derivatives. Indeed the physical pressure and the transposed trace depend smoothly there on fixed smooth deformations, by the separated Green formulas and the smooth inverse. The changes have zero jets to all orders at the seam so the fixed seam conversion does not change. The chamber pressures have the same smooth dependence by projection and local regularity. The commutator derivative is zero as above, and area and normal variations of the fixed chart are smooth. The kernel is therefore jointly smooth. The reverse mixed term follows by symmetry of the second derivative on smooth inputs. Testing (UP4) against disjoint supports now proves the assertion for (UP8), regardless of any diagonal local terms.

### The local Green comparison

On any smaller patch both \(K_A\) and \(K_Q\) differ by smooth functions from one **real** kernel \(K_0\) with
\[
             K_0(X,Y)=\frac{1+o(1)}{2\pi |X-Y|^3}\qquad
                  (Y\longrightarrow X\text{ along the patch}).    \tag{UP9}
\]
Here is a proof retaining the equality of frequency and the choice of side. Take a small bounded smooth subdomain of the common local fluid, with the original boundary on a neighborhood of the smaller patch and first Dirichlet eigenvalue above one. Let \(G_0\) be its real Green kernel for \(-\Delta-1\), and \(K_0\) its two normal derivatives. Cut \(G_0(\cdot,Y)\) off in a larger common neighborhood, the cutoff being one near both arguments under consideration. In either large domain subtract this from the corresponding Green function. The singular delta terms cancel, leaving smooth sources from the separated cutoff and, for the room, the finite smooth-in-\(Y\) projection source \(-\sum v_i(\cdot)v_i(Y)\). The boundary values are zero. The required room projection of the difference is also smooth in \(Y\), since the integrals of the cut-off \(G_0\) against \(v_i\) are local zero-boundary inverses of smooth cut-off functions. Inversion and local boundary regularity in the first variable with all parameters differentiated prove joint smoothness through the patch. This also proves the assertion for the imaginary part of \(K_A\).

For the leading coefficient, in the small domain the difference of \(G_0\) from the Dirichlet Laplace kernel is bounded. Indeed the latter is bounded by \((4\pi|X-Y|)^{-1}\) by comparison, with uniformly bounded \(L^2\) sections. The resolvent identity writes the difference as that Laplace inverse on both sides of \((I-(-\Delta_D)^{-1})^{-1}\), bounded on \(L^2\). Blow up lengths at a boundary point by a factor \(1/\delta\) and multiply the kernels by \(\delta\). The Laplace kernel tends in the interior off the diagonal to the half-space kernel by comparison with the interior tangent ball and the exterior of the exterior tangent ball. Their kernels are the fundamental solution minus the Kelvin image with factor \(r/|Y-c|\) for a sphere of center \(c\) and radius \(r\). At this scale both image points tend to the tangent-plane reflection and both factors tend to one. The bounded difference just proved disappears. On separated compact sets including the boundary, rescaled zero-boundary elliptic estimates first in one variable and then the other give convergence with all fixed derivatives. The domains have smooth uniformly controlled graph charts there, and the rescaled frequency tends to zero. The double inward normal derivative of the half-space kernel on the boundary is \(1/(2\pi|X-Y|^3)\). Taking \(\delta=|X-Y|\) along any convergent subsequence of tangential directions proves (UP9).

### Polarization and the end of the cokernel

By (UP8)–(UP9) the off-diagonal function
\[
    K_0(X,Y)\,\mathcal B(X,Y),\qquad
    \mathcal B(X,Y)=\Re(q(X)g(Y)+g(X)q(Y))+2p(X)^t C p(Y)         \tag{UP10}
\]
extends smoothly through the diagonal. Thus \(\mathcal B\) is flat on the diagonal. Indeed for fixed \(X\), if the lowest Taylor term in \(Y\) has degree \(l\), take a smooth coordinate line through \(X\) on which that term is nonzero. The product along this line is a nonzero constant times \(t^l/|t|^3\,(1+o(1))\). For \(l<3\) it is unbounded. For \(l\ge3\) a smooth function with this order of vanishing would have equal two-sided leading coefficients after dividing by \(t^{l-3}\), whereas the displayed function has opposite ones. Hence every pure \(Y\) jet vanishes all along the diagonal. Differentiating those identities tangentially on the diagonal gives all mixed derivatives as well.

At each point the vectors formed by all tangential jets of
\[
      (Q,p,G_1),\qquad
        Q=(\Re q,\Im q),\qquad G_1=(\Re g,-\Im g)
\]
therefore span a totally isotropic real subspace for the symmetric form
\[
       Q\cdot G'_1+G_1\cdot Q'+2p^t C p'.
\]
Their projection onto \((Q,p)\) is surjective by (UP2). A vector of this subspace with \(Q=p=0\) must have \(G_1=0\) by pairing with arbitrary \(Q'\). Consequently \(G_1\) is a linear function of \((Q,p)\) on this subspace. Pairing vectors with \(Q=Q'=0\) gives \(C=0\). Pairing one such vector with arbitrary \(Q'\) shows that the function of \(p\) alone is zero. Its part on \(Q\) is a skew two-by-two matrix. Thus at a single point there is a real constant \(b\) relating **all** these jets by \(g=i b\overline q\) with the same \(b\). On a smaller connected patch where \(q\ne0\), such \(b\) is smooth by the order-zero relation and constant by the order-one relation. Such a patch exists by (UP2).

On this patch \(W_0-i b\overline{U_A}\) has both zero trace and zero normal derivative. Continue from it through the own exterior with the finitely many fluid points removed. The relation holds there identically. The transposed field decays at infinity, while \(\overline{U_A}\) contains a plane of modulus one plus a decaying term. Hence \(b=0\). The dipoles and wall distribution vanish by §2. Together with \(C=0\) this says that \(\ell\) kills every smooth target, since the normalization multiplier is bijective on smooth rows. The observation after (UP3) gives \(\ell=0\). This proves surjectivity at the minimum-codimension body.

All steps above used the actual Dirichlet pressure and the radiation condition in one own exterior. Neither an arbitrary complex pressure nor a freely assigned second solution would justify the transpose argument. The pressure independence needed for the spectral term is a property of the initial nonmatching construction. No corresponding statement is inferred in an exact match.
