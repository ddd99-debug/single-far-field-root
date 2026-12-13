# An arbitrarily localized bulge of one true wall cannot be compensated by retuning both frequency and direction

## Statement

Let \(A\ne B\) be original three-dimensional CB sound-soft solids with arbitrary topology, and let \(I\Subset(0,\infty)\) be a compact interval. Use exactly one coefficient-one plane \(e^{i\kappa d\cdot x}\) in each experiment, \(\kappa\in I,\ d\in S^2\), with the full complex \(e^{i\kappa r}/(4\pi r)\) normalization.

Suppose the undeformed pair has a matching experiment in \(I\). Let \(Q\) be a nonempty bounded comparison component of \(G_j\setminus\bar E\), \(E\) the unbounded common fluid. Choose any regular relatively open face of \(\partial Q\) on a true wall disjoint from the other wall, and any nonempty subpatch compactly contained in it. Such a face exists in strict nesting and in the exposed crossing situation. Then one can deform **only that true wall**, leaving the other body fixed, by a nonnegative smooth outward normal bump of arbitrarily small support in the subpatch, so that for small nonzero height \(t\)
\[
 \inf_{\kappa\in I,\ d\in S^2}\ \max_{i}
 \big|F_{A(t)}(\theta_i;\kappa,d)-F_{B(t)}(\theta_i;\kappa,d)\big|\ \ge c|t|.
                                                                            \tag{1}
\]
Here the finite ordinary receivers can all be selected in any prescribed nonempty open aperture. The constants may depend on the original pair, the frequency band, the chosen bump and the aperture. All near-base shapes are original legal ones, including for small negative \(t\). Near an undeformed real match \((\kappa_*,d_*)\) the same observations can also control \(|\kappa-\kappa_*|\) linearly. In a compact interval with no base match there is already a uniform positive gap, which persists for small perturbations.

There is a multivariable version. Write \(m(\kappa)\) for the Dirichlet multiplicity of \(\kappa^2\) on this same \(Q\), and let \(\mathcal K\) be the finite nonempty set of base matching frequencies in \(I\). For any
\[
     1\le p\le \min_{\kappa\in\mathcal K}(m(\kappa)-1)
\]
one may use \(p\) independently variable bump heights \(\tau=(\tau_1,\ldots,\tau_p)\), each supported in its own arbitrarily prescribed disjoint open subpatch of that face. A dense open set of ordered choices of centers works; sufficiently concentrated normalized nonnegative smooth bumps at these centers give (1) with \(|\tau|\) in place of \(|t|\). At every real matching base input the joint local holomorphic ideal of the actual receiver differences is
\[
                 (\tau_1,\ldots,\tau_p,\kappa-\kappa_*,J_{\rm ang}),             \tag{2}
\]
where \(J_{\rm ang}\) is the original pair's unmoved fixed-frequency angular observation ideal. In particular even a multiple angular zero cannot absorb any of these shape changes through a simultaneous frequency and direction adjustment. Each individual measured number still concerns just the original pure plane at that input.

## Proof

**The common finite list and the two real phases.** The geometric entrance and the comparison-component argument in the appendix give a bounded Lipschitz \(Q\), including when the original walls have arbitrary unseen intersections. Such a component has at least one free other-wall face: its relative boundary in the connected \(G_j\) is nonempty because \(E\) supplies a nonempty open subset outside it. At a relative boundary point in \(G_j\), an exposed other-wall face is smooth and is disjoint from \(\Gamma_j\); the adjacent half of that chart is in the component. Equivalently the component is reached by following a path in \(G_j\) to \(E\). A nested shell also has its two separate walls. On any chosen regular free face the modes have smooth conormals by local smooth elliptic boundary regularity.

