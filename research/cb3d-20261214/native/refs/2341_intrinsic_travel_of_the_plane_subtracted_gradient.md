# Intrinsic travel of the plane-subtracted gradient at a complete sound-soft wall

## Statement

Fix the original \(k>0,\ |d|=1,\ p=e^{ikd\cdot x}\). Let \(D\) be a nonempty bounded connected smooth sound-soft solid with compact connected full boundary \(\Gamma\), outward normal \(\nu\) and connected exterior \(G\). The total \(U=p+s\) has zero boundary trace and \(s\) is outgoing, with leading term \(e^{ikr}F(\theta)/(4\pi r)\). No convexity or genus bound is required.

Use the actual conormal \(q=\partial_\nu U\) and define
\[
 a=|q|^2,\quad t=\Im(\bar q\,\nabla_\Gamma q),\quad
 b=(d\cdot\nu)a,\quad m(\theta)=\frac{k^2}{16\pi^2}|\theta-d|^2 |F(\theta)|^2,
\]
\[
 C_D=\int_\Gamma
 \left[-(x\cdot\nu)a+\frac{1}{k}
     \big((x\cdot\nu)d+(d\cdot\nu)x\big)\cdot t\right]\,dS.
\]
The signed density \(b\) is negative on the emitting part \(E=\overline{\{b<0\}}\) apart from its zeros. Write \(d_G\) for intrinsic path distance in the closed exterior. For a real function \(l\) on \(E\) of Lipschitz constant at most one in this distance use
\[
 h_l(x)=\min_{y\in E}(l(y)+d_G(y,x)),\qquad
 \eta_l(\theta)=\lim_{R\to\infty}(h_l(R\theta)-R).
\]
The limits are uniform in direction. The following maximum exists and uses only the full boundary, its pressure and the far intensity:
\[
 \mathcal T_D=
 \max_l\left[\int_\Gamma h_l b\,dS+\int_{S^2}\eta_l m\,d\theta\right].
\]
Put \(P=(\nabla-ikd)U,\ \rho=|P|^2\) and
\[
              j=\rho d-2\Re\big((d\cdot\bar P)P\big).
\]
Then
\[
\begin{split}
 C_D&=\lim_{R\to\infty}
       \left(\int_{G\cap B_R}\rho\,dx-R\int_{S^2}m\,d\theta\right),             \tag{1}\\
 C_D-\int_\Gamma h_l b-\int_{S^2}\eta_l m
    &=\int_G(\rho-\nabla h_l\cdot j)\,dx,                                    \tag{2}\\
 C_D-\mathcal T_D&\ \ge\ \int_G(\rho-|j|)\,dx>0 .                             \tag{3}
\end{split}
\]
For every \(c\in D\) this intrinsic bound **strictly improves** the single distance test, in the precise sense
\[
 \mathcal T_D>
     \int_\Gamma |x-c| b\,dS-\int_{S^2}(c\cdot\theta)m(\theta)\,d\theta .
                                                                            \tag{4}
\]

Here is the behavior at two walls. By a strict original match we mean two solids \(A,B\) in the class above illuminated by the very same \(p\), with \(\overline A\subset B\) and **equal complete complex far fields** \(F_A(\theta)=F_B(\theta)\) for every \(\theta\in S^2\). For such a match \(\bar A\subset B\), set \(W=B\setminus\bar A\). In \(\bar W\) use intrinsic path distance and define
\[
 \mathcal T_W=\sup_{\operatorname{Lip}_{\bar W} h\le1}
           \left(\int_{\Gamma_A}h b_A-\int_{\Gamma_B}h b_B\right).
\]
Then
\[
\begin{split}
 C_A-C_B&=2k^2\int_W |U_A|^2,\qquad
 \mathcal T_A\le \mathcal T_W+\mathcal T_B,\\
 (C_A-\mathcal T_A)-(C_B-\mathcal T_B)
             &\ge C_A-C_B-\mathcal T_W>0 .                                  \tag{5}
\end{split}
\]
The last strict inequality \(C_A-C_B>\mathcal T_W\) and the formula for \(C_A-C_B\) with the mode replacing \(U_A\) hold even for **any** nonzero complex Dirichlet shell eigenfunction at \(k^2\), taking \(q_A,q_B\) from that mode in the respective material-outward directions. Thus relative positivity alone cannot test the incident atom. The separate exterior requirements are essential. No assertion of sufficiency for a collision is made.

## Proof

### Local identities

