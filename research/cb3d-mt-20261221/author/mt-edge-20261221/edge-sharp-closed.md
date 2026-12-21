# Closed analytic seams and formal heat data with no input regularity assumption

This theorem extends the obstruction of **edge-sharp-arc.md** to a *formal* prescription only at one point, allowing arbitrary smooth changes flat there subject to (A2). The supporting point can be different from the point of prescription. The proof uses **edge-sharp-sparse.md**, §§2–4 and (A7), but no sparse row, no analytic regularity of the unknown Fourier inputs and no noncompact seam. The fact about equality for finite differential expressions is included below for convenience. The direct one-curve result in **edge-sharp-arc.md** needs even fewer hypotheses when the actual profile is specified.

## 1. Geometry and theorem

Let $\Gamma$ be an analytic simple closed curve of period $\ell$ in the mirror plane, with arclength $S$ and outward in-plane normal $N(S)$. At the complete seam of $A,MA$ assume the orthogonal chart
$$
     X(A,U,S)=\Gamma(S)+[(U-A)e_x+(U+A)N(S)]/\sqrt2,\qquad
                  \partial A:\quad A=H(U,S)
$$
with $H(0,S)=H_U(0,S)=0$. Its $U>0$ side close to the seam is exposed and adjacent to the unbounded common fluid. These assumptions include the signs toward the two true fluids as in (A1). Assume the relative boundary of this open exposed face in the compact wall of $A$ is contained in $\Gamma$. In particular it suffices that the only intersection of the two walls be this seam. Keep all the legal smoothness, connectedness, full Dirichlet and single-plane assumptions in §1 of **edge-sharp-arc.md**, with the direction parallel to the mirror.

At **one** point $S=0$ take (A2) with any $\alpha>1$ and suppose that
$$
        \widehat H(U,S)=U^2\sum_{i=1}^N a_i(U)
                           e^{\Theta_i(U,\mathcal D)} b_i(S)       \tag{G1}
$$
as a full two-variable formal jet. The sum is finite. Every $b_i$ is arbitrary formal. There is no assumption of its convergence, periodic extension, analytic continuation or even choice as a function. All $a_i$ and the coefficients of the polynomials $\Theta_i(U,\zeta)$ are real analytic in $U$ near zero and along the entire positive axis. It suffices to extend a little beyond the maximal projection $R_\Sigma$ at the supporting point, defined in **edge-sharp-arc.md**. We allow either of the following classes.

* $\mathcal D=\partial_S$, $\Theta_i=h_i(U)\zeta^2+\tau_i(U)\zeta$, $h_i(0)=\tau_i(0)=0$. The time $h_i$ is strictly positive on the positive axis or is identically zero with $\tau_i=0$.
* $\mathcal D=\partial_S(p(S)\partial_S)+V(S)$ for any real analytic periodic $p>0,V$, and $\Theta_i=h_i(U)\zeta$, $h_i(0)=0$. Again $h_i$ is strictly positive on the positive axis or is zero identically.

The formal action is well defined by expansion at $U=0$. In particular the times need not be quadratic and need not be monotone.

**Theorem.** Such a pair cannot match the actual full far field. The same holds for the analytic change of calibration parameters in §5, which allows a varying local scale and sampling shift. This result includes the complete formal version of (M3) in **../mt-cost-20261221/cost12-symbol.md**: take $h_i(U)=\mu U^2$ for $\mu=1,2$, amplitudes $1,U$, no drift, and arbitrary four formal functions. The true wall need not coincide with (M3) even on a single open generator. In contrast, an actual exact (M3) requires no (A2) and is covered directly by **edge-sharp-arc.md**.

## 2. The actual periodic differential equation

Suppose there were a match. The true exposed $H$ is then analytic on a cylinder $0<U<\epsilon$ at **all** $S$ by the visible zero-wall argument. The whole cylinder is available by the fixed smooth crossing and compactness. We need the following assertion at the formal point: any finite linear differential equation in $U,S$ with analytic coefficients holding for the formal jet holds on an open real subset of the cylinder. We use this assertion also for $T=H/U^2$, by multiplying through by a fixed power of $U$ first.

