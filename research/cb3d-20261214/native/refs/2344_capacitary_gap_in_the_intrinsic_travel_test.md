# The capacitary gap in the intrinsic travel test for one plane

## Statement

Use the setting, normal and notation of the appended intrinsic travel theorem, whose identities (1) and (2) are the only scattering input to the main inequality. In particular \(C_D\) is computed from the whole conormal and its tangential derivative, \(\mathcal T_D\) from the intrinsic geometry, pressure magnitude and intensity. All normal data here are complex unless stated otherwise.

For scalar \(u\in H^{1/2}(\Gamma)\) let \(V_u\) be the decaying componentwise exterior harmonic extension of \(u\nu\). Put \(H=\operatorname{div}_\Gamma\nu\), positive on a round sphere, and define
\[
 \mathcal B_D(u)=\int_G|\nabla V_u|^2-\int_\Gamma H|u|^2,\qquad
 w=-\partial_\nu v,\qquad
 \Delta v=0\ \text{in }G,\quad v|_\Gamma=1,\quad v(\infty)=0 .
\]
Then \(\mathcal B_D\ge0\), its exact kernel is the complex span of the positive equilibrium density \(w\), and for some \(\lambda_D>0\),
\[
 \mathcal B_D(u)\ge
       \lambda_D\operatorname{dist}_{L^2(\Gamma)}(u,\mathbb C w)^2.       \tag{I}
\]
No simple connectivity is needed for this assertion.

Every true physical pressure of the prescribed plane obeys
\[
 2k^2(C_D-\mathcal T_D)>
     \mathcal B_D(e^{-ik h_*}q)
     \ \ge\ \lambda_D\operatorname{dist}_{L^2(\Gamma)}
                   (|q|,\mathbb R w)^2,                                 \tag{II}
\]
where \(h_*\) is any maximizing extension in the travel theorem. More generally, with any admissible extension \(h=h_l\), \(Y=e^{-ikh}P,\ u=e^{-ikh}q\), the exact remainder is
\[
\begin{split}
 2k^2\left(C_D-\int_\Gamma h b-\int_{S^2}\eta_l m\right)
   -\mathcal B_D(u)
       &=\int_G |\nabla(Y-V_u)|^2
               + k^2\int_G (1-|\nabla h|^2)|P|^2>0 .                  \tag{III}
\end{split}
\]

In a strict original match, meaning \(\overline A\subset B\) with the **same complex far field in every direction for the same prescribed unit plane**, use the inner and outer pressures from the same actual mode in the shell, and use the common angular density \(m\). Then the left hand side of (II) for the inner body has the additional lower bound
\[
 2 k^2(C_A-\mathcal T_A)>
       2 k^2(C_A-C_B-\mathcal T_W)
            +\mathcal B_B(e^{-ik h_{*,B}}q_B).                        \tag{IV}
\]
This couples the two pressures and an exterior term that cannot be computed solely by applying the same relative identity to a Dirichlet mode in a bounded room. These are necessary conditions. No claim of a general contradiction follows from them.

### What survives subtraction in a shell

Take **any** nonzero smooth complex Dirichlet shell mode \(v\) at \(k^2\) in the smooth connected gap \(W=B\setminus\bar A\), for an arbitrary direction \(d\), and \(q_A,q_B\) in material-outward directions. For any intrinsic one-Lipschitz function \(h\) on \(\bar W\), put
\[
 P=(\nabla-ikd)v,\qquad Y=e^{-ikh}P,\qquad u_D=e^{-ikh}q_D .
\]
Let \(V_D\) be the decaying exterior harmonic vector with boundary value \(u_D\nu_D\). Write
\[
 {\cal E}_{A,B}(h)=2k^2\left(C_A-C_B-\int_{\Gamma_A}h b_A+\int_{\Gamma_B}h b_B\right)
                    -\mathcal B_A(u_A)+\mathcal B_B(u_B).
\]
There is no far field in this quantity. One has
\[
 \mathcal E_{A,B}(h)
   =\int_{G_A}|\nabla(Z-V_A)|^2
      + k^2\int_W(1-|\nabla h|^2)|P|^2
      >0,\qquad
 Z=\begin{cases}Y&\text{in }W,\\ V_B&\text{in }G_B.\end{cases}
\]

This strict inequality therefore cannot distinguish the prescribed incident from other shell modes. Its proof appears just before the appendix.

## Proof

### A boundary quadratic form and its kernel