Write \(f=U/p\). Then \(\Delta f=-2ik\,\partial_d f,\ P=p\nabla f\). Consequently
\[
  \operatorname{div}j
   =-2\Re(\partial_d\bar f\,\Delta f)=0,\qquad
  \rho^2-|j|^2=4|\Im(\partial_d\bar f\,\nabla f)|^2.
\]
These follow by differentiating and expanding the real squared norm. At a zero wall \(P=\nu q\), so \(j\cdot\nu=-b\). The same formulas apply to a Dirichlet eigenfield in a bounded shell. They express the average of the two currents of the first-order spinor formulation without choosing a spin frame.

All components of \(P\) are outgoing Helmholtz fields because the derivative kills exactly the prescribed incident wave. Their leading coefficient is \(ik(\theta-d)F(\theta)\). Thus at infinity \(R^2 j\cdot\theta\to m\) uniformly. The algebra uses \(d|\theta-d|^2-2(d\cdot(\theta-d))(\theta-d)=|\theta-d|^2\theta\). By the divergence theorem
\[
       \int_{|x|=R} j\cdot\theta=-\int_\Gamma b=\int_{S^2}m
\]
for every sufficiently large \(R\). This mass is positive. Otherwise the continuous pattern vanishes, so the scattered field is zero by exterior radiation uniqueness, contradicting the nonzero plane trace. In particular \(E\) is nonempty and adding a constant to \(l\) does not change the objective.

### Removing the surface curvature from the stress calculation

For clarity the identity leading to (1) is derived here. Let
\[
 S_{ij}=2\Re(\partial_i\bar P\cdot\partial_jP)
            -\delta_{ij}(|\nabla P|^2-k^2\rho),\qquad
 J_i=\Im(\bar P\cdot\partial_i P).
\]
The Helmholtz equations give \(\operatorname{div}S=0,\ \operatorname{div}J=0\) and
\[
                  \operatorname{div}(Sx+\tfrac12\nabla\rho)=2k^2\rho.        \tag{6}
\]
Indeed the trace of the stress is \(-|\nabla P|^2+3k^2\rho\) and \(\Delta\rho=2|\nabla P|^2-2k^2\rho\).

On a full zero wall put \(L=\nabla_\Gamma\nu,\ H=\operatorname{tr}L,\ K=\det L\) on the tangent bundle. The surface Hessian formula or differentiation of \(\nabla U=\nu q\) along the surface gives
\[
 \partial_\tau P=(L\tau)q+\nu\,\partial_\tau q,\qquad
 \partial_\nu P=\nabla_\Gamma q-H\nu q-ikd q .
\]
The second formula uses \(\partial_\nu^2 U=-Hq\). Hence \(\partial_\nu\rho=-2Ha\) and \(J\cdot\nu=-kb\). The normal stress has normal coefficient \((2K+2k^2)a-2k d\cdot t\), since \(H^2-\operatorname{tr}(L^2)=2K\). Its tangential part is \((L-HI)\nabla_\Gamma a-2k(d\cdot\nu)t\). With \(x_T=x-(x\cdot\nu)\nu\), the surface divergence of \((L-HI)x_T\) is \(-H+2K(x\cdot\nu)\), by the Euclidean Codazzi identity \(\operatorname{div}_\Gamma L=\nabla_\Gamma H\) and the tangential derivative \(I-(x\cdot\nu)L\) of \(x_T\). Surface integration by parts cancels both curvature terms, yielding
\[
          \int_\Gamma (Sx+\tfrac12\nabla\rho)\cdot\nu=-2k^2 C_D.              \tag{7}
\]
This uses only the conormal of a zero trace, with no choice of phase at its zeros.

On a sphere the radial stress is
\[
  S_{rr}=2k J_r+|\partial_r P-ikP|^2-|\nabla_{\rm tan}P|^2 .
\]
The last two terms are \(O(R^{-4})\), and \(\partial_r\rho=O(R^{-3})\). These estimates follow by differentiating the outgoing kernel expansion from any fixed enclosing surface. The flux of \(J\) is exactly \(k\int m\), by its boundary formula and zero divergence. Thus the outer flux of (6) equals \(2k^2 R\int m+o(1)\). Subtract (7) with the correct exterior orientation to obtain (1).

In a shell equation (6) has no large sphere term. The inner normal for integration over \(W\) is the negative of the material normal of \(A\). This gives \(C_A-C_B=\int_W \rho\). For the mode \(v\), \(\int_W|\nabla v|^2=k^2\int_W|v|^2\). Also \(\int_W\Im(\bar v\nabla v)=0\) by integrating its divergence-free current against the coordinate functions and using the zero trace. Therefore \(\int_W\rho=2k^2\int_W|v|^2\).