Indeed §4 of **edge-sharp-sparse.md** gives (A7) independently of its sparse-rank hypothesis. On the sector there the exponential comparison at scale $\rho_l=\delta(2^l\log(e+2^l))^{-1/\alpha}$ holds on a slightly larger sector than needed for the differential equation. Cauchy for any fixed derivatives preserves the comparison, at polynomial loss in $\rho_l^{-1}$. The expression built from the approximating Taylor polynomial has zero coefficients through order $2^l-C$ and polynomial size on a disk of a larger fixed proportional radius by (A5). The geometric tail is thus exponentially small on the desired sector. The half-plane argument of that §4 on $S=\sigma U$ gives the zero identity on an open set, since the sector can have half-angle strictly greater than $\pi/(2\alpha)$. We then use analytic continuation of the **equation** on the exposed cylinder. No assertion of periodicity of a proposed extension of any $b_i$ enters this step.

Reduce the list in (G1) so within each identical polynomial phase $\Theta_i$ the amplitudes $a_i$ are independent over the constants, absorbing linear combinations into the $b_i$. If no terms remain, the actual equality $H=0$ follows from the preceding argument and immediately contradicts the one-curve theorem. Otherwise define
$$
  M_{ri}(U,\zeta)=e^{-\Theta_i(U,\zeta)}
                         \partial_U^r\!\left[a_i(U)e^{\Theta_i(U,\zeta)}\right],
                       \qquad 0\le r\le N .
$$
The entries are polynomials in $\zeta$ with analytic coefficients in $U$. Define the differential operator $L(U,\zeta,\partial_U)$ by the determinant with these $N$ columns and the final column $(1,\partial_U,\ldots,\partial_U^N)^\top$, with all coefficient functions placed **to the left** of the derivatives. Its leading coefficient $q(U,\zeta)$ is the determinant of the first $N$ rows of $M$.

We verify $q\not\equiv0$. Evaluate $a_i(U)e^{\Theta_i(U,\zeta)}$ at $N$ real arguments $U_j$ and expand the determinant by groups of identical phases. The coefficient of each assignment of rows to the groups is the signed product of the amplitude evaluation determinants, nonzero as a germ in the $U_j$ by independence. The exponent polynomials for different assignments are distinct as germs: varying one argument with different groups gives a nonconstant difference since all phases vanish at zero. Choose the $U_j$ to make every coefficient nonzero and every pair of exponents distinct. Their constant coefficients in $\zeta$ are zero. As $\zeta\to+\infty$ the largest real polynomial in the eventual order then gives a nonzero sum. For such a parameter the analytic function columns are independent, so their Wronskian is a nonzero germ. In detail, make the leading Taylor orders distinct by constant column operations and use the nonzero Vandermonde of those orders in the leading Wronskian. Removing the exponentials gives $q\not\equiv0$.

For each $i$ we have the polynomial identity
$$
    e^{-\Theta_i} L(U,\zeta,\partial_U)
                                  [a_i e^{\Theta_i}]=0.           \tag{G2}
$$
Divide $L$ by every constant-coefficient factor $(\zeta-\zeta_0)$ common to all its coefficients as germs in $U$, including multiplicities. This is a finite operation since $q$ is a nonzero polynomial over the analytic germs. Denote the result by $L_0$. It still satisfies (G2), by polynomial cancellation after removing $e^{\Theta_i}$. This division is made **before** applying any equation to wall data. In particular no inverse of $\mathcal D-\zeta_0$ is used.

Since $\mathcal D$ is independent of $U$, (G2) for $L_0$ yields formally, and hence by the transfer above on the whole open cylinder,
$$
                      L_0(U,\mathcal D,\partial_U) T=0 .           \tag{G3}
$$
Initially near zero one may clear all denominators from $T$ by multiplication by $U^{N+2}$. The coefficients of $\mathcal D$ in the variable-coefficient case are analytic and periodic, so the identity propagates in this case too. No Fourier diagonalization of the unknown formal series is asserted.

## 3. Every individual spectral coefficient, including exceptional ones

