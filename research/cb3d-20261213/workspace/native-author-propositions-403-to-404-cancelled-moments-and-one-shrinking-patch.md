# Proposition 403. All homogeneous tests at a critical pressure point, with an arbitrary number of cancelled moments

## statement

Let \(P,R\) be nonzero real homogeneous polynomials on \(\mathbb R^2\) of degrees \(m\ge2,\ j\ge1\), respectively. For every nonnegative integer \(M\) the form
\[
 {\cal B}_{P,R}(f)=\iint_{\mathbb R^2\times\mathbb R^2}
      f(x)f(y)\frac{(P(x)-P(y))(R(x)-R(y))}{|x-y|^3}\,dx\,dy
\]
has both infinite indices on real \(C^\infty_c(\mathbb R^2\setminus\{0\})\) with moments through degree \(M\) zero. For fixed \(P,j,M\) at most \(2(j+1)(j+2)\) tests in this space suffice to give both strict signs for **every** nonzero \(R\) of degree \(j\), with a uniform strict margin on its unit coefficient sphere.

## proof

For a cutoff in a regular patch the form is a positive constant times the mixed double difference of the flat multiplier \(|D|\) with kernel multiplied by
\(-(P(x)-P(y))(R(x)-R(y))\), by the Poisson calculation in Proposition 402. If the gradients are independent anywhere, the principal form on oscillatory tests has both signs by the transverse derivative calculation in Proposition 400. This gives arbitrarily many independent directions of each sign on disjoint disks. Moment conditions of any fixed finite codimension preserve this conclusion.

Otherwise take a nonzero regular level of \(P\) on which \(R\ne0\). On each connected component \(R\) is constant by the gradient condition and \(\nabla P\ne0\) by homogeneity. Along dilation rays in a band of a compact segment of this component,
\[
                         R=c|P|^{j/m}
\]
with nonzero \(c\). This follows by meeting the level by a positive dilation. If \(P\) is not a power of a linear form up to a factor, one can choose such a component with nonzero curvature somewhere. In fact a straight open segment at nonzero level makes \(P\) constant on its full affine line by polynomiality, and the line cannot contain zero. Dilating the line determines \(P\) as a power of a linear form on an open half-plane. Take the level through a point with \(P R\ne0\) to avoid an identically zero second factor.

