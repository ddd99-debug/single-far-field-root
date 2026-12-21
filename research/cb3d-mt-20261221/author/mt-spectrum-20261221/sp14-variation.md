# Frozen observations under actual Eulerian variations

Keep **sp13-finite-signs** and **sp13-finite-jets**. The phase, marked point, coordinate frame, incident plane and measurement positions stay fixed. This chapter uses genuine equality constraints on readings, including a chosen fixed endpoint of a pair if that endpoint is an equality. An inequality on a product of two readings does not give a vanishing derivative on its interior.

## 1. The derivative and the old kernel

Let \(h\) denote a real velocity in a smooth deformation chart of the actual material. Use the velocity in the physical space, after any reparametrizations. The outward normal of the material is \(\nu\). The Eulerian response \(Z_h\), differentiated at fixed spatial points in the own fluid, is outgoing, homogeneous for \(\Delta+1\), with trace
\[
                    -(h\cdot\nu)\partial_\nu U_A .
\]
Indeed differentiating the pullback of the zero trace and subtracting the transport term gives this trace, and differentiation in an interior ball gives the homogeneous equation. Differentiability in the chart follows by the smooth pulled-back variational inverse with the unchanged outgoing operator on a large sphere, followed by local boundary estimates. The outgoing coefficient is \(DF_A[h]\) by the same fixed-sphere representation. For smooth boundaries, for example, a \(C^{4,\beta}\) velocity norm with \(0<\beta<1\) suffices for the bounds below on a fixed material by the exterior inverse and Dirichlet estimates. We state the result with norm bounds so it also applies to other spaces.

Choose a velocity norm \(\|\cdot\|_X\) controlling, on the unit ball, the same chart and path bounds as in (FS7) and (FS4), now for
\[
            T_h=\partial_x\Re(\eta Z_h),
              \qquad \mathcal W_h=\eta(Z_h-Z_h\circ M).
\]
In particular \(|T_h|,|\nabla T_h|\le B_X\) and
\(|\mathcal W_h|\le M_X\) on the corresponding regions. Take \(B_X\ge1\), \(M_X\ge40 B_X\). Write \(\mathcal C_X\) for the resulting (FS4) constant. The exterior geometry is unchanged at the differentiation point.

For each selected index on the \(K\) directions assume an old endpoint was fixed with zero derivative in the admissible subspace \(X_0\), the kernel of the old linearized equations. This subspace may include any additional linear constraints, in particular all three entries of a chamber matrix. A fixed node anywhere in the interval has the same effect. Use the masses and \(d_*\) in (FS3)–(FS4). Then
\[
 \begin{split}
   \sup_{h\in X_0,\ \|h\|_X\le1}
       \|D(F_A-F_A\circ M)[h]\|_{L^2(S^2)}
             &\le \sqrt{\mathcal C_X}\,d_*^{\,2^{-J-1}},\\
   \sup_{h\in X_0,\ \|h\|_X\le1}
             |T_h(P+T e_t+S e_s)|
             &\le40 B_X d_*
                   \quad(|T-t_*|,|S|\le t_*^2/1024).
 \end{split}                                                       \tag{FV1}
\]
For complex \(T,S\) the second inequality concerns the continuation of the real projection. The proof applies (FS7)–(FS14) directly to \(T_h\), with a true radial zero in each interval, and uses the outgoing flux of \(\mathcal W_h\). The vanishing of the wall trace of the original field was never needed in these arguments. In the same way (FJ1)–(FJ6) give the first inequality with \(e^{-I_{\rm phys}}\) in place of \(d_*\), when the bounds on \(D^nT_h\) and the mirror rows of \(T_h\) are uniform on the indicated unit ball. For moving-wall jet constraints these must be Eulerian bounds, accounting for transport unless the velocity jets vanish sufficiently far. We do **not** transfer (FJ7)–(FJ14) in this way, since a general Eulerian response has nonzero Dirichlet data.

## 2. Dividing out same-direction zeros