### Distance and the end

The intrinsic distance on the closed exterior is finite and continuous in the usual topology. This follows from connectedness and local smooth boundary charts, which also give a local comparison with Euclidean distance. In particular \(E\) is compact in this metric. The displayed extension \(h_l\) is the largest one-Lipschitz extension of \(l\) and agrees with it on \(E\). Its interior gradient has norm at most one almost everywhere.

Fix a sphere of radius \(R_0\) strictly enclosing the solid. For \(R>R_0\),
\[
 h_l(R\theta)=
 \min_{|z|=R_0,\ \theta\cdot z\ge R_0^2/R}
          \{h_l(z)+|R\theta-z|\}.                                         \tag{8}
\]
In fact a shortest path from an emitting point exists by arc length parametrization, compactness in a bounded ball for paths of bounded length, and lower semicontinuity. Its part after the last exit from that sphere is a straight segment, since it is locally minimizing in free space. This gives the constraint shown. Conversely each such segment stays outside the ball and can be appended to a minimizing path to \(z\). As \(R\to\infty\), the distance minus \(R\) tends uniformly to \(-\theta\cdot z\). The allowed caps converge to closed hemispheres uniformly in \(\theta\), and \(h_l\) restricted to the sphere is one-Lipschitz for spherical distance. This proves uniform existence of the limit and the formula using \(\theta\cdot z\ge0\) in (8) with \(-\theta\cdot z\) in place of the distance. Normalize \(l\) to be zero at one fixed emitting point. The family is compact in the uniform norm by equicontinuity and boundedness. Extension and the limit depend continuously in that norm, which proves attainment.

Use the divergence identity for \(h_l j\) in \(G\cap B_R\). The sign on the inner boundary is \(+h_l b\). The outer flux is \(R\int m+\int\eta_l m+o(1)\) by uniform convergence and the exact total flux. The identities hold for the Lipschitz weight by the ordinary weak divergence formula on smooth bounded domains. Subtract this equality from (1) and use \(\rho-\nabla h_l\cdot j\ge\rho-|j|\ge0\). This proves (2) and the weak part of (3).

### Strict slack

We give details to exclude a degeneracy underlying any distance-only interpretation. In the full exterior \(f=1+s/p\) has real differential of rank two somewhere. To see this, put \(g=1-d\cdot\theta\). On a small angular chart where \(g|F|>0\), write \(s/p=M e^{i\varphi}\). At fixed large \(R\), the asymptotics with angular and radial derivatives give
\[
 \partial_R\log M=-1/R+O(R^{-2}),\quad
 \partial_R\varphi=kg+O(R^{-2}),\quad
 d_\theta\log M=d_\theta\log|F|+O(R^{-1}),\quad
 d_\theta\varphi=kR\,d_\theta g+O(1).
\]
Consequently the radial-angular part of \(d\log M\wedge d\varphi\) tends to \(-k(d_\theta g+g\,d_\theta\log |F|)\). Some such chart has a point where this is nonzero because \(g|F|\) is continuous, positive somewhere and zero at \(d\). For example restrict to a path from a positive point to its first zero. Also \(\partial_d f\) cannot vanish on an open subset of the connected exterior, by analytic continuation and the decay of \(f-1\) along external lines in direction \(d\). Otherwise \(s=0\) on a half-space. At a rank-two point with \(\partial_d f\ne0\) the vector \(\Im(\partial_d\bar f\,\nabla f)\) is nonzero. This proves strict positivity on an open set and hence (3).

