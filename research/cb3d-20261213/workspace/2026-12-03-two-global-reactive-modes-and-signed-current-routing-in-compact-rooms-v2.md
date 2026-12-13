# Two global reactive modes reproduce a complete pure-plane collar, and independent small rooms cannot

## Statement

Fix a bounded nonempty path-connected original real-analytic sound-soft solid with connected compact embedded one-sided smooth complete boundary and connected full exterior, denoted \(D\), \(k>0\), \(d\in S^2\), the unit incident \(p=e^{ikd\cdot x}\) and its physical total \(U_D\). For every sufficiently small *fixed* \(t>0\), let \(\Sigma=\partial H\) be the inner parallel surface at normal depth \(t\), and let \(u\) be the analytic continuation of \(U_D\) to the closed collar between \(\Sigma\) and \(\Gamma=\partial D\). Orient \(\nu\) on \(\Sigma\) out of \(H\). Define
\[
   f=u|_\Sigma,\qquad g=\partial_\nu u|_\Sigma,\qquad
   j=\Im(\bar f g),\qquad
   F=(\Re f,\Im f),\quad G=(\Re g,\Im g).
\]
Here \(F,G:\mathbb R^2\to L^2(\Sigma;\mathbb R)\) have the displayed real columns. Area measure is understood.

1. \(M=F^*G=G^*F\) is strictly negative definite, and
\[
                         N=GM^{-1}G^*                                      \tag{1}
\]
is a bounded real symmetric negative semidefinite operator of rank exactly two satisfying \(NF=G\). Rank two is minimal. Imposing the nonlocal boundary condition \(\partial_\nu u=Nu\) on the strictly smaller \(H\) gives **exactly** the entire original sound-soft \(D\) far field for the same coefficient-one plane at this \(k\). The exterior is still homogeneous free space and obeys full Sommerfeld radiation. Two real conservative oscillators with positive mass and stiffness and globally distributed couplings realize (1) at this frequency.
2. The physical function \(j\) has both signs on nonempty open patches of \(\Sigma\), for every sufficiently small \(t>0\). Partition \(\Sigma\) measurably into finitely many cells \(E_i\) of positive area. Give each cell **any** bounded real selfadjoint operator on \(L^2(E_i;\mathbb R)\), acting by complexification on its prescribed input. This includes arbitrarily many mutually coupled reactive modes inside one cell. If different cells act independently, the exact smallest overall squared conormal residual at the true trace \(f\) is
\[
       \inf_{\{N_i=N_i^*\text{ real}\}}
          \left\|g-\bigoplus_iN_i(f|_{E_i})\right\|_{L^2(\Sigma)}^2
        =\sum_i\frac{(\int_{E_i}j)^2}{\int_{E_i}|f|^2}.                  \tag{2}
\]
As the maximal diameter tends to zero this converges, even through nonnested partitions, to \(\int_\Sigma j^2/|f|^2>0\), with zero value assigned where \(f=0\). A positive-area cell lying in a single strict sign region is impossible in an exact independently reactive realization. This statement remains an obstruction for lossless resonant boundary *relations* that are not operators: their realized pair still has zero net current on each cell.
3. In an actual hard-cavity design each closed fluid compartment must balance the total prescribed current on its mouths. More generally, suppose a piecewise smooth volume of the true inner fluid has boundary consisting of calibrated mouth pieces, sound-soft walls, and cross-sections of disjoint straight sound-soft connecting tubes. For a tube of length \(l\), connected cross-section \(S\) and \(\kappa_*=\sqrt{\lambda_1^D(S)-k^2}>0\), write \(Q\) for its signed through-current. All real and imaginary chamber modes and all transverse tube modes are allowed. The full pressure obeys
\[
       \|u\|_{L^2(S\times(0,l))}^2
           \ge c(\kappa_*,l)|Q|,\qquad
       c(\kappa,l)=\frac{\sqrt{\sinh^2(\kappa l)-(\kappa l)^2}}{\kappa^2}. \tag{3}
\]
Thus a nonzero net mouth current \(b\) requires total tube mass at least \(\min_e c(\kappa_{*,e},l_e)|b|\) on any such cut. For a fixed-length cut of sub-cutoff tubes of radius \(O(\epsilon)\) shrinking to zero this lower bound grows exponentially in \(1/\epsilon\). If the inner bodies belong to a smoothly compact family with uniformly bounded pure-plane pressure on the housing, such a cut cannot carry a fixed nonzero imbalance. Independent blind rooms have zero imbalance regardless of their internal amplification. On a mouth where the continued collar is identified with the true field, its measured density is the \(j\) above, with the chosen orientation. The geometry must supply the asserted fluid boundary decomposition for a cut test.
4. Suppose an actual hard inner body \(C\Subset H\) gives the same complete plane column as \(D\). On \(V=H\setminus\bar C\) let \(n_{\rm mix}\) count eigenvalues strictly below \(k^2\) for Dirichlet at \(\partial C\), Neumann at \(\Sigma\), and \(n_{\rm Dir}\) the analogous count for Dirichlet at both. Necessarily
\[
                                n_{\rm mix}\ge n_{\rm Dir}+2.              \tag{4}
\]
The opposite-sign currents and negative two-phase form are calculated from the original outer field alone. Neither (1) nor the oscillator realization constructs a hard \(C\). A hard \(C\) must reproduce both complete Cauchy traces, and (2)–(4) constrain attempts to do so by multiple resonant rooms.