At equality the true restriction \(u=U_j|_Q\) is a nonzero Dirichlet eigenfunction of \(-\Delta_Q\) for \(\kappa^2\). Its real and imaginary parts are linearly independent: a vanishing real quadrature propagates from \(Q\) to all of the connected own fluid, contradicting the order-one oscillation of that quadrature of the incident plane along the incident axis at infinity, where the outgoing part is \(O(1/r)\). In particular \(m(\kappa)\ge2\). There are finitely many such frequencies on \(I\) by compact resolvent. At each such frequency, the traces in \(Q\) of distinct matching directions are complex linearly independent. A vanishing finite linear combination would propagate to the full own exterior and make the corresponding finite plane sum \(O(1/r)\). On a ray with distinct projected directions the long-interval mean of the squared modulus is the sum of the squared coefficients. It cannot tend to zero except for the zero combination. Consequently there are at most \(m(\kappa)\) matching directions and only finitely many base inputs to address.

**Rank from one surface patch.** At one such input select a real \(L^2(Q)\)-orthonormal basis \(\psi_1,\ldots,\psi_m\) of the eigenspace. Write \(u=\sum b_l\psi_l\), with \(b\in\mathbb C^m\). The independence just proved means that \(b\) is not a scalar multiple of a real vector. Set \(w(x)=(\partial_{n_Q}\psi_l(x))_{l=1}^m\), with \(n_Q\) the outer normal of \(Q\), and \(q(x)=w(x)^\mathsf T b\). On every nonempty open subset of the face the real vectors \(w(x)\) span \(\mathbb R^m\). Otherwise a nonzero real eigenmode would have both Dirichlet and Neumann trace zero there and vanish in \(Q\) by Cauchy uniqueness. The same gives complex spanning over \(\mathbb C\), and the nonzero set of \(q\) is open dense.

Successively choose centers \(x_i\) in their assigned subpatches to have the columns
\[
                  b,\quad q(x_i)w(x_i)\quad (1\le i\le p)                       \tag{3}
\]
complex linearly independent for every input on the finite list. At a given step the current span is a proper complex subspace. Outside the zero set of \(q\), failure would require \(w(x_i)\) to lie in this subspace, a closed constraint with empty interior on each open subpatch by the spanning property. For all finitely many matches the allowed choices remain dense open. Continuity of (3) gives openness for complete tuples, and the same argument starting in arbitrarily smaller prescribed product neighborhoods gives density. At \(p=1\), already any nonzero \(w(x)\) with \(q(x)\ne0\) is independent of \(b\), because it is real.

Choose smooth nonnegative bumps of integral one on that true wall concentrating at these centers, supported in the assigned patches. Extend their outward normal velocities \(X_i\) smoothly with compact support in disjoint free collars avoiding the other wall. For \(\Phi_\tau(x)=x+\sum_i\tau_iX_i(x)\) all sufficiently small real parameters give global diffeomorphisms fixing the other complete wall and an outer housing collar. They transport the whole comparison geometry, including hidden fluid. The derivative of the pulled-back form \(-\Delta-\kappa_*^2\) on its real eigenspace, as a matrix of form pairings in the \(L^2\) basis, is the Hadamard matrix
\[
 (C_i)_{ab}=-\int_{\partial Q} (X_i\cdot n_Q)
                    \partial_{n_Q}\psi_a\,\partial_{n_Q}\psi_b\,dS .
\]
Only the smooth chosen face contributes. To verify the identity without edge regularity, differentiate the two metric terms in the pulled-back form and the Jacobian mass term. In the smooth support collar the resulting volume density is the divergence of
\[
 X_i(\nabla\psi_a\cdot\nabla\psi_b-\kappa_*^2\psi_a\psi_b)
       -(X_i\cdot\nabla\psi_a)\nabla\psi_b-(X_i\cdot\nabla\psi_b)\nabla\psi_a
\]
by the eigen-equations. On the face the two tangential gradients of the functions vanish. Integrating gives the stated negative normal pairing. Faces outside the collar have zero vector field there. The sign of \(X_i\cdot n_Q\) is a fixed material-to-chamber orientation sign times the nonnegative bump. Hence \(C_i b\) approximates the same fixed sign times \(q(x_i)w(x_i)\), up to the immaterial minus sign. For sufficiently concentrated *finite* bumps,
\[
                          [\,b,C_1 b,\ldots,C_p b\,]
\]
has rank \(p+1\) at every input on the list.