Suppose additionally a target direction \(m\ge m_0\) has old exact zero readings at distinct frozen nodes of the schedule in that direction. Use at most one per index in this paragraph. Denote their positive coordinates in (FS8) by \(x_j\), their mass (FS3) by \(S_{\rm old}\), and their Blaschke product by \(B_{\rm old}\). They need not contribute to the list used to obtain \(d_*\). For a new real coordinate \(x\ge16\), put
\[
           a_*=(\log(1/(4d_*))-432 S_{\rm old})_+ .
\]
For the physical projected analytic function \(g_m\) of (FS7), if it has these zeros and the (FS4) test data, and for each corresponding Eulerian projected \(g_{m,h}\) with \(\|h\|_X\le1\) in the old kernel satisfying (FV1), we have respectively
\[
  |g_m(x)/B_{\rm old}(x)|\le 10B e^{-a_*/x},\qquad
  |g_{m,h}(x)/B_{\rm old}(x)|\le 10B_X e^{-a_*/x}.                 \tag{FV2}
\]
Use the respective test values of \(d_*\) when they differ, and removable values at old zeros.

Indeed the divided functions normalized by \(10B\) and \(10B_X\) are bounded by one in the half-plane. For \(a=2^{\alpha_m}\in[4,8]\) take the disk \(|z-a|\le1/16\). It maps by \(w=(z^{1/\alpha_m}-1)^2\) into \(|w-1|\le1/4\), by the derivative bound \(|(z^{1/\alpha_m})'|\le1/2\) on that disk. The angle \(\lambda_m\) belongs to the corresponding (FS14) patch by (FS1). The undivided normalized functions are bounded there by \(4d_*\). Since the old coordinates obey (FS1),(FS8), in particular \(x_j>18\), we have
\[
      -\log|B_{\rm old}(z)|
        \le\sum_j \frac{4|z|}{x_j}\le 288 S_{\rm old}.
\]
Here \(|z|<9\), and the larger constant in \(a_*\) is harmless. The negative logarithms of the divided normalized functions are therefore at least \(a_*\) on the disk and nonnegative elsewhere. Outside the disk in the right half-plane the harmonic function
\(\log|(z+a)/(z-a)|/6\)
is zero on the imaginary axis, tends uniformly to zero at infinity, and is at most one on the disk boundary, since the quotient is at most \(257\) there. Comparison with the negative logarithms on expanding half-disks gives the lower bound \(a_*\log|(z+a)/(z-a)|/6\). For \(x\ge16\) the harmonic factor is at least \(2a/(6x)\ge1/x\). This proves (FV2).

Thus in the old-kernel gain at this new node the factor \(|B_{\rm old}(x)|\) appears on both sides of the proposed correction, in the actual defect and in every linear variation. If \(b\) is the actual reading, \(G\) is the gain of its derivative in that kernel, and \(x\) is distinct from all old nodes, then
\[
        \frac{|b|}{G}\ge
          \frac{|g_m(x)/B_{\rm old}(x)|}{10B_X}\,
                      e^{a_*/x}                                  \tag{FV3}
\]
with \(a_*\) taken from the derivative test. This is used for \(G>0\). If \(b=0\) no correction is necessary. For \(b\ne0\) and \(G=0\) there is no linear correction. No lower bound on the right side of (FV3) follows from counts alone. The quotient estimate is informative when the other-angle budget is large compared with the old radial cost and with \(x\).

## 3. Actual path lengths

Suppose a piecewise \(C^1\) path of true materials retains the old equalities, the prescribed geometry and the data of the estimates with uniform constants. Put \(L_X=\int\|h_\sigma\|_X\,d\sigma\), with the norm at each point for the actual velocity. The first right hand side of (FV1) times \(L_X\) bounds the norm of the change in the **difference far field**. The second right hand side times \(L_X\) bounds the change at each point of the patch. For the frozen new point of (FV2) the change of its actual reading is at most
\[
                  10 B_X |B_{\rm old}(x)|e^{-a_*/x} L_X .         \tag{FV4}
\]
These follow by integrating the true derivative. In particular to remove a given nonzero defect along such a path one needs at least the length given by (FV3), with the uniform constants. There is no existence claim about a path, no control of branches without the prescribed clearances, and no persistence conclusion for arbitrary weak product inequalities.
