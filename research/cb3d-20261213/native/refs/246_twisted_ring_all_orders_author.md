# Every polynomial boundary-pressure budget excludes an exact match of two fixed twisted-ring templates

**Status.** Author-side proof. All physical fields have one fixed coefficient-one plane and the standard three-dimensional outgoing condition. The unrestricted CB problem remains OPEN and NOT_LEAN_FORMALIZED.

Use the smooth twisted materials \(P_R,Q_R\), the nonconstant smooth planar rotation \(M_\phi\), and true material-outward conormals from [the first pressure estimate](resume-twisted-ring-pressure-05.md). In particular \(P,Q\) are distinct fixed smooth Jordan meridians, \(d=e_z\) after rotating space, \(k>0\) is fixed, and \(R\to\infty\) is the major radius of these connected three-dimensional materials. For **each** integer \(N\ge1\) there are \(c_N>0\), \(R_N<\infty\) such that equality of their exact original FF4 at \(R\ge R_N\) requires
\[
  \frac1R\left(\int_{\partial P_R}|q_{P,R}|\,dS+
                \int_{\partial Q_R}|q_{Q,R}|\,dS\right)
       \ \ge\ c_N R^{N/2}.                                             \tag{1}
\]
Thus any sequence of exact matches in this whole-body design would require mean absolute conormal growing faster than every fixed power of \(R\). The constants and radius thresholds depend on \(N\). The argument makes no assumption on the azimuthal Fourier content or derivatives of the physical pressure.

## Combining the two exact physical wall equations

Write \(G_3(D)=e^{ikD}/(4\pi D)\). On the true three-dimensional wall let \(S_R,K_R\) be the single and source-normal double layers, with physical surface measure. Fix \(\lambda>0\), and use
\[
       A_R=\tfrac12 I+K_R-i\lambda S_R .
\]
The identity \(S_R q=p\) on the wall and in the material gives, by the material-side normal derivative,
\((\tfrac12 I+K_R')q=\partial_\nu p\). Here \(K_R'\) is the bilinear transpose of \(K_R\) in surface measure. Consequently for every smooth test density \(v\)
\[
       \int (A_Rv)\,d\nu_R=\int v(\phi,\tau)g_R(\phi,\tau)\,d\tau\,d\phi,
 \quad d\nu_R=q\,dS/R,\quad
 g_R=(J_R/R)(\partial_\nu p-i\lambda p).                              \tag{2}
\]
All measures in (2) are pulled back to the parameter torus. The coordinate \(\tau\) is arclength on the fixed smooth meridian \(\gamma(\tau)\); \(J_R\) is physical surface area per \(d\tau\,d\phi\). Below \(A_0\) denotes the corresponding *two-dimensional* exterior combined trace on \(\partial P\), acting in \(\tau\) at fixed \(\phi\), with planar area replaced by meridian arclength. It is independent of \(\phi\) in the coordinates rotating with \(M_\phi\).

## The estimate on smooth test densities

For every nonnegative integer \(j\) there is a constant \(C_j\), for the fixed smooth meridian and twist, such that
\[
       \|(A_R-A_0)v\|_{C^j}\le C_j R^{-1/2}\|v\|_{C^{j+2}}.           \tag{3}
\]
The constant is not asserted to be uniform in \(j\). We prove (3), including the normal kernel and its differentiated diagonal.

Write the receiver as \((\phi,\tau)\) and the source as \((\phi+a,\tau+l)\), with both differences periodic. Derivatives in \((\phi,\tau)\) below always hold \((a,l)\) fixed, differentiating the source and receiver together. Put
\(\delta=|\gamma(\tau)-\gamma(\tau+l)|\), \(t=Ra\), \(h=\sqrt R\), and \(D_0=(\delta^2+t^2)^{1/2}\). The actual distance is \(D_R\). Every fixed number of common derivatives of the chord vector of the smooth meridian is \(O_j(\delta)\), and those of
\[
 B_0=n(\tau+l)\cdot(\gamma(\tau)-\gamma(\tau+l))
\]
are \(O_j(\delta^2)\). Near \(l=0\) these assertions follow by Taylor expansion, with the linear tangential coefficient in \(B_0\) identically zero. Away from that diagonal use compactness and embeddedness.

For the physical source let \(s'=\gamma(\tau+l)\), \(n'=n(\tau+l)\), \(x'=(M_{\phi+a}s')_x\), \(\rho'=R+x'\). In the physical meridian frame at the source write \(n'_m=M_{\phi+a}n'\) and \(\kappa'=n'_m\cdot M'_{\phi+a}s'\). The actual unit normal and Jacobian are
\[
       N'=\frac{n'_m-(\kappa'/\rho')e_{\phi+a}^{\rm az}}
                    {\sqrt{1+(\kappa'/\rho')^2}},\qquad
       J_R'=\rho'\sqrt{1+(\kappa'/\rho')^2},