We use the usual finite-energy exterior Dirichlet principle in dimension three. To clarify the space and normalization, take functions in \(L^6(G)\) with gradient in \(L^2(G)\), component by component. Given a trace in \(H^{1/2}\), first take a boundedly supported extension using a smooth bounded collar and the Sobolev trace extension theorem. Differences of extensions with zero trace are in the completion of \(C_c^\infty(G)\) for the gradient norm. Indeed, multiplying by a cutoff at radius \(R\) with derivative bounded by \(C/R\), the extra term in the gradient norm is bounded by \(C\) times the \(L^6\) norm on the annulus, tending to zero by Hölder. Bounded-domain zero-trace approximation now applies. The gradient norm there controls \(L^6\) by zero extension and the Euclidean Sobolev inequality. Hilbert space projection thus gives the unique minimizing harmonic extension and the energy decomposition by orthogonality. Outside a large sphere such an extension is \(O(|x|^{-1})\) with first derivative \(O(|x|^{-2})\) and a direction-independent coefficient of \(1/|x|\) for each component. For example, expand the smooth spherical trace into spherical harmonics. The radial harmonic coefficients have powers \(r^\ell,r^{-\ell-1}\), and \(L^6\) eliminates all the growing and constant terms by Hölder on each sphere. The decaying series with the stated derivative estimates follows from the rapid angular coefficient decay. In particular \(v\) in the statement is well defined and \(w>0\) by the maximum principle and boundary point lemma.

For any such vector field \(Y\) with trace \(u\nu\) the exact identity is
\[
 \int_G(|\operatorname{curl}Y|^2+|\operatorname{div}Y|^2)
          =\int_G|\nabla Y|^2-\int_\Gamma H|u|^2 .                    \tag{A}
\]
For smooth compactly supported fields up to the wall, subtract the gradient square from the integrand on the left. The result is the divergence of the vector with entries
\(\Re(\bar Y_i\partial_jY_j-\bar Y_j\partial_jY_i)\) with summation in \(j\). Its dot product with \(\nu\) on the wall is \(H|u|^2\) by taking tangential derivatives of \(u\nu\). The outward normal for integration on \(G\) is \(-\nu\). For general data approximate \(u\) by smooth data in \(H^{1/2}\) and use a bounded trace extension on a collar preserving smoothness for smooth data. Such an extension can also be obtained by harmonic extension on the smooth collar with zero outer trace and cutoff before the other boundary. Approximate the zero-trace remainder as above. This proves (A) and nonnegativity.

If \(\mathcal B_D(u)=0\), extend \(V_u\) by zero in the material. Its distributional curl vanishes on all of \(\mathbb R^3\) since (A) gives zero in \(G\) and the jump has zero tangential part. Thus it is a gradient in all of space. One direct justification is to mollify, integrate each smooth curl-free vector on segments from the origin, and normalize the resulting functions to have zero mean on a fixed unit ball. Convergence of their gradients in local \(L^2\) and the Poincaré inequality on growing balls with that normalization give a potential in \(H^1_{\rm loc}\). The potential is constant in the connected material and has that same trace from outside. In \(G\) it is harmonic because the divergence also vanishes. Its gradient \(V_u\) has zero coefficient of \(1/r\): the curl of a constant vector \(c/r\) has leading term \(-\theta\times c/r^2\), so \(c=0\). Consequently the potential tends to a single constant at infinity by integrating its gradient radially and on spheres. By uniqueness it equals a constant plus a multiple of \(v\) in \(G\). Its gradient has normal trace a multiple of \(w\). Conversely \(-\nabla v\) is the harmonic extension of \(w\nu\) and has zero curl and divergence. This proves the kernel assertion and accounts for all topology.

For (I), otherwise choose \(u_j\perp w\) with norm one in \(L^2(\Gamma)\) and \(\mathcal B_D(u_j)\to0\). The gradient norms of \(V_{u_j}\) are bounded by the formula for \(\mathcal B_D\) and bounded curvature. Their \(H^1\) norms in a fixed collar are bounded as well, by the boundary \(L^2\) traces and integration on short normal segments. Thus \(u_j\) are bounded in \(H^{1/2}\) by the trace theorem, with a strongly \(L^2\)-converging subsequence. Its weak \(H^{1/2}\) limit has zero form by weak lower semicontinuity of the harmonic energy and continuity of the curvature term under strong \(L^2\) convergence. Here the harmonic extension is bounded linear in the gradient norm by its minimizing property. This contradicts the kernel and orthogonality. Subtracting the projection onto the kernel for general \(u\) is valid by (A).

