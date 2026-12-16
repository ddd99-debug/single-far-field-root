# NAB32-1. Common smooth domain of the outgoing operators and their adjoints

This establishes a domain point in N227 and computes its first mixed second-order terms. Let $A\Subset B$ denote the genuine smooth bodies, $\Omega=B\setminus\bar A$. No shell spectral gap is needed. Work in the ordinary three-dimensional norm and take conjugate-linear first slot. Write $\mathcal P$ for the outgoing Dirichlet solution from $\Gamma_A$ restricted to the shell, $X$ for the volume closure of smooth outgoing restrictions, and $X^\infty$ for those restrictions themselves. The test domain for $T_i=-i\partial_i$ is initially $X^\infty$. Define $P$ to be the orthogonal projection on $X$.

## The trace model and regularity of the volume Gram operator

For smooth $g$ one has
\[
       c\|g\|_{H^{-1/2}(\Gamma_A)}
       \le\|\mathcal P g\|_{L^2(\Omega)}
       \le C\|g\|_{H^{-1/2}(\Gamma_A)} .                            \tag{1}
\]
For the lower estimate prescribe zero trace and arbitrary $H^{1/2}$ conormal on $\Gamma_A$ in an $H^2$ function supported in the closed shell collar, with its norm bounded by the conormal norm. This is the smooth-boundary trace lifting, localized by a cutoff. Green's formula bounds the pairing of $g$ with this conormal by the volume norm. For the upper estimate use an arbitrary $L^2$ volume test on $\Omega$, extended by zero. Solve the adjoint forced Helmholtz equation in the exterior of $A$ with zero trace and incoming radiation. Its $H^2$ norm on a fixed bounded collar is bounded by the $L^2$ load. Indeed take the free incoming potential of the compact load, using its local $H^2$ bound, then correct the trace by the incoming exterior Dirichlet solver. Green's formula pairs the volume test against $\mathcal P g$ by the conormal of that solution, with the remote Wronskian zero after conjugating the first slot. This proves (1). Hence $\mathcal P:H^{-1/2}\to X$ is an isomorphism. In particular the volume Gram operator $Z=\mathcal P^*\mathcal P:H^{-1/2}\to H^{1/2}$ is an isomorphism in boundary duality.

We also need that $Z^{-1}$ takes smooth data to smooth data. Here are details without assuming regularity of a Bergman kernel. Use a smooth tangential vector field on $\Gamma_A$, extended to an ambient compactly supported field tangent to that wall with support in the collar, identically zero near $\Gamma_B$. Its small real flow preserves both the shell and exterior. Denote the pullbacks with square-root Jacobians by $U_t$ on volume and $V_t$ on the wall. For several such fields allow an ordered product with independent parameters. Then
\[
                  U_t\mathcal P V_t^{-1}:H^{-1/2}\to L^2(\Omega)
\]
depends smoothly in operator norm. In fact its dual is the conormal solver of the preceding paragraph, transformed by the flow with smooth Jacobian factors. The transformed incoming zero-trace equation has a second-order coefficient perturbation supported in a fixed bounded region, small in $H^2\to L^2$ and smooth in parameters. Apply the unperturbed incoming solution operator from loads supported in that region to $H^2$ on a slightly larger truncated exterior. This is bounded by the same free-potential and trace correction argument. The inverse for the transformed problem on the support is therefore a norm-convergent Neumann series for sufficiently small parameters. The transformed conormal uses smooth first-order coefficients, with trace in $H^{1/2}$. This proves the stated norm smoothness by duality. No radiation condition is altered by the flow.

Consequently both $V_t Z V_t^{-1}$ and $V_t Z^{-1}V_t^{-1}$ are norm smooth on their respective Sobolev pairs. The $V_t$-orbit of $Z^{-1}g$ for smooth $g$ has all mixed parameter derivatives in $H^{-1/2}$. Taking the generating vector fields to span the tangents locally shows that all distributional tangential derivatives belong to $H^{-1/2}$, by successively removing the lower-order Jacobian terms. Local Sobolev regularity then gives smoothness. The argument also gives the same conclusion for $Z$ on smooth inputs. For any smooth volume function $F$ on the closed shell, the same pullback argument for $V_t\mathcal P^* U_t^{-1}$ gives smoothness of $\mathcal P^* F$, since $U_t F$ is smooth as an $L^2$ family. Thus $P F=\mathcal P Z^{-1}\mathcal P^*F$ belongs to $X^\infty$.