\]
where \(e_{\phi+a}^{\rm az}\) is the source azimuthal unit vector. These formulas follow by taking dot products with both coordinate tangents. In particular \(J_R'/R=1+O_j(R^{-1})\) in every fixed common derivative.

For \(0<|t|\le h\) the exact squared-distance identity is
\[
 D_R^2
 =|M_\phi\gamma(\tau)-M_{\phi+a}\gamma(\tau+l)|^2+
 4(R+(M_\phi\gamma(\tau))_x)\rho'\sin^2(a/2).
\]
Subtracting \(D_0^2\) costs \(O_j((\delta|t|+t^2)/R+t^4/R^2)=O_j(D_0^2/R)\), for any finite number of common derivatives. Indeed the rotation increment has such derivatives \(O_j(|a|)\), and every differentiated chord remains \(O_j(\delta)\). Derivatives of \(D_0\) of positive common order are \(O_j(\delta^2/D_0)\). Thus \(D_R/D_0=1+O_j(R^{-1})\), and \(D_R-D_0=O_j(D_0/R)\), with the indicated common-derivative bounds.

Put \(B_R=N'\cdot(X-X')\). The azimuthal component of the source normal is needed at this step. Before dividing by \(\sqrt{1+(\kappa'/\rho')^2}\), its numerator is
\[
 n'_m\cdot(M_\phi\gamma(\tau)-M_{\phi+a}\gamma(\tau+l))
+(n'_m)_x(R+(M_\phi\gamma(\tau))_x)(\cos a-1)
+(\kappa'/\rho')(R+(M_\phi\gamma(\tau))_x)\sin a .
\]
The first term is \(B_0-a\,n'\cdot M_{\phi+a}^TM'_{\phi+a}\gamma(\tau)+O_j(a^2)\). The third term cancels its linear rotation term up to \(O_j(\delta|a|+a^2+(\delta+|a|)|a|/R)\), since \(\kappa'=n'\cdot M_{\phi+a}^TM'_{\phi+a}\gamma(\tau+l)\). The middle term is \(O_j(Ra^2)\). Including normalization gives \(B_R-B_0=O_j(D_0^2/R)\). All bounds remain valid at \(t=0,\delta>0\).

Apart from a common fixed multiplicative constant and sign, the double-layer kernel is \(e^{ikD_R}(ikD_R-1)B_R/D_R^3\); the planar straight-line integrand has \(D_0,B_0\). The preceding estimates show that the difference of the two kernels and each of its common derivatives through order \(j\) is bounded by \(C_j(1+D_0^{-1})/R\). For \(D_0\le1\), use \(B_0=O_j(\delta^2)\) and relative error \(O_j(R^{-1})\) in the denominators. For \(D_0\ge1\), the positive-order common derivatives of \(D_0,D_R\) are bounded on this window, the phase difference and its derivatives are \(O_j(D_0/R)\), and \(B_0=O_j(1)\). The same estimate holds for the single-layer difference by the two distance estimates alone. Replacing the Jacobian ratio by one has the same integrated cost. Replacing \(v(\phi+a,\tau+l)\) by \(v(\phi,\tau+l)\) costs \(O(|t|\|v\|_{C^{j+1}}/R)\) before the kernel. The straight-line kernels and their common derivatives are bounded by \(C_j/D_0\) on the near window, using the bound for \(B_0\). Integration in \(t\) through \(h\) bounds the total error by
\[
  C_j\|v\|_{C^{j+1}}\left(R^{-1/2}+R^{-1}|\log\delta|\right).
\]
The logarithm is integrable uniformly in \(l\). Values with \(l=0\) can be omitted in the arclength integral.

In the middle range \(h/R\le |a|\le\pi-c_0\), \(D_R\asymp R|a|\), \(|\partial_aD_R|\ge cR\), \(|\partial_a^2D_R|\le CR/|a|\), by differentiating the displayed squared-distance formula. The first derivative of its square is \(2R^2\sin a+O(R|a|+1)\). In the common-rotating frame the separation vector is \(R(e_0-e_a)\) in the horizontal plane plus a vector bounded in all common derivatives. Hence each positive-order common derivative of the distance is bounded, and its further \(a\)-derivative is \(O_j(1/|a|)\); here use \(D_R\gtrsim h\) to differentiate the norm. Source normal and Jacobian ratio are uniformly smooth. The normalized directional factor \(B_R/D_R\) is bounded in common derivatives and its further \(a\)-derivative is \(O_j(1/|a|)\). Consequently, after all prescribed common derivatives, the amplitude of either kernel with \(J'_R v\), leaving \(e^{ikD_R}\) as the oscillatory phase, is bounded by \(C_j\|v\|_{C^{j+1}}/|a|\); its \(a\)-derivative is bounded by \(C_j\|v\|_{C^{j+2}}/a^2\). Integration by parts costs \(O_j(\|v\|_{C^{j+2}}/h)\) throughout this range.

Near the opposite azimuth the scaled phase converges in \(C^2\) in \(a\) to \(2|\sin(a/2)|\), with second derivative bounded away from zero in a fixed neighborhood. All positive-order common derivatives of the unscaled phase and their first \(a\)-derivatives are bounded there. The one-dimensional second-derivative estimate therefore bounds the differentiated integral by \(C_j\|v\|_{C^{j+2}}R^{-1/2}\). Finally the omitted planar straight-line tails beyond \(|t|=h\) cost \(O_j(h^{-1})\). For the single layer integrate the phase by parts using \(D_0'/D_0^{-1}=t\), or directly \(D_0^{-1}/\partial_tD_0=1/t\); its common derivatives have the same bound since \(\partial_{\tau}^aD_0=O_a(1/|t|)\) for \(a\ge1\) on the tails. The double-layer tails are already absolutely bounded by \(C_j/h\) since \(B_0=O_j(1)\). The infinite straight-line integrals give the planar single and normal double layer. The jump \(I/2\) is identical on both walls. This proves (3). Differentiation through the weak integrals can be justified first with \(|l|>\epsilon\) in these difference coordinates, then by the uniform integrable bounds on the common derivatives. No derivative of the unknown physical \(q\) occurs.

## Testing the exact conormal at arbitrary order

The two-dimensional combined-layer inverse \(A_0^{-1}\) maps smooth functions continuously to smooth functions on the parameter torus. For detail, on a fixed smooth closed curve the kernel of its compact part is a smooth multiple of \(\log|\sin(\pi l/|\partial P|)|\) plus a smooth kernel. This follows from the Hankel series at zero and the smooth quotients \(|\gamma(\tau)-\gamma(\tau+l)|^2/\sin^2(\pi l/|\partial P|)\) and \(B_0/\sin^2(\pi l/|\partial P|)\). Such kernels improve scalar Sobolev regularity by one order, by the Fourier multipliers of the logarithm and expansion of the smooth two-variable factor. Planar combined-layer invertibility on the base space follows from the outgoing Dirichlet and interior impedance uniqueness argument. Bootstrapping gives continuity in all smooth seminorms. Differentiation in \(\phi\) commutes with this fixed meridian operator. Only finitely many seminorms are used at any one order below.

Fix \(y\) in the planar exterior and a smooth periodic test \(\chi\). The exact test for the scattered field at swept receivers is
\[
 W_R(\phi',\tau')=\int R\chi(\phi)G_3(|X_R(\phi,y)-X_R(\phi',\gamma(\tau'))|)\,d\phi .
\]
In each \(C^j\) norm, \(W_R=W_0+O_j(R^{-1/2})\), with \(W_0=\chi(\phi')G_2(|y-\gamma(\tau')|)\). The single-layer estimates just proved apply with positive meridian separation; common azimuth differentiation holds the difference of the azimuths fixed, and all source-arclength derivatives are harmless by that positive separation. In particular the \(W_R\) have bounded seminorms of every fixed order.

Set \(E_R=A_R-A_0\), \(T_R=A_0^{-1}E_R\), and use the finite test
\[
        v_{N,R}=\sum_{j=0}^{N-1}(-T_R)^jA_0^{-1}W_R .
\]
By (3) and continuity of \(A_0^{-1}\) in the smooth seminorms,
\[
 \|A_Rv_{N,R}-W_R\|_\infty\le C_N R^{-N/2},\qquad
 \|v_{N,R}-A_0^{-1}W_0\|_\infty\le C_N R^{-1/2}.                    \tag{4}
\]
Indeed the exact remainder in the first identity is \(-A_0(-T_R)^NA_0^{-1}W_R\); estimate its factors from left to right with the successively larger, still finite, seminorms required by (3). This is a finite expansion on known tests. It uses no bound on the inverse of the full three-dimensional operator at these large radii.

In (2), \(g_R=g_0+O(R^{-1})\) uniformly, where \(g_0=\partial_n p_\phi-i\lambda p_\phi,\ p_\phi(s)=e^{ik(M_\phi^Te_z)\cdot s}\). This follows from the displayed physical normal and Jacobian. The physical exterior representation \(U=p-S_R q\), followed by (2) and (4), therefore gives
\[
 \left|\int\chi(\phi)[U_{P,R}(X_R(\phi,y))-u_P^{M_\phi^Te_z}(y)]\,d\phi\right|
       \le C_N R^{-1/2}+C_N R^{-N/2}\|\nu_R\|_{\rm TV}.             \tag{5}
\]
The planar term is exact: transposing the planar combined identity for its true conormal \(q_\phi\) gives \(\int(A_0^{-1}W_0)g_0=\int W_0 q_\phi\), and planar single-layer evaluation gives \(p_\phi(y)-u_P^{M_\phi^Te_z}(y)\) in each fiber with the weight \(\chi\).

For the distinct \(P,Q\) the preceding pressure packet proves that some fixed exterior \(y,\chi\) have nonzero planar difference of these integrals, say of modulus \(\eta>0\). The proof there uses only finite Dirichlet multiplicity on a planar comparison chamber and the infinitely many different actual local directions. The swept observation points are in the unbounded common three-dimensional exterior at every azimuth for sufficiently large \(R\). Thus an exact three-dimensional match zeroes the difference of the two physical integrals. Applying (5) twice yields \(\eta\le 2C_N R^{-1/2}+C_N R^{-N/2}(\|\nu_{P,R}\|+\|\nu_{Q,R}\|)\), proving (1). Applying the estimate with \(N/2\) larger than any given power gives the stated divergence along a matching sequence.

The new estimate requires fixed smooth templates for its all-order constants. The earlier \(N=1\) conclusion has the additional uniformity over small \(C^2\) neighborhoods proved separately. An all-order pressure lower bound does not eliminate exceptional exact roots with very large pressure or a finite-radius root.