Use the periodic exponential basis in the first case, with eigenvalues $\zeta_j=2\pi i j/\ell$. In the second use an orthonormal eigenbasis of the self-adjoint operator $\mathcal D$ with real eigenvalues $\zeta_j$ bounded above and tending to $-\infty$. For completeness take $C$ such that $C-\mathcal D\ge1$. Its form norm is equivalent to periodic $H^1$ by uniform ellipticity. The compact embedding into $L^2$ gives the basis by the compact self-adjoint spectral theorem on the form inverse, and the one-dimensional equation gives smoothness by iteration. Min-max comparison with $1-\partial_S^2$ gives $C-\zeta_j\asymp1+j^2$ in increasing shifted eigenvalue order with multiplicity. The normalized eigenfunctions $\phi_j$ satisfy $\|\phi_j\|_\infty\le C_1(1+|j|)$ by the energy bound and the one-dimensional Sobolev inequality. The same polynomial bound suffices for both basis choices.

Let $T_j(U)$ be the actual coefficient of $T$ in this basis. It is analytic on $(0,\epsilon)$ by compactness of the angular circle and the real analytic cylinder, and smooth up to zero by the two vanishing seam values of $H$. Applying (G3) and integrating by parts in the periodic variable gives
$$
              L_0(U,\zeta_j,\partial_U) T_j=0.                   \tag{G4}
$$
For all but finitely many spectral indices, $q(U,\zeta_j)$ is not identically zero and no removed factor vanishes there. In fact the exceptional set is contained in the zeros of a nonzero polynomial coefficient of a Taylor power of $q$ and the finite list of removed factors. For an ordinary index, the $N$ functions
$$
                       a_i(U)e^{\Theta_i(U,\zeta_j)}              \tag{G5}
$$
have nonzero Wronskian on some interval of small positive $U$ and constitute a basis for (G4) there. Analyticity extends the linear-combination identity for $T_j$ throughout $(0,\epsilon)$, even through zeros of that Wronskian.

Here is the argument at an exceptional parameter $\zeta_*$. Start with the columns (G5) depending holomorphically on $\zeta$ near $\zeta_*$. They solve $L_0$ for all $\zeta$. If dependent as functions of $U$ at $\zeta_*$, make constant invertible column operations so that one column vanishes identically in $U$ there, then divide this column by $\zeta-\zeta_*$. It remains holomorphic and still solves $L_0$ by continuity. The division is valid on the whole positive interval of continuation because the zero at that parameter first holds as an analytic germ and continues along the interval. The procedure stops after finitely many steps: choose an evaluation determinant at $N$ fixed small $U$ points nonzero as an analytic function of $\zeta$, as in §2. Its finite vanishing order decreases by one per division and is unchanged by the constant invertible operations. The resulting $N$ specialized columns are independent and solve (G4) at $\zeta_*$. The specialized operator is not identically zero, by removal of common factors. Its order must be exactly $N$, since a nonzero equation of lower order on a regular interval cannot have $N$ independent analytic solutions. Those columns therefore span the solution space on a small regular interval. This proves that $T_j$ continues analytically to all positive $U$ also for exceptional modes, as a constant combination of these columns. Only finitely many such indices occur.

## 4. Summation up to the supporting curve

Write $T_j=\sum c_{ij} a_i e^{\Theta_i(U,\zeta_j)}$ for the ordinary indices. The $c_{ij}$ decay faster than every power of $|j|$. To see this, there exists one fixed list of $N$ derivative orders $m_l$ whose matrix
$$
      [\partial_U^{m_l}(a_i e^{\Theta_i})(0,\zeta)]_{l,i=1}^N
$$
has determinant a nonzero polynomial in $\zeta$. The entries are polynomial since $\Theta_i(0,\zeta)=0$. A finite list of orders with nonzero determinant exists by independence of the analytic columns at one parameter. For all sufficiently large indices its inverse costs at most a fixed polynomial in $|j|$ by the cofactor formula. The data $\partial_U^{m_l}T_j(0)$ are coefficients of smooth periodic functions, rapidly decreasing by repeated integration by parts, or by powers of $C-\mathcal D$ in the self-adjoint case. These identities follow by differentiating the ordinary-mode representation at zero, justified by smoothness of the actual coefficient and analyticity of the finite sum there. This proves rapid decrease without requiring analytic initial data. Finitely many ordinary indices missed by this fixed evaluation determinant have already been treated individually by (G5).

Consequently for every fixed real $S$ the series
$$
                 H_*(U,S)= U^2\sum_j T_j(U)\phi_j(S)              \tag{G6}