## All smooth boundary functionals and the angular kernels

For a smooth pair $g=(g_A,g_B)$ denote by $R(g)\in X$ the representative
\[
 \langle R(g),r\rangle
    =\int_{\Gamma_B}\overline{g_B}r-\int_{\Gamma_A}\overline{g_A}r ,
                    \qquad r\in X^\infty .                          \tag{2}
\]
The sign convention uses material-outward normals on both banks. Its boundary datum in the Gram inverse is $\mathcal P_{AB}^*g_B-g_A$, where $\mathcal P_{AB}$ takes outgoing traces from $A$ to $B$. The latter is smoothing with smooth adjoint on these data. For instance evaluate the field by the exterior layer formula on $\Gamma_A$, whose two kernels for observation on $\Gamma_B$ are smooth and separated. Move the outgoing Dirichlet-to-Neumann map in that formula onto the smooth kernel by its bilinear symmetry, using smooth-boundary regularity. Thus $R(g)\in X^\infty$. The identical argument with the smooth far-field kernel gives $K_\theta\in X^\infty$ for the far-amplitude representatives of N227, and also for every fixed angular derivative or complex angular evaluation on the wave quadric. These uses concern only the genuine exterior solution.

Put $\nu_i=(\nu_{A,i},\nu_{B,i})$ and use the measured traces when multiplying functions by $\nu_i$. Integration by parts gives
\[
               (T_i^*-T_i)r=i R(\nu_i r),\qquad r\in X^\infty.      \tag{3}
\]
This proves invariance of the common smooth domain under every $T_i,T_i^*$ and every finite word in them. All identities here are on this domain. In particular
\[
          [T_i^*,T_j^*]=0,\qquad \sum_i(T_i^*)^2=k^2 I
\]
there, by pairing with the original smooth domain. No vanishing mixed commutator is implied. If $n\in\mathbb R^3$ has $n\cdot(\theta-d)=0$ for real $\theta$, the conditional graph identity for $K_\theta$ at the end of N227 is now unconditional.

## The conormal Hessian contributions

Use exactly a hypothesized physical match. Coaxial symmetry follows from the physical exterior argument of N227 and R2467. Put $b_j=(D_j-kd_j)u$ and $q=(q_A,q_B)$ the material-outward pressures. On both complete walls $b_j=-i\nu_j q$. The derivatives are outgoing on the whole inner exterior because the actual sole plane is annihilated. Then
\[
 Q_{ij}:=(T_i^*-T_i)b_j=R(\nu_i\nu_j q),\qquad
 Q_{ij}=Q_{ji},\qquad \sum_i Q_{ii}=0.                            \tag{4}
\]
The trace is zero by Green in the shell with the actual $u$. More explicitly,
\[
 T_i^* T_j^* Pu=P D_i D_j u+Q_{ij}.
\]
Indeed $T_j^*Pu=b_j+kd_j Pu$ and the formula follows by (3). The entries of $Q$ cannot be dropped on the strength of their trace.

For a sign and size check let $H_C=\operatorname{div}_{\Gamma_C}\nu_C$ and use $\int_{B-A}$ for the signed surface integral. Then
\[
 \sum_{i,j}\langle Q_{ij},T_i b_j\rangle
     =\int_{B-A} H |q|^2,\qquad
 \sum_{i,j}\bigl(\|T_i^*b_j\|^2-\|T_i b_j\|^2\bigr)
     =2\int_{B-A}H|q|^2+\sum_{i,j}\|Q_{ij}\|^2.                       \tag{5}
\]
In the contraction of (4), $D_i b_j=-u_{ij}+ik d_j u_i$ and $u_{\nu\nu}=-H q$ on each wall. The extra $ik\int_{B-A}(\nu\cdot d)|q|^2$ is zero by the shell translation identity, equivalently by Green testing against $\partial_d u$. Expanding the squared norms proves the second formula. The signed mean-curvature term has not been controlled. On a mixed double wall, the derivatives after subtracting only the prescribed plane need not belong to $X$, which is needed to form (4) as an outgoing Hilbert-adjoint identity.