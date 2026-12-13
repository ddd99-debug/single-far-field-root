# A positive wall measure for arbitrary arrays of shrinking apertures in a single ground-state resonance

## Statement


Let \(K\) be a fixed original smooth sound-soft obstacle in three dimensions, \(\Gamma=\partial K\), \(k>0\), and \(q(d,x)=\partial_{\nu_K}U_K(k,d,x)\). Put \(b=k/(16\pi^2)\). Let \(C_j\subset K\) be original smooth solids opening a connected fluid system \(W_j=K\setminus\bar C_j\) to the exterior. On the smooth fixed container use
\[
   V_j=\{v\in H^1(K):v=0\text{ a.e. on }C_j\},\qquad
   a_j(v,w)=\int_K\nabla\bar v\cdot\nabla w
                 -\langle\gamma v,R\gamma w\rangle ,
   \quad R=(\Lambda^+_K+\Lambda^-_K)/2 .
\]
Here the two operators are the outgoing and incoming exterior Dirichlet-to-Neumann maps in the material-outward normal, and \(\langle\cdot,\cdot\rangle\) is linear in its second entry. Assume traces of \(V_j\) are supported up to surface-null sets in measurable aperture sets \(\Sigma_j\subset\Gamma\) of area \(a_j^0\to0\). Their number, location, diameter and separation are unrestricted; their union can become dense on the complete wall. Assume some open mouth admits a ball centered on \(\Gamma\) in the true \(C_j\)-fluid. Suppose the first two ordered eigenvalues of the form in \(L^2(W_j)\) satisfy
\[
              \mu_{1j}\to k^2,\qquad \mu_{2j}\ge k^2+\eta,\quad\eta>0.
\]
This spectral condition includes a system of thin channels meeting one fixed limiting chamber in its simple ground mode, assuming the bounded mixed-form limit gives its Dirichlet spectrum. The theorem itself only uses the displayed gap and the stated aperture and connectedness conditions.

Let \(\phi_j\) be a real \(L^2(K)\)-normalized ground eigenfunction, with sign chosen by \(\langle |\phi_j|,\phi_j\rangle\ge0\). Its trace \(g_j\) has \(m_j=\|g_j\|_{L^1(\Gamma)}>0\). Define a signed measure, a probability measure, and a real detuning by
\[
   d\sigma_j=(g_j/m_j)\,dS,\qquad d\rho_j=(|g_j|/m_j)\,dS,\qquad
   T_j=(\mu_{1j}-k^2)/m_j^2 .
\]
For a finite real measure \(\mu\) on \(\Gamma\) set \(Q_\mu(d)=\int_\Gamma q(d,x)\,d\mu(x)\), \(N_\mu=\|Q_\mu\|_{L^2(S^2)}\). Then
\[
 \|\sigma_j-\rho_j\|_{\rm TV}\le C(a_j^0)^{1/2},\qquad
 \inf_{\substack{\mu\ge0\\\mu(\Gamma)=1}}N_\mu>0,                 \tag{1}
\]
and for the genuine full two-angle scattering kernels
\[
 F_{C_j}(\theta,d)-F_K(\theta,d)
     =\frac{Q_{\sigma_j}(-\theta)Q_{\sigma_j}(d)}
                   {T_j-i b N_{\sigma_j}^2}+O_{C^r}(a_j^0)
     =\frac{Q_{\rho_j}(-\theta)Q_{\rho_j}(d)}
                   {T_j-i b N_{\rho_j}^2}+O_{C^r}((a_j^0)^{1/2}) .  \tag{2}
\]
All fixed angular derivative orders are allowed. In particular every subsequential limit is described by a positive probability \(\mu\) on the whole wall and one real \(T\), with the one-point compactification value \(\infty\) giving zero discrepancy. Equation (2) does not assert realizability of every positive wall measure by an aperture array. If the interior of K accommodates a closed ball of radius π/k with positive clearance, the explicit single-port family realizes any point measure and any limiting detuning. [Real single-port phase construction](2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md)

## Proof

## The sign of the radiating trace