For the shell it suffices to argue on one boundary chart. Let \(f=v/p\) with \(v\) a nontrivial Dirichlet mode in \(W\). The shell is connected: a path from any point to the outside of \(B\) in the connected exterior of \(A\) reaches the connected inner collar of the full outer wall before its first exit from \(B\). The pressure of \(v\) cannot vanish on an open part of that wall by zero extension and unique continuation for Helmholtz. Choose a patch on \(\Gamma_B\) with \(d\cdot\nu\ne0\) and \(q_B\ne0\) and a one-sided collar there with \(\partial_d f\ne0\). If \(\rho-|j|\) vanished throughout \(W\), \(df\) would have real rank one there. Up to a constant phase change, \(\partial_d\Re f\ne0\) near a chosen point. In coordinates using \(u=\Re f\) as the first coordinate and transverse real coordinates, rank one means \(f=u+iV(u)\) locally, smooth up to \(u=0\). This follows by the inverse function theorem with the wall itself \(u=0\). Substitution in \(\Delta f+2ik\partial_d f=0\) gives
\[
          \frac{\partial_d u}{|\nabla u|^2}
             =-\frac{V''(u)}{2k(1+V'(u)^2)} .
\]
Inside the connected shell observe that for a real rank-one map the cross product of the gradients of its two components vanishes. By real analyticity and the open collar this holds throughout \(W\). For any regular value attained locally, the connected regular level component through an interior regular point is a piece of a smooth hypersurface. The following compact-level argument avoids assuming global single-valuedness of \(V\).

Choose a nonzero regular value \(s\) of the real scalar \(u\) in its range in the collar, by Sard's theorem. Its level in \(W\) is compact since \(u=0\) on both walls. On any connected component the rank-one relation gives local \(V\)'s as above, now using nonvanishing \(\nabla u\). The values of \(V'\) and \(V''\) at \(s\) agree on overlaps and therefore on the component. Hence \(\partial_d u/|\nabla u|^2\) is constant there. A compact connected regular level surface separates space, and its continuous unit normal \(\nabla u/|\nabla u|\) is either the outward normal of the bounded side or its negative. At the maximum and minimum of \(d\cdot x\) on it this normal takes opposite directions parallel to \(d\), a contradiction. This proves \(\int_W(\rho-|j|)>0\).

Finally \(\operatorname{div}j=0\) gives \(\int_{\Gamma_A}h b_A-\int_{\Gamma_B}h b_B=\int_W\nabla h\cdot j\le\int_W|j|\) for every admissible shell weight. Thus \(C_A-C_B>\mathcal T_W\).

### Strict improvement and nesting

For \(c\in D\), choose \(l(y)=|y-c|\) on \(E\). Everywhere \(h_l\ge |x-c|\), so \(\eta_l\ge-c\cdot\theta\). There is a relatively open part of \(\Gamma\) on which \(b>0\) and the first inequality is strict.

For the same weight \(l\), equality \(h_l(x)=|x-c|\) is possible only if a point \(y\in E\) belongs to the segment from \(c\) to \(x\) and the segment from \(y\) to \(x\) lies in the closed exterior. This follows from equality in the Euclidean triangle inequality and existence of a minimizing path. To find the patch, maximize \(d\cdot x\) on \(\bar D\). At a maximum \(x_0\) the outward normal is \(d\), and \(d\cdot(x_0-c)>0\), so the radial projection from \(c\) is nonsingular there. A whole patch has both \(d\cdot\nu>0\) and \((x-c)\cdot\nu>0\). Shrink to a subpatch of nonzero pressure by boundary uniqueness. At every point of this patch the final segment approaching \(x\) from \(c\) lies locally **inside** \(D\). Thus no earlier \(y\) works, and \(x\notin E\) either. This proves the strict improvement by integration, since no negative contribution changes on \(E\).

For a strict original match, \(G_B\subset G_A\). The difference \(s_A-s_B\) solves the homogeneous Helmholtz equation there, is outgoing and has zero complex far field by hypothesis. Rellich's lemma and unique continuation on the connected \(G_B\) give \(U_A=U_B\) throughout \(G_B\). Since \(\Gamma_B\) lies strictly inside \(G_A\), the smooth continuation of \(U_A\) to and through this wall has zero trace there and conormal \(\partial_{\nu_B}U_A=q_B\) on both sides, with the same material-outward orientation. On \(\Gamma_A\) it has zero trace and conormal \(q_A\) by its own boundary condition. Thus \(v=U_A|_W\) is a Dirichlet shell mode with exactly the two conormals in (5). It is nonzero, since vanishing in the open shell would force \(U_A=0\) in all of \(G_A\) by continuation, impossible since \(s_A\) decays and \(|p|=1\). This justifies the use of the shell identities for the actual pair. Equality of weighted intensities alone is not used to deduce the Cauchy data.

Now restrict a maximizing extension for \(A\) first to \(\bar W\) and then to the closed exterior of \(B\). Both restrictions are one-Lipschitz in the corresponding intrinsic metrics. In the latter region the maximal extension of its values on \(E_B\) dominates the restriction, so it cannot decrease either the \(b_B\) contribution or the contribution at infinity. Adding the two bounds and using the same \(m\) proves \(\mathcal T_A\le\mathcal T_W+\mathcal T_B\). Together with the strict shell result this proves (5).

## Scope

Only the individual exterior tests use the one specified plane and the same radiated intensity. The separate stress and current proofs do not require that the joint fluid of two compared bodies be connected. The shell subtraction is asserted only in strict nesting. The question of whether the two actual conormals can simultaneously pass all tests and have the exact prescribed incident wave remains open.