## Proof

The true Dirichlet solution is analytic up to the compact real-analytic wall by analytic elliptic boundary regularity, and admits a Helmholtz continuation across it by its analytic Cauchy data and the noncharacteristic analytic Cauchy theorem. The local continuations agree on overlaps with the physical exterior and glue on a sufficiently small tubular collar, by taking a finite cover with connected overlapping normal coordinate boxes. Use its material-outward normal on both parallel surfaces.

**The reactive realization.** Write \(q=\partial_{\nu_D}U_D|_\Gamma\), and identify the parallel surface with \(\Gamma\) by the normal map. Then \(f=-tq+O(t^2)\), \(g=q+O(t)\) in each fixed smooth norm, and the area Jacobian is \(1+O(t)\). The real and imaginary parts of \(q\) are independent on \(\Gamma\): vanishing of a fixed real quadrature would give zero Dirichlet and Neumann data on a wall patch, and unique continuation would contradict the nonzero standing-plane quadrature at infinity. Green's identity in the collar with zero outer Dirichlet data gives \(\int_\Sigma\Im(\bar f g)=0\). This is exactly the off-diagonal symmetry \(F^*G=G^*F\). Its leading term is \(-tQ^*Q\), \(Q=(\Re q,\Im q)\) on \(\Gamma\), with error \(O(t^2)\). This proves strict negative definiteness and rank two for both real column maps. Formula (1) is real symmetric and negative semidefinite, and \(NF=G\). The two independent output columns make its rank minimal.

The continued solution in \(G_H\) satisfies this boundary condition and the original incident and radiation conditions. The homogeneous outgoing problem is unique: its flux at \(\Sigma\) is real in the Green pairing by selfadjointness, giving zero far-field norm at infinity and then exterior uniqueness by Rellich. The exhibited solution therefore realizes the asserted column. Diagonalize \(N=-\sum_{a=1}^2\eta_a b_a\otimes b_a\), where \(\eta_a>0\) and the real normalized \(b_a\) are smooth linear combinations of the two columns of \(G\). Use unit oscillator masses, a fixed squared eigenfrequency \(s_0=2k^2\), and \(\beta_a=\sqrt{\eta_a(s_0-k^2)/(s_0k^2)}\). An explicit nonnegative stiffness form of the coupled system is
\[
        \int_{G_H}|\nabla v|^2+
        \sum_{a=1}^2 s_0\big|z_a-\beta_a\langle b_a,v|_\Sigma\rangle\big|^2
\]
on \(H^1(G_H)\oplus\mathbb C^2\), with kinetic norm from \(L^2(G_H)\oplus\mathbb C^2\). The compact-boundary trace functionals are continuous, and the form is closed after addition of the kinetic norm. The natural boundary equation in the convention \(\nu=-n_{G_H}\) is \(\partial_\nu v=-\sum_a s_0\beta_a(z_a-\beta_a\langle b_a,f\rangle)b_a\), and the oscillator equation is \((s_0-k^2)z_a=s_0\beta_a\langle b_a,f\rangle\). Elimination gives (1) exactly. All scalar parameters are real and the stored energy is nonnegative. Each oscillator couples to an integral over its distributed port.

**The signed current really is nonzero.** Choose \(y\in\Gamma\) maximizing \(d\cdot y\) on \(\bar D\). The smooth outward normal there is \(d\), regardless of whether the supporting point is unique. The ray \(y+s d\), \(s>0\), is in the genuine exterior. The real-analytic function
\[
                 h(s)=\Im\big(\overline{U_D(y+sd)}\,\partial_d U_D(y+sd)\big)
\]
tends to \(k\) as \(s\to+\infty\), by the unit plane and the differentiated outgoing estimate. It extends analytically across \(s=0\); hence its zero there is of finite order, and \(h(-t)\ne0\) for every sufficiently small positive \(t\). This is \(j\) at the corresponding point of \(\Sigma\). Its whole-surface integral is zero as above, so both signs occur on open sets.

**The exact cellwise infimum.** For a real selfadjoint response \(h_i=N_i(f|_{E_i})\), symmetry implies \(\int_{E_i}\Im(\bar f h_i)=0\). In the real Hilbert space underlying \(L^2(E_i;\mathbb C)\) this is orthogonality to \(if\). Its squared distance from \(g|_{E_i}\) is the corresponding summand in (2). The denominator is positive. Indeed \(\Re f,\Im f\) are independent globally at small \(t\), and any real combination vanishing on a positive-area subset is identically zero by real analyticity on the connected \(\Sigma\). This also proves independence of the two restrictions on each cell.