**Recovering every shape coordinate and the frequency as germs.** At a base matching experiment put \(\rho=\kappa^2-\kappa_*^2\), a regular local coordinate. Complexify the bump parameters and two angular coordinates near the real base. The fixed-housing pulled-back own Dirichlet problems are holomorphically invertible near the base, using the outgoing sphere DtN at the varying \(\kappa\), which is analytic near positive real \(\kappa_*\). The shape and frequency analyticity can also be read directly in [Dalla Riva, Luzzini and Musolino, *Multi-parameter analysis of the obstacle scattering problem*](https://arxiv.org/abs/2110.05393). Let \(J\) be the actual aperture observation ideal in this local ring, and \(R\) its further quotient by the \((r+1)\)st power of the maximal ideal, for arbitrary \(r\).

In \(R\), all far-field differences vanish at all observation angles, by testing coefficient functionals and angular analyticity as in the appendix. The frequency now varies. Outside the housing each outgoing spherical harmonic of the difference at fixed radius is its harmonic far-field coefficient times a scalar analytic in \(\kappa\) near \(\kappa_*\) (the spherical Hankel multiplier in the chosen normalization). It too vanishes in \(R\). Throughout the pulled-back \(E\), equality follows by induction on the nilpotent maximal-ideal filtration, using homogeneous Helmholtz unique continuation on each graded part. As in the appendix the selected total restricts to \(v\in H^1_0(Q)\otimes R\) satisfying the pulled-back variational equation \(L(\tau,\rho)v=0\), with base value \(u\).

Split off the eigenspace using the fixed energy inner product. Solve the complementary equation analytically and test the reduced equation against \(\psi_a\) in the \(L^2\)-orthonormal basis. The Schur matrix vanishes at \((0,0)\); its differentiated entries are precisely the form pairings on the kernel since the cross blocks vanish there. Its \(\rho\) derivative is \(-I\) from the mass and its \(\tau_i\) derivatives are \(C_i\). Thus it has an analytic expression
\[
               D(\tau,\rho)=-\rho\,B(\tau,\rho)
                         +\sum_{i=1}^p\tau_i A_i(\tau,\rho),
        \qquad B(0,0)=I,\quad A_i(0,0)=C_i .
\]
Taylor expansion, or integration of the first derivatives along the radial segment in parameter space, gives the exact factorization. If \(b_R\) is the coordinate vector of the projected \(R\)-valued field, then \(D b_R=0\) and its constant term is \(b\). Among the columns \(-B b_R,A_1 b_R,\ldots,A_p b_R\) some \((p+1)\)-row square minor has nonzero constant determinant by (3) and the bump choice. It is invertible over \(R\). The equation forces \(\rho=\tau_1=\cdots=\tau_p=0\) in every truncated quotient. Krull intersection gives \(\rho,\tau_i\in J\). At these coordinates zero the observed rows are exactly the original angular rows. Subtracting that restriction puts their difference in \((\rho,\tau)\), hence (2). This proof uses a single complex physical solution in the Artinian ring. Its two real phases are needed only at the real base point; no antiholomorphic continuation of a perturbed far field is used.

Each coordinate on the left of (2) has an expression through finitely many actual observations with bounded holomorphic coefficients locally. These yield the linear bound for \(|\tau|+|\kappa-\kappa_*|\) at a base match. At any nonmatching base input in \(I\times S^2\), angular analyticity supplies a receiver in the aperture with a nonzero difference, and continuity gives a neighborhood with positive lower bound. A finite subcover of \(I\times S^2\) proves (1) and its multivariable version. Variation of frequency and direction in the theorem describes its uniform quantifiers; the far field in each comparison is still measured at one frequency and one incident direction.

## Boundary of the conclusion

The common isotropic scaling of both obstacles and the reciprocal rescaling of the frequency give exact covariance, including at any hypothetical match. A local deformation of a single true wall acts on a real eigenspace through its patch conormal, and one true plane already excites two independent real phases. This is the source of the additional observable shape coordinates in (2). The theorem excludes persistence under these local changes and gives a first-order discrepancy. It does not decide whether the starting undeformed pair with equality exists.