The full component is a closed embedded one-manifold in the plane, complete in arclength. It is either a circle or parametrized by the whole real line. On it a smooth compactly supported \(w\) can satisfy
\[
           \int \big(|w'|^2-\kappa_3^2 w^2/4\big)\,ds<0 .
\]
Use one on the circle or one on a curved segment with ramps of length tending to infinity on the two ends. Formula (400.2) for the flat harmonic Poisson operator with phase \(P\), multiplier \(R\), applies to the mixed difference as well. Explicitly in that proof replace \((b(x)-b(y))\sin(t(y)-t(x))\) by \((R(x)-R(y))(P(y)-P(x))\), which has the identical quadratic Taylor term. The collar computation is local with \(S=0,\ k=0\), or follows by the flat Fourier multiplier itself. The test with amplitude \(|\nabla P|w\) cut off across the band has sign opposite to the leading transverse sign, since \(dR/dP\) is nonzero and of constant sign there. Disjoint subbands give both indices infinite as in Proposition 400. Imposing the moments again loses only finite codimension.

In the remaining case \(P\) is a multiple of \(s^m\) in orthonormal coordinates and parallelism gives \(R\) a multiple of \(s^j\). Use the rectangular tests of (402.1), taking the approximations to the point at zero slightly displaced so that their supports avoid \(s=0\). The strict signs persist. This proves the first assertion.

For the count, the vectors of values on a basis of degree \(j\) form a subset of \(\mathbb R^{j+1}\) whose convex hull contains zero in its interior. Otherwise weak separation contradicts the two signs, using that the interior of a full-dimensional convex set equals the interior of its closure. Express small positive and negative multiples of the \(j+1\) coordinate vectors as convex combinations of at most \(j+2\) vectors each (eliminate affine dependencies). This proves the asserted bound independently of \(M\).

# Proposition 404. The exact cone of scaled full-field changes from one shrinking patch of a smooth hard wall

## statement

Let \(A\) be any admissible body, at exactly the prescribed \(k,d\), and suppose at one point \(o\in\partial A=\Sigma\) its pressure \(q=\partial_\nu U_A\) is nonzero and its phase has a critical point. No nondegeneracy is imposed. Write \(F=F_A\). For smooth complex \(g\) on the whole wall let \(w_g\) be outgoing in \(G_A\) with Dirichlet value \(g\), and \(Y_g\) its FF4. Whenever
\[
                     \Im\int_\Sigma \bar q g\,dS=0,                 \tag{404.1}
\]
there are actual admissible bodies \(A_i\) obtained by real smooth normal graphs tending to zero in \(C^\infty\), supported inside neighborhoods shrinking to \(o\), and \(\tau_i\downarrow0\), with
\[
 \frac{U_{A_i}-U_A}{\tau_i}\ \longrightarrow\ w_g
                        \quad\text{in } C^\infty_{\rm loc}(G_A),\qquad
 \frac{F_{A_i}-F}{\tau_i}\ \longrightarrow\ Y_g
                        \quad\text{in } C^\infty(S^2).              \tag{404.2}
\]
If only the full angular limit is prescribed, the set of possible smooth limits is exactly
\[
 \left\{Y:\ \Im\left(-Y(d)+\frac{ik}{8\pi^2}
                     \int_{S^2}\bar F Y\right)=0\right\}.            \tag{404.3}
\]
This result concerns genuine single-sequence graph displacements, without an auxiliary obstacle, a change in topology, or a superposition of measured experiments. It is a tangent statement. Neither convergence on a moving boundary after scaling nor a fixed positive scale of agreement follows.

## proof

**Observation operator.** Work first in a fixed small patch containing \(o\) where \(q=|q|e^{it}\ne0\). Write \({\cal P}g\) for the observation of \(w_g\) in a fixed real normed space \(X\) consisting of a \(C^s\) norm of its far field and, optionally, \(C^s\) observations of the field on a compact smooth subdomain of \(G_A\) a positive distance from the wall. Use the sum norm on these output spaces. We allow the angular-only choice throughout. For any real bounded functional \(\ell\) on \(X\), there is a smooth function \(z_\ell\) on \(\Sigma\) with
\[
                    \ell({\cal P}g)=\Re\int_\Sigma z_\ell g\,dS.
\]
It is the conormal of a solution vanishing on the wall in a connected exterior collar, with all wall seminorms bounded uniformly on the dual unit ball. Indeed use the complex-linear part \(\ell(\cdot)-i\ell(i\,\cdot)\) on the angular total-field kernel \(U_A(x;-\theta)\) and on the outgoing exterior Green kernel \(G_A^+(x,y)\) with receiver \(y\) in the observation subdomain. Apply the functional to these kernels in the observation variables. The normal derivatives in \(x\) represent the two observations by the Dirichlet Green formula. Smoothness and the bounds follow by separation, or by subtracting the free kernel and solving the fixed boundary problem for its smooth trace. Bounded weak-star convergence of the functionals implies \(C^\infty\) convergence of the wall functions by compactness and pointwise convergence.

If \(z_\ell=i b_0\bar q\) on an open patch for a real constant \(b_0\), the collar solution is \(i b_0\bar U_A\) throughout the collar by Cauchy uniqueness. Thus \(\ell({\cal P}g)=0\) for (404.1). In the angular-only case the same equality determines the functional, by the injectivity argument of Proposition 367. In detail, the entire part is its complex-linear action on \(e^{-ik\theta\cdot x}\), so the adjoint field determines the functional by uniqueness for entire outgoing solutions and Fourier injectivity. The complex functional \(Y\mapsto Y(d)-ik\int\bar F Y/(8\pi^2)\) corresponds to \(\bar U_A\): subtract its entire wave from \(\bar U_A\) and the difference is the outgoing layer with conjugate pressure, by the sine kernel. Thus such an \(\ell\) kills every \(Y\) satisfying (404.3). Conversely (404.3) is necessary for any angular limit by subtracting the two optical identities \(\Im F(d)=k\int |F|^2/(16\pi^2)\) and dividing by the scale. The same calculation with the complex functional at \(Y_g\) gives (404.1).

Let \(Y_*\) stand for the target in either choice of \(X\). In particular every constant-multiplier functional just identified kills \(Y_*\). For graph displacement \(h\) let \({\cal S}(h)\) be the change of observations for the actual prescribed plane. As in Proposition 400,
\[
 \begin{split}
 {\cal S}(h)&=Lh+Q(h)+O(\|h\|_{C^a}^3),\\
 Lh&={\cal P}(-h q),\qquad
 Q(h)={\cal P}\left(h\Lambda(hq)+\tfrac12 H h^2 q\right).           \tag{404.4}
 \end{split}
\]
Take \(a\) a sufficiently large fixed integer, increasing it freely to control any fixed number of shape derivatives in space. The estimate is uniform on a small \(C^a\) ball for these fixed observations. For example extend the displacement with a collar cutoff vanishing near those observations and outside a truncation sphere. The transformed uniformly elliptic form and its inverse depend analytically in operator norm near identity by the Taylor series of the metric and the inverse Neumann series. Away from the support of the transformation ordinary local estimates and the fixed outer representation control the stated observation norms. This gives the bounded third remainder. The differentiated traces in Proposition 400 give the two displayed coefficients.

**Order bound on possible separating functionals.** Fix any desired error \(\delta>0\). Consider \(\|\ell\|\le1,\ \ell(Y_*)\ge\delta\) with \(\Re(q z_\ell)=0\) on the patch. For these functionals the real function
\[
                     b_\ell=\Im(z_\ell/\bar q)
\]
has a nonzero derivative of positive order at \(o\), of order at most some common \(J\ge1\). In fact a constant Taylor series would give a flat conormal for the collar solution minus \(i b_\ell(o)\bar U_A\), impossible by Proposition 401 and the preceding annihilation property. If orders were unbounded, compactness would give just such a limit. Here and below one may take weak-star subsequences because the fixed finite-\(s\) observation space is separable. If the indicated family is empty use \(J=1\). Also \(t-t(o)\) has finite first order \(m\ge2\) by the physical quadrature argument of Proposition 402. Let its leading homogeneous polynomial in a smooth orthonormal chart centered at \(o\) be \(P\).

**Choice of packets.** Use \(1+J(J-1)/2\) ordered blocks of exponents inside \([1,2]\). Inside each block reserve \(2(j+1)(j+2)\) distinct exponents for each \(1\le j\le J\), with all exponents globally distinct, forming disjoint closed block intervals in the given order. Denote by \(\eta>0\) their minimum spacing. These choices precede the choice of the moment count \(M\). For each degree \(j\) take the finite list of tests of Proposition 403 with that moment count, repeating the same list in each block. Give each occurrence \(i\) its own reserved exponent \(\lambda_i\). Unused slots may be omitted. For a large integer \(N\), put
\[
        \epsilon_i=N^{-\lambda_i},\qquad
        h_i(x)=\epsilon_i^{-2} f_i(x/\epsilon_i)/|q(x)|.
\]
These functions are supported on mutually disjoint shrinking annuli in the patch for large \(N\), since the profiles avoid the origin. Throughout, all constants may depend on the fixed lists. We specify exactly how large \(M\) must be below.

**Convex approximation.** Put \(B_0> (a+3)(2m+2J+20)\) fixed. For all sufficiently large \(N\), the set
\[
   L\psi+\sum_i u_i Q(h_i),\qquad
   \|\psi\|_{C^a}\le N^{B_0},\quad u_i\ge0,\quad
   \sum_i u_i\le N^{B_0},                                         \tag{404.5}
\]
with \(\psi\) smooth real supported in the patch, has distance at most \(2\delta\) from \(Y_*\). Suppose not along a sequence. Real separation from the ball gives functionals \(\ell_N\) of norm one with \(\ell_N(Y_*)\ge\delta\) and
\[
  \sup_{\|\psi\|_{C^a}\le1}|\ell_N(L\psi)|\le C_* N^{-B_0},
       \qquad \ell_N(Q(h_i))\le C_* N^{-B_0}                       \tag{404.6}
\]
for the same support condition and fixed \(C_*\). Pass to a weak-star limit. It belongs to the family defining \(J\). Write \(z_{\ell_N}/\bar q=d_N+i b_N\) on the patch. On a smaller patch,
\[
                    \|d_N\|_\infty=O(N^{-B_0/(a+3)}).
\]
Indeed test the first inequality with a bump of integral one and radius \(N^{-B_0/(a+3)}\) after dividing by \(|q|^2\) and the area factor, using the bounded first derivatives. The limit has \(d=0\) on the full open patch by fixed tests.

Let \(R_{j,N}\) denote the homogeneous Taylor part of degree \(j\) of \(b_N-b_N(o)\) at the origin, \(r_{j,N}\) its coefficient norm. Some \(r_{j,N}\) stays bounded below by a positive number and all derivatives are uniformly bounded. After taking a subsequence the logarithms \(\log_N r_{j,N}\) have limits \(\alpha_j\in[-\infty,0]\) with \(\log_N0=-\infty\). Among the affine functions
\[
                         \alpha_j-j\lambda
\]
with finite intercepts there are at most \(J(J-1)/2\) pairwise intersection locations. Thus on one entire block a unique index \(j\) dominates. For every packet exponent there, the normalized difference
\[
   \frac{ b_N(\epsilon_i x)-b_N(o)}
                  {\epsilon_i^j r_{j,N}}
          \ \longrightarrow\ R(x)
\]
in \(C^1\) on fixed compact sets after a further subsequence, with the **same** unit homogeneous polynomial \(R\) for the entire block. This follows by Taylor expansion through degree \(J\). The strict dominance makes the other coefficients negligible and \(\epsilon_i^j r_{j,N}\ge c\epsilon_i^J\) controls the remainder.

**Sign contradiction.** For the packets in that block,
\[
     \frac{\ell_N(Q(h_i))}
                 {\epsilon_i^{m-3}\epsilon_i^j r_{j,N}}
          \ \longrightarrow\ \frac1{4\pi}{\cal B}_{P,R}(f_i).       \tag{404.7}
\]
Indeed the real component \(d_N\) contributes at most
\(C\|d_N\|_\infty\epsilon_i^{-3}\) by the \(H^1\)-to-\(L^2\) normal operator estimate and scaling. This is negligible by the choice of \(B_0\). The mean curvature term paired with the imaginary component vanishes. The smooth imaginary kernel of \(\Lambda\) gives \(O(\epsilon_i^{M+1})\) by the moments and the uniform smooth bounds. For the real kernel, symmetrizing as in Proposition 400 gives half the form there with \(c=|q| h_i\). The kernel expansion in Proposition 402 and the normalized \(C^1\) limits of the two increments give (404.7), by integrable inverse-distance domination in two dimensions. We take \(M>m+J+4\). One of the chosen profiles for \(j\) has strictly positive limit. Since the denominator is at least \(c\epsilon_i^{m+J-3}\), this contradicts (404.6). This proves the approximation assertion without assuming the first derivative has dense range.

**One genuine graph.** Here are estimates for realizing the sum in (404.5). In \(X\),
\[
  \|L h_i\|\le C N^{-M-1},\qquad
  \|Q(h_i+h_j)-Q(h_i)-Q(h_j)\|
                  \le C N^{6-\eta(M+1)}\quad(i\ne j).
\]
The first follows by the smooth observation kernel. For the second, use the separated supports, writing \(\epsilon\ll\epsilon'\) for the two radii. Off the diagonal a derivative of order \(p\) of the normal operator kernel costs at most \(C_p(\epsilon')^{-3-p}\) there, by the same Fourier estimates as in Proposition 402, including derivatives on either side. Expand the integrand after removing the two scaled profiles in the smaller variable to order \(M\). The moments give the bound \(C(\epsilon')^{-3}(\epsilon/\epsilon')^{M+1}\) for both mixed terms. The constants are uniform in the observation norm by separation. The local product of the two speeds is zero.