Conversely every \(h_i\) satisfying that one real constraint is attainable by some bounded real selfadjoint operator on the cell. Write \(P_i\) for orthogonal projection in the real Hilbert space onto the span of \(\Re f,\Im f\) there. Define \(T\) on that span by their prescribed images \(\Re h_i,\Im h_i\) and extend by zero on its orthogonal complement. The constraint says the real matrix of inner products between the two input and output columns is symmetric, so \(P_iT=T^*P_i\). It follows that \(T+T^*(1-P_i)\) is real selfadjoint and agrees with \(T\) on the input span. Apply this to the orthogonal best approximation of \(g\) and sum the squared cell errors. This proves equality in (2), even with operators of rank at most four per cell.

For the mesh limit use the measure \(d\mu=|f|^2dS\) and the real function \(v=j/|f|^2\) defined \(\mu\)-almost everywhere. It belongs to \(L^2(\mu)\) because \(j^2/|f|^2\le|g|^2\). Formula (2) is the squared \(L^2(\mu)\) norm of the piecewise cell averages of \(v\). These converge in \(L^2(\mu)\) to \(v\) as the mesh tends to zero: approximate by a continuous function on the compact surface, use the contraction of averaging, and use uniform continuity for the continuous approximation. Strict positivity of the limit follows from the open sign sets. For any lossless interior room at real frequency, Green's identity also gives the per-cell constraint for every actual pair of boundary data, even at a Dirichlet eigenfrequency when a Dirichlet-to-Neumann operator is multivalued.

**Routing through physical tubes.** For every true subvolume with the stated boundary, integrate the divergence-free current \(\Im(\bar u\nabla u)\). Actual Dirichlet walls contribute exactly zero. Each closed compartment therefore has zero total mouth current. On a cut with tubes, after orientation the sum of tube currents equals the negative of the prescribed net mouth current. Thus an independent room taking positive power across one mouth must return it through one or more other mouths. In particular a partition exactly serving the collar requires each cell to transport its positive mass \(j_+dS\) to its equal negative mass \(j_-dS\). The sum of these masses times the cell diameters bounds from above the least possible transport cost with surface distance, by coupling the two restrictions inside each cell.

To prove (3) expand in an orthonormal real Dirichlet basis of the transverse Laplacian. On \(-l/2<s<l/2\) the coefficient of a homogeneous fluid solution below all transverse cutoffs is \(a_n\cosh(\kappa_n s)+b_n\sinh(\kappa_n s)\), \(\kappa_n^2=\lambda_n^D(S)-k^2\). Its constant signed current is \(Q_n=\kappa_n\Im(\bar a_n b_n)\). The cross term in its squared volume norm integrates to zero by parity. The coefficients of \(|a_n|^2,|b_n|^2\) in that norm are
\[
      A_n=l/2+\sinh(\kappa_n l)/(2\kappa_n),\qquad
      B_n=-l/2+\sinh(\kappa_n l)/(2\kappa_n).
\]
The arithmetic–geometric mean inequality yields a bound \(2\sqrt{A_n B_n}|Q_n|/\kappa_n=c(\kappa_n,l)|Q_n|\). This coefficient is nondecreasing in \(\kappa_n>0\): the power series of \((\sinh^2 z-z^2)/z^4\) has nonnegative coefficients. Summation and \(\sum_n|Q_n|\ge|\sum_nQ_n|=|Q|\) prove (3). Parseval first on interior tube sections, followed by exhaustion, justifies the expansion for finite-energy solutions. When \(\kappa l\to\infty\) the coefficient is asymptotic to \(e^{\kappa l}/(2\kappa^2)\). For multiple disjoint tubes on a cut sum the norm estimates and use \(\sum_e|Q_e|\ge|b|\). True exterior fields on compact housings are uniformly bounded for smoothly compact inner families, by continuity of the exterior Dirichlet solution, so they cannot supply this mass on shrinking tubes.

**Mixed spectrum.** For an actual \(C\Subset H\) matching \(D\), continuation through the entire free collar identifies its physical traces there with \(f,g\). Write \(u_1,u_2\) for the real and imaginary parts on \(V\). They are in the mixed form domain, vanish on \(\partial C\), and their energy matrix for the form \(\int(\nabla v\cdot\nabla w-k^2 v w)\) is \(F^*G=M\) by Green's identity. It is strictly negative definite. Both are form-orthogonal to every function with zero trace on the entire boundary of \(V\), since they solve the homogeneous Helmholtz equation. Adjoin their two-dimensional span to the negative Dirichlet spectral subspace of \(V\); it is a direct sum by their independent traces on \(\Sigma\). The mixed form is strictly negative on this whole sum, proving (4) by min-max. No exclusion of an interior Dirichlet eigenvalue at \(k^2\) is needed.

A fully open fluid mixing layer connecting both current signs beneath \(\Sigma\) belongs to one cell for (2). The small-cell obstruction does not apply to such a layer. To obtain an original counterpair one must replace (1) on its two designated input functions by the actual interior response of one smooth sound-soft solid; the rank-two realization and the cut obstructions leave that global geometry undetermined.
