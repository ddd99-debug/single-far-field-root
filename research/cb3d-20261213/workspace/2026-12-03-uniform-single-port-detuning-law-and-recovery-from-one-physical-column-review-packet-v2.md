# Uniform detuning law and recovery of a shrinking aperture from one physical column

## Statement


Fix a smooth bounded original sound-soft material \(K\), a wall point \(y\), and \(k>0\). Set
\[
    q(d,x)=\partial_{\nu_K}U_K(k,d,x),\quad
    N_y^2=\int_{S^2}|q(e,y)|^2\,de,\quad b=\frac{k}{16\pi^2}.
\]
Use the \(e^{ikr}F/(4\pi r)\) far-field convention. For each \(\epsilon\to0\), let \(C_\epsilon\subset K\) be a genuine smooth sound-soft solid with connected complete wall, material, and exterior. Its external wall agrees with that of \(K\) off a geodesic disk of radius \(L\epsilon\) about \(y\). Assume that \(W_\epsilon=K\setminus\bar C_\epsilon\) is a connected room and channel system leading to a nonempty open aperture on this disk. More explicitly, impose that traces of
\[
       V_\epsilon=\{w\in H^1(K): w=0\ {\rm a.e.\ in}\ C_\epsilon\}
\]
are supported in that disk and that some ball centered on the aperture lies in the true fluid of \(C_\epsilon\). The rest of the fluid and its internal openings may vary. In the statements below the optional slight strict inward offsets are applied after taking this aperture model.

Let \(\Lambda^+\) and \(\Lambda^-\) be the genuine outgoing and incoming exterior operators of \(K\), differentiating in the material-outward normal, and put \(R=(\Lambda^++\Lambda^-)/2\), \(I=(\Lambda^+-\Lambda^-)/(2i)\). The eigenvalues \(\mu_{\ell,\epsilon}\) below are those of the real selfadjoint form on the fixed container,
\[
       a(v,w)=\int_K\nabla\bar v\cdot\nabla w
                       -\langle\gamma v,R\gamma w\rangle ,
      \qquad v,w\in V_\epsilon,\qquad \|w\|^2=\int_K|w|^2 .
                                                                    \tag{1}
\]
Use inner products linear in their second entry. Suppose \(\mu_{1,\epsilon}\) is bounded above and \(\mu_{2,\epsilon}\ge k^2+\eta\) for a fixed \(\eta>0\). For small \(\epsilon\) choose a nonnegative real \(L^2\)-normalized ground function \(\phi_\epsilon\), and set
\[
       m_\epsilon=\int_\Gamma\gamma\phi_\epsilon\,dS>0,\qquad
       T_\epsilon=\frac{\mu_{1,\epsilon}-k^2}{m_\epsilon^2}.         \tag{2}
\]
Then the complete true scattering kernels at the fixed real frequency satisfy
\[
  F_{C_\epsilon}(\theta,d;k)-F_K(\theta,d;k)
       =\frac{q(-\theta,y)q(d,y)}{T_\epsilon-i b N_y^2}
                       + O_{C^r(S^2\times S^2)}(\epsilon)            \tag{3}
\]
for each fixed \(r\). The bounds are uniform over the stated geometries given the uniform bounds on the first two eigenvalues, the fixed wall, and the constant \(L\). The scalar \(T_\epsilon\) can have either sign and arbitrary size. The mass \(m_\epsilon\) can be arbitrarily small relative to the aperture diameter.

Thus the complete limits for a given accumulating \(T\in\mathbb R\cup\{\infty\}\), with \(+\infty\) and \(-\infty\) identified, are explicitly ranked by (3). A finite \(T\) corresponds to the unitary relative phase \(\zeta=(T+i bN_y^2)/(T-i bN_y^2)\) on the one-dimensional space spanned by \(\overline{q(\cdot,y)}\). Every other angular density orthogonal to that vector has the filled-body response in the limit; \(T=\infty\) gives the filled response for all incidences. For a single preassigned unit plane \(d_*\), \(q(d_*,y)=0\) forces an \(O(\epsilon)\) column difference for every detuning, even when the complete two-angle limit differs. If \(q(d_*,y)\ne0\), its column converges to the filled response exactly when \(|T_\epsilon|\to\infty\). The conclusion about \(O(\epsilon)\) is an estimate on a genuine physical column.