Set \(C_0=B_0+2(a+2)+2,\ D_0>6 C_0+6,\ \tau=N^{-D_0}\). Choose \(M\) above also to satisfy
\[
              M>D_0+B_0+10,\qquad \eta(M+1)> B_0+10 .
\]
This is consistent because the number and spacing of exponent slots were independent of \(M\). With a choice in (404.5) within \(3\delta\), use
\[
               h=\sqrt\tau\sum_i\sqrt{u_i}\,h_i+\tau\psi .
\]
Both the sum before its prefactor and \(\psi\) have \(C^a\) norm at most \(O(N^{C_0})\). The scaled linear packet errors are bounded by \(O(N^{D_0/2+B_0/2-M-1})\), and the mixed packet errors by \(O(N^{B_0+6-\eta(M+1)})\). Cross terms with \(\psi\) and the Taylor remainder after dividing by \(\tau\) are \(O(N^{-D_0/2+3C_0})\) or smaller. Thus
\[
                       \|{\cal S}(h)/\tau-Y_*\|\le3\delta+o(1)
\]
with \(\|h\|_{C^a}\to0\). In particular the approximation used a single real graph in the original Dirichlet problem. Taking successively shrinking patches, increasing observation and shape orders, exhausting the own exterior in the paired observation case, and letting \(\delta\downarrow0\) gives (404.2) and (404.3) by a diagonal choice with decreasing scales. Small normal graphs are realized by a compactly supported collar diffeomorphism, so all original material, wall and own exterior requirements are maintained.

The bounded order \(J\), the profiles, and the required size of \(N\) depend on the chosen observation norm, the error, the target and the patch. The proof does not claim estimates uniform in these choices.