$$
with the continued coefficients is real analytic in positive $U$ along the required interval. Indeed at each compact positive $U$ interval take a small complex neighborhood where the finitely many nonzero times have real parts bounded below by positive constants. The factors in the first case are bounded by $C\exp(-c j^2+C|j|)$, and in the second by $C\exp(-c j^2)$. Zero-time terms have no drift and are handled by the rapid decrease alone. All series converge normally there. Reality holds by agreement on the initial positive interval and analytic continuation. There the sum equals the actual graph since it has exactly its full periodic coefficients and is continuous in $S$.

Take a supporting point on the original complete seam, with outward in-plane normal. Formula (G6) gives the required continuation in (S3) of **edge-sharp-arc.md**, §2. That physical theorem proves the contradiction. This does not require that the actual geometric normal chart be injective or even immersive beyond the starting neighborhood. The point of prescription and the supporting point need not be the same.

## 5. Analytic local scales, coordinates and the scope of the argument

The proof admits the following change of calibration variables. On a neighborhood of $U=0$ let $(v,s)=(v(U,S),s(U,S))$ be an analytic diffeomorphism of the periodic strip near the circle, taking its central circle to its central circle with $v_U(0,S)>0$. The new angular period may be different. For the following conclusion it is sufficient to take $s=\sigma(S)$ independent of $U$, with $\sigma$ an analytic circle diffeomorphism. Allow the height conversion
$$
              H(U,S)=H_0(U,S)+U^2 b(U,S)\,T(v,s)                \tag{G7}
$$
as definition of $T$ near the circle, with $b$ analytic nonzero, $H_0$ analytic and of order at least two in $U$. Prescribe (G1) formally to $T$ without its prefactor in the new variables, again only at one point. For this version assume $H_0,b,v$ at a chosen supporting $S_*$ continue real analytically as functions of positive $U$, with $v(U,S_*)>0$ on the required interval and the profile coefficients in (G1) continuing through the range of that positive scale. One may for instance take $v=U\sqrt{\mu(S)}$ with arbitrary positive analytic periodic $\mu$, allowing the times in (M3) to vary together along the seam in the scaled coordinate.

The formal differential equation transferred in §2 is now written in the true $(U,S)$ coordinates by the chain rule. Its coefficients remain analytic, up to finite poles at $U=0$ due to (G7), and the formal vanishing is unchanged. The analytic chart inverse is only needed near that circle. Thus (G3) holds on a small positive cylinder in $(v,s)$. The rest of the proof through (G6) applies there unchanged. Evaluating at the fixed $s=\sigma(S_*)$ and inserting the continued (G7) gives the same contradiction. The coefficients multiplying $T$ are part of the assumed formal prescription and are not arbitrary post-hoc choices made from an unknown actual graph.

For completeness one can also use $s=s(U,S)$ depending analytically on $U$ if it continues along the chosen supporting curve, provided the analytic continuation of (G6) can be evaluated there. This is automatic in the Fourier version with strictly positive times: the extra cost near complex $s$ is at most $e^{C|j|}$ on compact sets. For the variable-coefficient version, each normalized eigenfunction extends over a small complex neighborhood of every real $s_0$ with bound $C_{s_0} e^{C_{s_0}(1+|j|)}$, uniformly near $s_0$. Indeed write the analytic second-order equation as a first-order system for $(\phi_j,\phi_j'/(1+|j|))$. Its coefficient matrix costs $O(1+|j|)$ in a fixed small complex disk by ellipticity, analyticity and $|\zeta_j|\le C(1+j^2)$. Real initial data cost at most a polynomial in $j$ by energy, the equation and the one-dimensional Sobolev inequality. The integral equation on straight complex segments gives the bound by Gronwall. The strictly positive times absorb this exponential cost. If zero-time terms occur, it suffices instead to keep $s$ independent of $U$ as above.

These conclusions allow nonanalytic, even merely formal, input profiles $b_i$. They use the common one-dimensional differential generator independent of $U$, the analytic calibration coefficients in $U$, the actual smooth complete periodic crossing, and the support hypothesis on the exposed component. They do not assert the formal version for arbitrary unrelated time functions of both variables, arbitrary Fourier cutoffs, a finite Taylor approximation or a general $C^\infty$ flat change without a rate. For an exact positive-axis wall formula the direct obstruction of **edge-sharp-arc.md** is considerably more general. Neither result determines the full three-dimensional CB problem.