The real symmetric kernel of \(R\) is positive off the diagonal at all sufficiently close pairs on the fixed compact smooth wall. Its local order-one symbol is \(-|\xi|_g\), whose off-diagonal kernel has a positive homogeneous leading coefficient of degree \(-3\), while order zero contributes \(O(|x-x'|^{-2})\). Away from that diagonal neighborhood the smooth kernel is bounded below by a fixed \(-C_0\). It follows that for every real \(g\in H^{1/2}(\Gamma)\)
\[
        \langle g_-,R g_+\rangle
                  \ge -C_0\|g_-\|_{L^1}\|g_+\|_{L^1} .              \tag{3}
\]
For smooth \(g\) first truncate the positive and negative parts at a positive value to give separated supports, so that the kernel expression is an ordinary integral. Then take the truncation level to zero and approximate a general \(g\) by smooth traces in \(H^{1/2}\). The positive and negative part maps are continuous in this fractional Sobolev norm by their Lipschitz bound on difference quotients and uniform integrability along norm-convergent sequences. The order and sign facts for the exterior symbol are detailed in the single-port proof. [Boundary factorization](https://doi.org/10.4171/JST/399)

The uniform inequality \(a_j(v,v)+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2\) follows from the nonnegative form of the negative harmonic exterior map, the order-zero difference, and compact outer trace in \(L^2(\Gamma)\). Since \(\mu_{1j}\to k^2\), the spectral gap implies
\[
       a_j(v,v)-\mu_{1j}\|v\|_2^2\ge c'\|v\|_{H^1(K)}^2
        \quad (v\perp\phi_j)
\]
for large \(j\), by combining the spectral \(L^2\) bound with this form estimate. Set \(s=\langle\phi_j,|\phi_j|\rangle\ge0\) and \(v=|\phi_j|-s\phi_j\). The bulk energy of a real Sobolev function and its modulus is the same. Using the ground eigenvalue identity and (3),
\[
  c'\|v\|_{H^1}^2
  \le a_j(|\phi_j|,|\phi_j|)-a_j(\phi_j,\phi_j)
  = -4\langle(g_j)_-,R(g_j)_+\rangle \le C m_j^2 .
\]
The trace cannot vanish identically: in that event the variational equation near an open mouth would also impose zero normal derivative there and give unique continuation of the zero extension into the connected fluid. On \(g_j<0\), the trace of \(v\) equals \((1+s)|g_j|\). Thus
\[
     \|(g_j)_-\|_{L^1}\le (a_j^0)^{1/2}\|\gamma v\|_2
                            \le C(a_j^0)^{1/2}m_j .
\]
This proves the first part of (1) without requiring the two mouths in a bilinear pairing to be close.

For any finite measure \(\mu\), the outgoing exterior Dirichlet Poisson field with distributional trace \(\mu\) has FF4 amplitude \(Q_\mu(-\theta)\). This follows by differentiating the Dirichlet point Green function at its source-wall point and integrating against \(\mu\). The local Poisson extension recovers its data at the wall in distributions. Thus \(N_\mu=0\) forces \(\mu=0\) by Rellich and unique continuation in \(G_K\). The probabilities on the compact wall are weak-star compact, and their \(Q_\mu\)'s depend continuously in every fixed angular \(C^r\) norm, by the smooth fixed two-variable kernel and compactness. Their norms therefore have strictly positive minimum. In particular \(N_{\sigma_j}\) also has a uniform positive lower bound by the total variation estimate. This proves the other part of (1).

## Radiating equation

For a wall trace write \(\mathcal B g(\theta)=\int_\Gamma q(-\theta,x)g(x)dS_x\); let \(Bv=\mathcal B\gamma v\). The physical normal flux gives \(\Im\Lambda_K^+=b\mathcal B^*\mathcal B\) in boundary duality. For the true inner field \(w\) with unit plane \(d\), extended by zero in \(C_j\), the exact equation on \(K\) is
\[
 a_j(v,w)-k^2\langle v,w\rangle-i b\langle Bv,Bw\rangle=f_d(v),
 \qquad f_d(v)=\int_\Gamma\overline{\gamma v}\,q(d,x)\,dS_x .
\]
Its full far-field difference from \(K\) is \(Bw\) by the exterior Dirichlet representation. This weak equation is valid at the physical lip by gluing on the fixed smooth container. Equip \(V_j\) with its inherited \(H^1(K)\) norm. Both \(\|B|_{V_j}\|_{V_j\to C^r}\) and the corresponding \(C_d^r\) bound on \(f_d\) are at most \(C_r(a_j^0)^{1/2}\). The ground evaluations are exact:
\[
        \alpha=B\phi_j=m_j Q_{\sigma_j}(-\cdot),\qquad
        f_d(\phi_j)=m_j Q_{\sigma_j}(d).
\]
On \(v\perp\phi_j\) the real part of the true form is uniformly coercive by \(\mu_{2j}\ge k^2+\eta\). Let \(G_\perp\) be the uniformly bounded inverse of its complex restriction and \(B_\perp\) the restricted radiation map. Set \(Y=B_\perp G_\perp f_d|_\perp\), \(J=B_\perp G_\perp B_\perp^*\). Thus \(\|Y\|_{C^r_{\theta,d}}+\|J\|_{L^2\to C^r}\le C_r a_j^0\). Splitting \(w=c\phi_j+v\), \(v\perp\phi_j\), gives exactly
\[
 \begin{split}
  Bw&=Y+c(\alpha+i bJ\alpha),\\
  c\,[\mu_{1j}-k^2-i b\|\alpha\|_2^2+b^2\langle\alpha,J\alpha\rangle]
        &=f_d(\phi_j)+i b\langle\alpha,Y\rangle .
 \end{split}
\]
The bracket divided by \(m_j^2\) has its imaginary part uniformly separated from zero by (1). Consequently replacing it by \(T_j-i b N_{\sigma_j}^2\) costs \(O(a_j^0)\) in its inverse, uniformly in real \(T_j\). The remaining normalized errors have this same bound in all fixed angular norms. This proves the first formula of (2). Replacing \(\sigma_j\) by \(\rho_j\) with (1) proves the second, again uniformly in \(T_j\). [Direct scalar elimination for a single aperture](2026-12-03-uniform-single-port-detuning-law-and-recovery-from-one-physical-column.md)

## What one actual limiting column determines

Fix \(d_*\). A nonzero limiting column difference determines both the probability measure \(\mu\) and the finite \(T\) uniquely, even when the aperture centers become dense. In fact (2) represents this column by a nonzero multiple of the far field with Dirichlet boundary source \(\mu\). Equality of two such columns identifies the two scaled boundary distributions by Rellich and their Dirichlet traces. Their total masses, each previously normalized to one, identify the scalar factors, and hence the measures coincide. Since \(Q_\mu(d_*)\ne0\), the coefficient then identifies \(T\). Compactness shows that \(\rho_j\) converges weak-star and \(T_j\) converges in the one-point compactification whenever that single complex column has a nonzero limit. A subsequence with zero limiting discrepancy requires \(T=\infty\) or \(Q_\mu(d_*)=0\).

Suppose a smoothly convergent sequence of genuine reference bodies has limit \(A\) with \(\bar A\Subset K\), and the discrepancy of its \(d_*\)-column from that of \(C_j\) tends to zero. If the common limiting column differs from that of \(K\), then

* \(K\) has a real analytic complete wall.
* The recovered \(\mu\) has a nonnegative real analytic density on \(\Gamma\), with support the whole connected wall.
* \(k^2\) is a Dirichlet eigenvalue of \(K\setminus\bar A\) strictly above its ground eigenvalue.

Indeed on \(G_K\) the true \(U_A-U_K\) equals the outgoing Poisson field for \(\alpha\mu\), \(\alpha=Q_\mu(d_*)/(T-i bN_\mu^2)\ne0\). Taking boundary traces gives \(U_A|_\Gamma=\alpha\mu\) in distributions. Since \(U_A\) is real analytic through the complete wall, \(\mu\) first has a smooth nonnegative density, and the nontrivial real Helmholtz solution \(\Im(U_A/\alpha)\) vanishes on the entire smooth \(\Gamma\). Its nontriviality on every open set follows by continuation and the nondecaying standing incident quadrature at infinity. A smooth hypersurface contained in the zero set of a nontrivial real analytic function is itself real analytic, including at critical points (Malgrange, Ideals of Differentiable Functions, VI, Proposition 3.11 and Example 3.11.2). Applying this to \(\Gamma\) shows that the density \(\Re(U_A/\alpha)|_\Gamma\) is real analytic and nonzero somewhere. It has full support by connectedness. The distribution/area convention here means that the coefficient of \(\mu\) as a density relative to \(dS\) equals the smooth wall value divided by \(\alpha\).

The imaginary part \(v=\Im(U_A/\alpha)\) vanishes on both walls of the connected smooth shell \(K\setminus\bar A\), and there is nontrivial. If \(k^2\) were its ground eigenvalue, after a sign choice the outer normal derivative of \(v\) would be strictly negative on all of \(\Gamma\) by the Hopf lemma. Apply Green's identity with \(u=\Re(U_A/\alpha)\), zero on the inner wall, to obtain \(\int_\Gamma u\,\partial_\nu v=0\). This contradicts \(u\ge0\) on \(\Gamma\) and its positive total integral. This proves the spectral statement.

Thus any singular component of the recovered probability, any proper closed support, any nonanalytic wall germ of \(K\), or a shell with \(\lambda_2(K\setminus\bar A)>k^2\), excludes such a smooth strictly inner reference. If merely \(\bar A\subset\bar K\), the first trace identity still forces a smooth density: the physical \(U_A\) is smooth up to its own wall and has a smooth extension as a function near that wall, while on the filled exterior it is the true field. Smooth dependence of the original direct scattering problem on smoothly convergent walls passes these conclusions to the varying references. These are restrictions on true single-plane data in a singular hard-obstacle limit. The unrestricted CB problem remains open.