### The propagation term

Since \(P=(\nabla-ikd)U\),
\[
 \operatorname{curl}P=ikd\times P,\qquad
 \operatorname{div}P=-ikd\cdot P .
\]
Write \(b'= \nabla h\), a real vector at almost every point. The product rule gives
\[
 \operatorname{curl}Y=ik(d-b')\times Y,\qquad
 \operatorname{div}Y=-ik(d+b')\cdot Y .
\]
Taking squared norms and adding the nonnegative scalar deficit yields, pointwise almost everywhere,
\[
 |\operatorname{curl}Y|^2+|\operatorname{div}Y|^2
     + k^2(1-|b'|^2)|P|^2=2k^2(\rho-b'\cdot j).                       \tag{B}
\]
The right hand side has finite integral by (2) of the appendix. The field \(Y\) is locally \(H^1\) up to the boundary, is in \(L^6\) by the outgoing expansion, and has the stated normal trace. Its gradient has finite energy even without derivative estimates for the distance limit at infinity. Indeed apply (A) to the cutoff of \(Y\) at large radius. The derivative of the cutoff contributes \(o(1)\) in \(L^2\) to curl and divergence by the \(L^6\) bound on annuli. The gradient on the ball is therefore uniformly bounded. This justifies (A) for \(Y\) itself. Combining (A), (B), the orthogonal energy decomposition for harmonic extension and (2) of the appendix proves (III) with weak inequality.

Equality would make \(Y=V_u\), using \(L^6\) to exclude an additive constant. But the limit of \(RY(R\theta)\) is
\[
           e^{-ik\eta_l(\theta)}\frac{ik}{4\pi}(\theta-d)F(\theta).
\]
It vanishes at \(\theta=d\) and is nonzero somewhere else, which contradicts the direction-independent leading harmonic coefficient. Continuity permits comparison everywhere even if equality was initially in a Sobolev space. Thus the inequality is strict. Finally
\(\|u-cw\|_2\ge\||u|-|c|w\|_2\)
for all complex \(c\). This gives (II). Formula (IV) follows by applying (II) at the outer wall and (5) from the appendix.

### The subtraction in the shell

Indeed the identities for the shell stress and current express the parenthesis as \(\int_W(\rho-\nabla h\cdot j)\). The pointwise curl and divergence computation applied in the gap, followed by integration by parts with its two opposite orientations, expresses twice \(k^2\) times this integral as
\[
 \int_W|\nabla Y|^2
 -\int_{\Gamma_A}H_A|u_A|^2+\int_{\Gamma_B}H_B|u_B|^2
 + k^2\int_W(1-|\nabla h|^2)|P|^2.
\]
Subtracting and adding the two boundary forms cancels both curvature terms. The full vector traces agree at \(B\). Thus \(Z\) has finite homogeneous energy and lies in \(L^6\) on \(G_A\), giving exactly the claimed decomposition by harmonic projection. If equality held, \(Z=V_A\). In the shell each component of \(Y\) would then be harmonic. Hence \(\Delta |P|^2=2|\nabla Y|^2\) there. The identities below rule out equality without assuming regular rays for \(h\).

On \(G_B\), equality gives a harmonic field \(V_A\) normal at \(\Gamma_B\), matching \(Y\) from the gap. The modulus \(|V_A|^2\) is smooth through that wall. From the gap, \(\partial_{\nu_B}|V_A|^2=-2H_B|q_B|^2\) by the zero-wall Hessian formula for \(P\), since multiplication by the scalar phase leaves the modulus unchanged. Integrating the harmonic equation in \(G_B\) gives
\(\int_{G_B}|\nabla V_A|^2=\int_{\Gamma_B} H_B|q_B|^2\), the sphere term tending to zero. Thus the exterior field has zero curl and divergence by the boundary identity, and both vanish throughout \(G_A\) by harmonic continuation. In the gap the pointwise curl and divergence formula and the zero second integral then give \(\rho=\nabla h\cdot j\) almost everywhere. This contradicts \(\int_W(\rho-|j|)>0\) for every nonzero shell mode.

Consequently strict positivity of this difference, even simultaneously for every admissible shell weight, does not distinguish the incident atom. Imposing the full complex outgoing Cauchy condition on the individual outer wall would be additional information. The argument uses no assertion about the extendibility of an arbitrary mode and makes no subtraction across an unmatched hidden chamber.

## Appendix

The full argument for the intrinsic travel identities follows. Its notation is local to that argument.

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