## Proof

## Exterior factorization and the lowest real mode

For complex wall trace \(g\in H^{1/2}(\Gamma)\), the outgoing exterior solution of \(K\) has FF4 amplitude
\[
             \mathcal B g(\theta)=\int_\Gamma q(-\theta,x)g(x)\,dS_x .
                                                                    \tag{4}
\]
This is the exterior Dirichlet Green representation with the source normal differentiated, or the bilinear Green identity with the actual incident plane total. Green's identity at infinity gives
\[
             \langle f,I g\rangle=b\langle\mathcal B f,\mathcal B g\rangle .
                                                                    \tag{5}
\]
Indeed the outgoing flux for one trace is \(k\int|\mathcal B g|^2/(16\pi^2)\); polarization gives (5). The exterior Dirichlet Poisson field for a point mass at \(y\) has FF4 \(q(-\cdot,y)\) by (4) for distributional data, or by differentiating the mixed reciprocity identity for the point Green function. It cannot have zero far field: by Rellich it would be zero in the exterior, while its distributional boundary trace is the nonzero point mass. Hence \(N_y>0\).

The exterior kernel of the real selfadjoint \(R\) is positive off the diagonal for sufficiently close wall points. Its principal symbol \(-|\xi|_g\) has off-diagonal inverse Fourier kernel with strictly positive homogeneous coefficient of degree \(-3\) in local surface coordinates. Terms of order zero give \(O(|x-x'|^{-2})\). The sign follows also by differentiating the half-space Poisson kernel at zero normal distance. The sign of \(R\) here uses the normal pointing into the exterior. Thus for real traces supported in this disk the positive and negative parts have nonnegative cross pairing under \(R\). To treat touching supports, approximate in \(H^{1/2}\) by smooth functions on a slightly larger sign disk, truncate their two parts at a positive level, and let the level go to zero, using the fractional difference quotient norm. Taking the absolute value of a real ground state does not increase (1). Its trace \(g=\gamma\phi_\epsilon\ge0\) is nontrivial. Zero trace would, by the variational equation near the open aperture, give zero Cauchy data there. Its extension by zero across the aperture solves the free equation locally, forcing the eigenfunction to vanish in the connected room system. These arguments give \(m_\epsilon>0\). The real form satisfies the uniform bound
\[
          a(v,v)+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2.
\]
Indeed \(R-\Lambda_0\) has order at most zero, while the negative decaying exterior harmonic map \(-\Lambda_0\) has nonnegative form. Use the compact \(L^2\) trace estimate on the fixed smooth \(K\). [Aperture sign, fixed-container trace, and weak gluing at a tangent lip](2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md)

Write \(Bv=\mathcal B\gamma v\). Since \(\gamma v\) is supported on an area \(O(\epsilon^2)\), for smooth norms of all fixed orders
\[
       \|Bv\|_{C^r}\le C_r\epsilon\|v\|_{H^1(K)},\qquad
       \alpha:=B\phi_\epsilon
            =m_\epsilon\,[q(-\,\cdot,y)+O_{C^r}(\epsilon)].         \tag{6}
\]
The second estimate averages a smooth kernel against the positive density \(\gamma\phi_\epsilon/m_\epsilon\). It remains valid however small the mass is. Similarly, define the incidence functional \(f_d(v)=\int_\Gamma\overline{\gamma v}\,q(d,x)dS_x\). Including all fixed angular derivatives,
\[
   \|f_d\|_{V_\epsilon^*}\le C_r\epsilon,\qquad
   f_d(\phi_\epsilon)
               =m_\epsilon[q(d,y)+O_{C^r_d}(\epsilon)],             \tag{7}
\]
where \(V_\epsilon\) uses its \(H^1(K)\) norm.

## Reduction of the true field

Let \(w\) denote the true total for \(C_\epsilon\) inside \(K\), extended by zero on its material. In \(G_K\) this total equals \(U_K\) plus the outgoing solution of trace \(\gamma w\). Their normal matching, (4), and (5) give the exact relations
\[
 a(v,w)-k^2\langle v,w\rangle-i b\langle Bv,Bw\rangle=f_d(v)
       \quad(v\in V_\epsilon),\qquad
          F_{C_\epsilon}(\cdot,d)-F_K(\cdot,d)=Bw .                 \tag{8}
\]
One may derive (8) by extending a test on \(K\) across \(\Gamma\) with its given \(H^{1/2}\) trace, using that the trace is zero on the closed part of the outer wall. The combined test is \(H^1\) and zero on the material, hence an admissible physical exterior test; integration on the exterior component supplies the indicated boundary term. This avoids any elliptic regularity assertion for the cusp of the cut shell.

Let \(Q_\perp=\{v\in V_\epsilon:\langle\phi_\epsilon,v\rangle=0\}\). The form \(a-k^2\) on this subspace is uniformly coercive in \(H^1(K)\). Its lower bound \(\eta\|v\|_2^2\) and the preceding Gårding estimate imply this by taking a convex combination. The bounded inverse on \(Q_\perp\) of the radiating form \(a-k^2-i b B^*B\) will be denoted by \(G_\perp:Q_\perp^*\to Q_\perp\); its bound follows from the same real part by the complex coercive form theorem. Let \(B_\perp\) be the restriction of \(B\) there and set
\[
      Y_0=B_\perp G_\perp(f_d|_{Q_\perp}),\qquad
      M_\perp=B_\perp G_\perp B_\perp^* .
\]
Then \(\|Y_0\|_{C^r_{\theta,d}}\le C_r\epsilon^2\) and \(\|M_\perp\|_{L^2\to C^r}\le C_r\epsilon^2\) by (6) and (7). If \(w=c\phi_\epsilon+v\) with \(v\in Q_\perp\), the complementary part of (8) gives the exact outgoing vector
\[
                 Bw=Y_0+c(\alpha+i b M_\perp\alpha).               \tag{9}
\]
Testing (8) against \(\phi_\epsilon\) then yields
\[
 \left[\mu_{1,\epsilon}-k^2-i b\|\alpha\|_2^2
                    +b^2\langle\alpha,M_\perp\alpha\rangle\right]c
             = f_d(\phi_\epsilon)+i b\langle\alpha,Y_0\rangle .     \tag{10}
\]
Divide the bracket by \(m_\epsilon^2\). Equations (6) and (7) give \(T_\epsilon-i b N_y^2+O(\epsilon)\), with unconstrained real \(T_\epsilon\). Its modulus is at least \(bN_y^2/2\) for small \(\epsilon\). The right side divided by \(m_\epsilon\) is \(q(d,y)+O_{C_d^r}(\epsilon)\), and the coefficient of \(c\) in (9) divided by \(m_\epsilon\) is \(q(-\theta,y)+O_{C_\theta^r}(\epsilon)\). Substitution proves (3). The same estimates show that if \(|T_\epsilon|\to\infty\) the kernel difference tends to zero even at a rate \(O_r(\epsilon^2+1/|T_\epsilon|)\), using (9)--(10) directly.

One obtains the full circle of limits by small deformations of one actual room whenever \(K\) contains a closed ball of radius \(\pi/k\) with positive clearance. Open the ball at \(y\) by a single narrow smooth channel and rescale only that deep room by a factor \(a\) near one, using a compactly supported ambient diffeomorphism. Keep the mouth and the distal portion of the channel fixed. The eigenvalues of (1) converge for \(a\to a_0,\epsilon\to0\) to the ordered Dirichlet eigenvalues of the ball scaled by \(a_0\). For the upper bound use compact interior tests. For the lower bound use the uniform form inequality and compact \(L^2(K)\) and outer \(L^2\) trace, which tends to zero on the shrinking aperture, and the fact that the removed tube outside the limiting ball shrinks to a volume-zero arc. Apply min--max to orthonormal finite spans. The first limit is \(k^2/a_0^2\), with the second uniformly larger than \(k^2\) on a sufficiently short scale interval across 1. The finite first eigenvalue is simple there for small \(\epsilon\), by the same gap, and its normalized nonnegative ground state and aperture integral \(m_\epsilon(a)\) are continuous by pullback to the fixed form space and the simple eigenprojection. Its \(H^1\) norm is uniformly bounded, so \(m_\epsilon(a)=O(\epsilon)\). For any prescribed real \(T\) the continuous function \(\mu_{1,\epsilon}(a)-k^2-Tm_\epsilon(a)^2\) has opposite signs at the two fixed ends; a root exists and every such sequence of roots approaches \(a=1\). Thus these original finite bodies achieve \(T_\epsilon=T\) exactly. A fixed nonresonant detuning tending sufficiently slowly to zero gives \(T_\epsilon\to\infty\) in the one-point compactification. These are constructions at the actual \(k\) with no symmetry or direction selection. A common sufficiently slight inward parallel deformation can make a pair of configurations strictly interior to \(K\) while preserving their limiting kernels, by per-index smooth forward continuity. [Single-room construction and the strict interior variant](2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md)

## Identification by one limiting single column

For the relative phase, use \(S_D=I+2ib\mathcal F_D\), let \(h=\overline{q(\cdot,y)}\), and put \(u=q(-\cdot,y)\). We have \(S_K h=u\). For a real smooth boundary density \(g\), compare its incoming and outgoing exterior Poisson solutions. Their difference has zero Dirichlet trace; the outgoing one has amplitude \(\mathcal B g\) and the incoming one's incoming amplitude is its conjugate. Comparing the incoming coefficient \(-2\pi h'(-\theta)/(ik)\) and outgoing coefficient \(2\pi(S_Kh')(\theta)/(ik)\) of a total with angular law \(h'\) shows \(S_K[\overline{\mathcal B g(-\cdot)}]=\mathcal B g\). Take real smooth probability densities tending to \(\delta_y\); their \(\mathcal B g\) converge smoothly. With \(P_h\) the orthogonal projection onto \(h\), (3) gives along \(T_\epsilon\to T\) the relative limit \(I+[2ibN_y^2/(T-i bN_y^2)]P_h\). This proves the phase formula and its orthogonal complement.

Suppose \(K\) and \(d_*\) are fixed and the limiting difference from the filled column is nonzero. Within the preceding model this one complete complex column determines both the limiting port \(y\) and the finite detuning \(T\). In fact (3) gives a nonzero multiple of \(q(-\cdot,y)\). If the same column came from another port \(y'\), Rellich would identify the two corresponding nonzero multiples of exterior Dirichlet Poisson fields. Their boundary traces are the corresponding multiples of \(\delta_y,\delta_{y'}\), forcing \(y=y'\) and equality of the coefficients. Now \(q(d_*,y)\ne0\), and (3) fixes the real \(T\). In particular the uniform error in (3) applies even to a port and a detuning varying with the geometry. On any compact port set with \(|q(d_*,y)|\ge c>0\) and any compact real detuning interval, the limiting column map is continuous and injective. Pairs of such parameters separated by a fixed positive distance have a positive lower \(L^2(S^2)\) discrepancy, by compactness. The constants in (3) can be taken uniformly in that compact set of ports by covering the fixed wall by finitely many sign charts and using its smooth two-variable conormal.

In particular, if a family of genuine reference bodies \(A_\epsilon\) converges to a fixed original \(A\) in the \(C^\infty\) topology of one-sided boundary normal graphs for which a full exterior half-neighborhood of the port lies in the unbounded common fluid of \(A,K\), exact equality with the \(d_*\)-columns of these open materials, or even discrepancy tending to zero, forces either \(q(d_*,y)=0\) or \(|T_\epsilon|\to\infty\). Smooth dependence of the exterior solution under these graph perturbations gives convergence of the reference column to that of the fixed smooth body. Any bounded-detuning subsequence otherwise has a finite sublimit with a nonzero boundary point mass in (3), whereas two smooth true fields are locally bounded there. This applies for every \(A\) contained in \(\bar K\). It imposes no sign on the room detuning. The fixed small-aperture hypotheses and the separation of the second mixed level specify the scope; unrestricted CB uniqueness remains open.
