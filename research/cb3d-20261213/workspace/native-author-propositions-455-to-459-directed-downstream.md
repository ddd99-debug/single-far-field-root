# Proposition 455. Removing the incident amplitude at the downstream end of a directed interaction

## statement

Let \(1=r_1<r_2<\dots<r_N\) have successive gaps at least one. Write \(w_i=r_i^{-\beta}\), \(1/2<\beta<3/2\), \(\|f\|_w=\|wf\|_{\ell^2}\), and define directed sums
\[
 T_+f(i)=\sum_{j>i}\frac{f_j}{r_j-r_i},\qquad
 T_-f(i)=\sum_{j<i}\frac{f_j}{r_i-r_j},\qquad
 P f(i)=\sum_{j=1}^N\frac{f_j}{r_j}.
\]
The last term is constant in \(i\). Uniformly in \(N\) and all the spacings,
\[
 \left|\Im\sum_i w_i^2\bar f_i (T_+-P)f(i)\right|
 +\left|\Im\sum_i w_i^2\bar f_i T_-f(i)\right|\le C_\beta\|f\|_w^2. \tag{455.1}
\]
Also \(|(T_+-P)f(1)|\le C_\beta\|f\|_w\). A matrix with zero diagonal and entries of magnitude at most \(|r_j-r_i|^{-1-\delta}\), \(\delta>0\), has bounded operator norm on this weighted space when \(\beta<1/2+\delta\).

## proof

Conjugate by \(w\) so that all operator estimates are on ordinary \(\ell^2\). The skew parts of either unweighted directed sum are bounded. In fact the matrix with off-diagonal entries \(1/(r_j-r_i)\) and diagonal zero has bounded norm. To see this compress the principal value convolution by \(1/x\) to the normalized indicators of disjoint intervals of common length \(1/4\) centered at the points. The convolution has bounded norm by Plancherel, since an odd symmetric truncation has Fourier transform bounded by twice the uniform bound for integrals of \(\sin t/t\) on subintervals of the positive axis, by one integration by parts beyond one. The compressed diagonal vanishes, and after removing the common interval-length factor and choosing the sign, off-diagonal errors are \(O(|r_j-r_i|^{-2})\), summable in rows and columns by separation.

For the conjugated \(T_+-P\) and \(T_-\), subtract the corresponding unweighted \(T_+\) and \(T_-\). On \(r_i/2\le r_j\le 2r_i\) the differences are \(O(1/r_i)\) by the mean value theorem, including the contribution from \(P\). This is a bounded matrix by row and column sums. On the two far regions even the unweighted directed sums have bounded norm there, by the Schur test with positive sequence \(r_i^{-1/2}\) and kernel \(C/\max(r_i,r_j)\). For \(r_j>2r_i\) the conjugated forward difference with the constant subtracted has magnitude
\[
 (r_j/r_i)^\beta \frac{r_i}{r_j(r_j-r_i)}
                   \le 2 r_i^{1-\beta} r_j^{\beta-2},
\]
and the reverse sum is zero. For \(r_i>2r_j\) the two conjugated matrices are bounded by \(C r_i^{-\beta}r_j^{\beta-1}\). Both majorants on their indicated regions pass the same weighted Schur test. For the first one the tail sum has power \(\beta-5/2<-1\) and the initial sum power \(1/2-\beta>-1\). For the second they are \(-\beta-1/2<-1\) and \(\beta-3/2>-1\). These estimates follow by unit separation or by counting in dyadic intervals. This proves (455.1). In the first row the forward difference has diagonal entry \(-1\) and entries \(1/(r_j(r_j-1))\) otherwise. After multiplication by \(r_j^\beta\) this row is uniformly square summable.

Finally conjugating the stated error matrix costs at most a constant on \(r_j\le 2r_i\), where separation gives the norm estimate. For \(r_j>2r_i\) the squared Hilbert–Schmidt sum is bounded by
\[
 C\sum_i r_i^{-2\beta}\sum_{r_j>2r_i}r_j^{-2-2\delta+2\beta}
                  \le C'\sum_i r_i^{-1-2\delta}<\infty .
\]
The constants are independent of the number of points. The subtraction of a single constant has changed the long forward sum, whose individual rows need not be bounded in the required weighted dual norm.

# Proposition 456. A true downstream site sees an almost pure plane, in relative error independent of the number of upstream sites

## statement

Keep the one fixed \(k,d,p\). Take sites \(x_i=t_i d+b_i\), \(b_i\perp d\), ordered by decreasing \(t_i\), with axial spacings at least \(L\). Set
\[
 r_i=1+(t_1-t_i)/L,\qquad
 (1+|b_i-b_j|)^2\le \eta L |r_i-r_j|^{1-\delta}\quad(i\ne j),
 \qquad 0<\delta\le1,\quad 0<\eta\le C_0.                       \tag{456.1}
\]
For example in a tube of bounded radius one can take \(\delta=1,\ \eta=C/L\). At each site put one solid \(D_i\) in centered coordinates from any smooth compact family of original solids in \(B_a\). Take the full physical solve on the translated union. Denote the true centered conormal distributions by \(\lambda_i\), their outgoing waves by \(s_i=-\Phi*\lambda_i\), their centered FF4 by \(f_i=-\widehat{\lambda_i}(k\,\cdot)\), and the genuine local incident by
\[
 h_i(y)=e^{ikt_i}p(y)+\sum_{j\ne i}s_j(x_i-x_j+y)
\]
on a fixed receiver \(B_b\), \(b>a\). No a priori bound is imposed on the multiple scattering solution or the finite number \(N\).

For large \(L\) there is a **nonzero** complex number \(A\) such that
\[
 \|h_1-Ap\|_{H^1(B_b)}\le C(\eta/L)|A|,\qquad
 \sum_i r_i^{-2\beta}\|\lambda_i\|_{H^{-1}}^2\le C_\beta |A|^2,
 \quad \tfrac12<\beta<\min(1,\tfrac12+\delta).                     \tag{456.2}
\]
For each such fixed \(\beta\) one can take \(|A|\ge c_\beta/(1+N^{\beta-1/2}/L)\). The estimates allow a very small transmitted amplitude.

If two such arrays with the same centers have identical complex FF4 for the actual \(p\), then their two isolated terminal solids, in centered coordinates, satisfy
\[
             \|F_{D_1}[p]-F_{\widetilde D_1}[p]\|_2
                                  \le C\eta/L.                     \tag{456.3}
\]
In particular an escaping family with distinct limiting terminal solids would already give an exact original match of those limiting solids. No comparison condition is needed on how the other solids vary within the compact family.

## proof

All the layer distributions come from the actual total fields, with conormal pointing into fluid. For an individual isolated body the map from a regular Helmholtz incident on \(B_b\) to the true conormal in ambient \(H^{-1}\), and to the outgoing FF4, is bounded by \(C\|h\|_{H^1(B_b)}\), uniformly on the compact family. Indeed interior estimates bound smooth incident traces on a slightly smaller ball containing the solids. The smooth combined double and single layer equation for the outgoing Dirichlet solution has invertible trace operator, with inverse locally bounded under smooth pullback of the wall by continuity of the weakly singular kernels and the inverse identity. Equivalently one can use a fixed truncated outgoing problem and pull back by diffeomorphisms equal to the identity near the truncation. The pulled-back form on the wall-zero space is continuous in operator norm, with bounded inverse at each limit by exterior uniqueness and Fredholm solvability. A cutoff of \(-h\) near the body lifts the trace. The local \(H^1\) bound gives the ambient conormal estimate by the zero-extension equation. It gives far-field continuity under smooth convergence by the trace representation on a fixed sphere. These arguments apply to local incident germs and return the actual single-site wave \(s_i\), since the contributions of all other sites are regular near \(D_i\) and this particular outgoing layer gives exactly the required Dirichlet data there.

Write \(p_\pm(y)=e^{\pm ikd\cdot y}\) and \(g_i^\pm=e^{\mp ikt_i} f_i(\pm d)\). The true incident has the form
\[
 \begin{split}
 h_i&= e^{ikt_i}a_i p_+ + e^{-ikt_i}c_i p_- + u_i,\\
 a_i&=1+(4\pi L)^{-1}T_+g^+(i),\qquad
 c_i=(4\pi L)^{-1}T_-g^-(i),\\
 \big\|(\|u_i\|_{H^1(B_b)})_i\big\|_w
               &\le C(\eta/L) E,\qquad
 E=\big\|(\|\lambda_i\|_{H^{-1}})_i\big\|_w .                      \tag{456.4}
 \end{split}
\]
To verify the error let \(R=|t_i-t_j|\), \(\sigma=\operatorname{sgn}(t_i-t_j)\) and consider a source point \(z\in B_a\). The distance from \(x_j+z\) to \(x_i+y\) is
\(R+\sigma d\cdot(y-z)+O((1+|b_i-b_j|)^2/R)\).
The same bound for the remainder holds after fixed positive orders of differentiation in \(y,z\) on fixed enlarged balls, by the square root formula and \(R\ge L\). Replacing the outgoing kernel by
\(e^{ikR}e^{ik\sigma d\cdot(y-z)}/(4\pi R)\)
therefore costs at most \(C\eta/(L|r_i-r_j|^{1+\delta})\), also with the derivatives needed to test against the source in \(H^{-1}\) and measure in \(H^1\). The last assertion of Proposition 455 proves (456.4). Also \(\|g^\pm\|_w\le CE\) by uniform support.

On every isolated solid the map from the two plane coefficients to the far field is injective. Otherwise the outgoing wave would vanish by Rellich and a nontrivial sum of the opposite planes would vanish on the whole wall. Its real zeros are contained in discrete parallel planes, impossible for the boundary of a bounded open solid. By smooth compactness this gives a uniform lower bound on the coefficient unit sphere. The local solve estimate and (456.4) consequently yield
\[
 E\le C\left[\left(\sum_i w_i^2\|f_i\|_2^2\right)^{1/2}
                                  +(\eta/L)E\right].               \tag{456.5}
\]

For each site, \(\Phi*\lambda_i=h_i\) on its material. The optical work is exactly
\[
 \Im\langle\overline{\lambda_i},h_i\rangle
                       =\frac{k}{16\pi^2}\|f_i\|_2^2 .
\]
This follows by the symmetric Green kernel as in Proposition 454. For the two plane terms its left side is \(\Im(\overline{a_i}g_i^++\overline{c_i}g_i^-)\). In the weighted sum the error from \(u_i\) costs \(C(\eta/L)E^2\), by testing with cutoffs one on \(B_a\). Set
\[
 \alpha=1+(4\pi L)^{-1}\sum_j g_j^+/r_j .
\]
Write \(a_i=\alpha+(4\pi L)^{-1}(T_+-P)g^+(i)\). Both directed terms in the total imaginary work now cost at most \(CE^2/L\) by (455.1). The constant term costs \(C|\alpha|E\) since \(\sum_i w_i^2\le C_\beta\). Using (456.5) and absorbing the small quadratic terms gives \(E\le C|\alpha|\). In particular \(\alpha\ne0\), for otherwise the defining sum for \(\alpha\) would give one.

At the downstream site \(c_1=0\) and \(|a_1-\alpha|\le CE/L\) by the first-row estimate of Proposition 455. Hence \(A=e^{ikt_1}a_1\) is nonzero and comparable in magnitude to \(\alpha\). This proves (456.2). Finally
\[
 1\le|\alpha|+(C/L) E\left(\sum_j r_j^{2\beta-2}\right)^{1/2}
          \le C|\alpha|(1+N^{\beta-1/2}/L)
\]
by separation and the chosen \(\beta\).

At equal FF4 the total outgoing difference vanishes outside all site balls by Rellich and connectedness there. Each site's outgoing difference is thus equal on its free collar to the negative sum of all other differences, regular throughout that site's ball. Gluing gives an entire outgoing solution and hence zero. Thus each centered \(f_i\) agrees separately and the effective \(h_i\)'s are identical, including the amplitude \(A\) determined by these far fields. The terminal difference of the two isolated response maps kills \(h_1\). Divide by \(A\), use (456.2) and the uniform local estimate to prove (456.3). Continuity gives the limiting assertion.

The assumptions concern a spatially separated auxiliary construction. No claim of an original counterexample follows from the union, which is disconnected for \(N>1\). The argument also does not bound the inverse of a local response for an arbitrary degenerating family.

# Proposition 457. The renormalized work of a continuous pressure on a half-cylinder

## statement

Use \(t=d\cdot x,\ s=d\cdot y,\ p(x)=e^{ikt}\), and a fixed half-cylinder
\[
 {\cal C}=\{t\le0,\ |x-td|\le R\}.
\]
Write \(D(x)=1-t\), and define on compact \(H^{-1}\) distributions in \({\cal C}\)
\[
 {\cal T}\lambda(x)=\int
 \left(D(y)\Phi(x-y)-\frac{p(x)\overline{p(y)}}{4\pi}\right)d\lambda(y),
 \qquad {\cal B}\lambda(x)=D(x)^{-1}{\cal T}\lambda(x)\quad(t<1).
\]
Here integrals with distributions denote distributional application, and the work \(\langle u,v\rangle\) is conjugate linear in its first entry. The map \({\cal T}\) into \(H^1\) on each fixed bounded box has norm bounded independently of the length of the source support. For \({\cal B}\) this holds on boxes with \(t\) bounded strictly below one, and for its transposed conjugate on bounded source boxes when evaluated on \({\cal C}\), in the sense that \(\lambda\mapsto\langle v,{\cal B}\lambda\rangle,\langle\lambda,{\cal B}v\rangle\) are continuous in the global \(H^{-1}\) norm for each fixed compact \(H^{-1}\) distribution \(v\) in \({\cal C}\).

Let \(\lambda_n\) be compactly supported there, bounded and weakly zero in \(H^{-1}(\mathbb R^3)\). Use a smooth partition of unity on \(t\le0\) by intervals centered at \(-j\), \(j=0,1,\ldots\), of bounded radii at most two, and write \(v_{nj}=\chi_j(t)\lambda_n\). Use translates of fixed cutoffs except at the endpoint. Suppose
\[
 \sum_{j\notin J_n}\|v_{nj}\|_{H^{-2}}^2\longrightarrow0,\qquad
 J_n=\{j:\ |j-\ell|\le H\ \text{for some }\ell\in S_n\},
                                                                    \tag{457.1}
\]
where \(H\) is fixed and \(S_n\subset[0,\infty)\) is finite with minimum separation tending to infinity. The empty set and singletons are allowed. Then
\[
 \begin{split}
 \langle\lambda_n,({\cal B}-\Phi*)\lambda_n\rangle&=o(1),\\
 \Im\langle\lambda_n,{\cal B}\lambda_n\rangle
    &=\frac{k}{16\pi^2}\|\widehat{\lambda_n}(k\,\cdot)\|_2^2+o(1).
                                                                    \tag{457.2}
 \end{split}
\]
If (457.1) holds with \(J_n=\varnothing\), then in addition
\[
 \Re\langle\lambda_n,{\cal B}\lambda_n\rangle
                   \ \ge\ \|\lambda_n\|_{H^{-1}}^2-o(1),              \tag{457.3}
\]
using the Bessel norm defined by the inverse of \(1-\Delta\). None of the estimates assumes a bounded number of occupied intervals.

## proof

For \(x\) in a fixed bounded box, as \(s\to-\infty\) the kernel of \({\cal T}\) is \(O(1/(1+|s|))\), also with a derivative in each variable and their mixed derivatives. Indeed the leading term of \(D(y)\Phi(x-y)\) is precisely \(p(x)\overline{p(y)}/(4\pi)\). The fixed transverse radius is used here. This proves the tail bound by square summation. In the reversed pairing the kernel of \({\cal B}\) with \(y\) in a fixed box is \(O(1/(1+|t|))\) at \(t\to-\infty\) with the same derivatives. Inside fixed boxes the potential maps \(H^{-1}\) to local \(H^1\) by the truncated fundamental-solution estimate as in Proposition 253. Smooth cutoffs slightly beyond the cylinder may be used in all these bounds.

Suppress \(n\) and put \(a_j=\|v_j\|_{H^{-1}}\), \(b_j=\|v_j\|_{H^{-2}}\). Then \(\sum a_j^2\le C\) by bounded overlap, by duality against sums of cutoff \(H^1\) tests. Each fixed \(b_j\to0\) by local compactness. The exact kernel difference is
\[
 {\cal B}(x,y)-\Phi(x-y)
      =\frac{(t-s)\Phi(x-y)-e^{ik(t-s)}/(4\pi)}{1-t}.               \tag{457.4}
\]
For \(|i-j|\le 6\) the bilinear norm on the two unit boxes against \(H^{-1}\) inputs is at most \(C/(1+i)\). On any fixed pair this difference is compact into local \(H^1\). Indeed multiplying the singular potential by \(t-s\) is a commutator with a linear coordinate. After localization it gains an extra derivative, as follows either from the resolvent equation for the commutator or by applying \(-\Delta-k^2\) to \((t-s)\Phi\), obtaining a first derivative of \(\Phi\) and no point mass. Hence the near contribution tends to zero by weak convergence on the finitely many initial boxes and the small bound on the rest.

For \(|i-j|>6\) replace \((t-s)\Phi\) by
\(\operatorname{sgn}(t-s)e^{ik|t-s|}/(4\pi)\).
The error in (457.4) with all derivatives through fixed orders is \(O(((1+i)|i-j|)^{-1})\) on the boxes, by the distance expansion. These constants are square summable over the index pairs. Thus the error contributes \(o(1)\), by truncating the matrix in Hilbert–Schmidt norm and using compactness on the finitely many smooth boxes left. The leading difference vanishes if \(j>i\). For \(i>j\) it is
\[
 -\frac{e^{ik(t-s)}+e^{-ik(t-s)}}{4\pi(1-t)} .
\]
Its work is bounded by \(C\sum_{i>j} b_i b_j/(1+i)\), since the factors are smooth with bounded derivatives after extracting \(1/(1+i)\). This matrix is bounded by the Schur test with weights \((1+i)^{-1/2}\). Terms involving the complement of \(J_n\) are negligible by (457.1). On \(J_n\) remove the first \(M\) boxes, which cost \(o(1)\) for fixed \(M\). Above \(M\) the restricted matrix has norm at most \(C_H(M^{-1}+L_n^{-1})\), for \(L_n\) the minimum separation. To see this, a dyadic interval \([r,2r]\), \(r\ge M\), has \(O_H(1+r/L_n)\) indices. Use this count on intervals downwards from \(i\) in the weighted row sum, and upwards from \(j\) in the column sum. The row bound is \(C_H((iM)^{-1/2}+L_n^{-1})\) and the column bound \(C_H(j^{-1}+L_n^{-1})\). This proves the first part of (457.2). The second follows by integrating the plane waves giving \(\Im\Phi\).

Suppose now \(\sum b_j^2\to0\). Subtract the Yukawa kernel \(\Psi=e^{-|x-y|}/(4\pi|x-y|)\) from \(\Phi\). For bounded index differences this kernel difference defines a compact operator from \(H^{-1}\) to local \(H^1\), uniformly up to translation. Indeed on fixed boxes the mixed derivatives with one derivative in each variable are \(O(1+|x-y|^{-1})\) and square integrable, so finite smooth kernel approximations work in the indicated mixed norm. The resulting total near work tends to zero. Explicitly approximate each of finitely many translated kernels with bilinear error at most \(\epsilon a_i a_j\), while the smooth approximants cost \(C_\epsilon b_i b_j\). For distant pairs the Yukawa work is negligible by exponential summability and the smooth kernel estimate. On the remaining outgoing kernel replace \(\Phi\) by
\[
                 \frac{e^{ik|t-s|}}{4\pi|i-j|}.
\]
The error has uniformly summable \(O(|i-j|^{-2})\) bounds on the smooth derivatives used against \(H^{-2}\) in each variable, so costs \(o(1)\). For the real part of the work take the Hermitian part of the kernel, giving \(\cos(k(t-s))/(4\pi|i-j|)\). The two sequences \(\int e^{\pm iks}\,dv_j\) have squared sums tending to zero. The off-diagonal scalar matrix \(1/|i-j|\) has a **uniform lower bound** on \(\ell^2\). Indeed the convolution entries \(r^{|i-j|}/|i-j|\) for \(i\ne j\), diagonal zero, have symbol \(-2\log|1-re^{i\theta}|\ge-2\log 2\) for \(0<r<1\). Pass to the limit on finite sequences. Removal of finitely many diagonals changes the bound by a constant. Applying this lower bound to each modulated sequence proves (457.3) since the Yukawa work is the squared norm. No upper bound on the long real work was used.

# Proposition 458. An escaping pressure cannot be both silent and sustained on the true material

## statement

Continue with the half-cylinder and partition of Proposition 457. Consider original solids \(\Omega_n\) with closure in \({\cal C}\). At axial positions \(-\ell d\), \(\ell\in S_n\), place reference open solids \(K_{n\ell}\) in centered coordinates. Assume \(0\in S_n\), the separations tend to infinity, and the reference solids belong to a fixed smoothly compact family of original solids in \(B_a\). Write \(K_{n0}\to K\) smoothly. Suppose
\[
 \begin{split}
 \overline{\Omega_n}
 &\subset Z_n\ \cup\ \bigcup_{\ell\in S_n}
     \{x:\operatorname{dist}(x+\ell d,\overline{K_{n\ell}})\le\epsilon_n\},\\
 \sup_{\ell\in S_n}|K_{n\ell}\setminus(\Omega_n+\ell d)|&\longrightarrow0,
 \qquad \epsilon_n\longrightarrow0,\\
 \sup_{j\ge0}\operatorname{Cap}_1
   (Z_n\cap\{|t+j|\le 4\})&\longrightarrow0 .                        \tag{458.1}
 \end{split}
\]
Here \(Z_n\) is compact and \(\operatorname{Cap}_1\) is the infimum of squared \(H^1(\mathbb R^3)\) norms of smooth compact cutoffs at least one near the set. There is no bound on the length, total capacity, number of reference solids or topology of the connecting part. Only the local conditions are imposed.

Let \(\lambda_n\) be bounded in \(H^{-1}\), supported in \(\overline{\Omega_n}\), with weak limit \(\lambda\) supported in \(\bar K\). Assume for some scalars \(c_n\)
\[
                 \Phi*(D\lambda_n)=c_n p\quad\text{on }\Omega_n.     \tag{458.2}
\]
If \(\tau_n=\lambda_n-\lambda\) satisfies
\[
                  \langle\tau_n,{\cal B}\tau_n\rangle\to0,
\]
then \(\|\tau_n\|_{H^{-1}}\to0\). In particular a large interior-resonant pressure is not permitted to disappear merely because one observes its radiation on a cap.

## proof

Use \(v_j=\chi_j\tau_n\) and the notation of Proposition 457. Off \(J_n\) with \(H>a+8\), (457.1) holds. Indeed a distribution supported on a set of small \(\operatorname{Cap}_1\) on a translated fixed box has \(H^{-2}\) norm at most \(o(1)\) times its \(H^{-1}\) norm. Otherwise after translation and normalization take a weak \(H^{-1}\) limit, strong in \(H^{-2}\) by compact support. Pair each smooth test with a cutoff one near the support of norm tending to zero, using a smooth truncation of the capacity tests. This forces zero weak limit, a contradiction. The bounded overlap estimate now gives (457.1). Thus (457.2) implies
\[
                     \|\widehat{\tau_n}(k\,\cdot)\|_2\to0.           \tag{458.3}
\]

For each position \(\ell\) put
\(\xi_\ell=\sum_{|j-\ell|\le H}v_j\).
Fix a smooth nonnegative angular weight \(\chi\) positive on an open patch and supported away from both \(d,-d\). We have
\[
           \sum_{\ell\in S_n}\int\chi|\widehat{\xi_\ell}(k\theta)|^2
                      \,d\theta\longrightarrow0 .                   \tag{458.4}
\]
First the entire omitted part has weighted radiation norm squared at most \(C\sum_{j\notin J_n}b_j^2\). After removing the axial translation phases each amplitude has every fixed angular derivative bounded by \(C_m b_j\) using compact support on the translated box. Integration by parts in \(\theta\cdot d\) gives a summable bound \(C b_i b_j/(1+|i-j|)^2\) for each pair. The same argument for the retained packets, centered at \(-\ell d\), gives \(o(1)\) for their total off-diagonal work by separation and bounded squared sum of their \(H^{-1}\) norms. This proves (458.4) from (458.3).

We claim in fact that \(\sum_{j\in J_n}b_j^2\to0\). The scale used for the proof must control the whole remote contribution after recentring at a possibly very weak site. Set \(u_j=\chi_j\lambda_n\), \(A_j=\|u_j\|_{H^{-1}}\), \(h_{\ell j}=1+|j-\ell|\), and choose
\[
 B_\ell=\sum_j A_j\left(h_{\ell j}^{-3/2}
                      +(1+\ell)^{-3/4}h_{\ell j}^{-1}\right).
\]
Then \(\sum_{\ell\in S_n}B_\ell^2\le C\), by summability for the first matrix and the Hilbert–Schmidt bound for the second, since the \(\ell\)'s are separated. On remote packets at \(\ell\to\infty\) the two partitions \(v_j,u_j\) agree near \(\ell\). At bounded indices all \(b_j\to0\). If the claim failed, we could take \(\ell=\ell_n\to\infty\) with \(B_\ell>0\) such that
\[
 \sum_{|j-\ell|\le H} b_j^2\ge c B_\ell^2,\qquad
                \int\chi|\widehat{\xi_\ell}(k\theta)|^2=o(B_\ell^2) \tag{458.5}
\]
for some fixed \(c>0\). Indeed discard the bounded indices, then sites failing the first inequality with sufficiently small \(c\). Sites with radiation larger than a slowly vanishing threshold times \(B_\ell^2\) have negligible sum of \(B_\ell^2\) by (458.4), while the local sum of the \(b_j^2\) is bounded by \(C_H B_\ell^2\) at the remaining remote positions.

Translate this site to zero by adding \(\ell d\) and divide its distributions by \(B_\ell\). On every fixed box they are bounded in \(H^{-1}\), by the definition of \(B_\ell\). Pass to local weak limits and to a smooth limit \(K_*\) of the reference solids, also taking limits of the fractional parts of \(\ell\). Every local limit is supported in \(\overline{K_*}\), since remote sites escape and on compact subsets outside \(\overline{K_*}\) the capacity cutoff argument applies. The sum of the cutoffs defining \(\xi_\ell\) is one near this solid. Its translated normalized limit \(\xi\) is therefore the full local limit. It is nonzero by (458.5), compact \(H^{-2}\) convergence on the finitely many local slices and smooth convergence of their translated cutoffs. But \(\widehat\xi(k\theta)=0\) on the open patch by (458.5), so its outgoing potential vanishes throughout the connected exterior of \(K_*\) by analytic identity and Rellich uniqueness.

Now use (458.2) near this site, dividing by \((1+\ell)B_\ell\) in centered coordinates. The local potential of \(\xi_\ell\) converges weakly in \(H^1\) on \(B_{a+1}\) to \(\Phi*\xi\), and strongly in \(L^2\), since \(D(y)/(1+\ell)\to1\) on the centered local supports. Here \(u_j=v_j\) for the selected local slices. All remaining contributions together differ on \(B_{a+1}\) from a combination of \(p,\bar p\) by \(o(1)\) in \(H^1\). In detail, for each \(|j-\ell|>H\) replace the outgoing kernel by
\[
        \frac{\exp(ik\,\operatorname{sgn}(j-\ell)(t-s))}
                        {4\pi|j-\ell|}
\]
in the original coordinates. The \(H^1\) error after testing the source is bounded by
\[
 \frac{C A_j}{B_\ell}
         \left(h_{\ell j}^{-2}+(1+\ell)^{-1}h_{\ell j}^{-1}\right).
\]
This follows from the bounded transverse coordinates and the distance expansion, retaining the factor \(D(y)/(1+\ell)\) and its derivative. Summed over \(h_{\ell j}\ge M\) it costs at most \(C(M^{-1/2}+(1+\ell)^{-1/4})\) by the choice of \(B_\ell\). For fixed \(H<|j-\ell|<M\) the normalized sources are weakly zero by the capacity condition away from \(K_*\), so the smooth separated kernel errors tend to zero. This proves the assertion. In particular no estimate of the size of an uncancelled forward harmonic sum was required.

Moving the incident term in (458.2) together with these two planes, the local potential equals a combination of \(p,\bar p\) up to \(o(1)\) in \(L^2\) on the centered actual material in \(B_{a+1}\). The coefficients are bounded since the potential is bounded there, and the Gram matrix of these independent planes on a fixed interior ball of \(K_*\) stays positive definite after deleting vanishing volume by (458.1). Take a subsequential coefficient limit. By strong local \(L^2\) convergence and the same volume condition, \(\Phi*\xi\) equals that plane combination in \(K_*\). The trace is zero from the exterior and the potential is locally \(H^1\). A sum of opposite planes vanishing on the whole smooth boundary of a bounded solid is zero, as in Proposition 456. Thus the potential is zero globally, contradicting \(\xi\ne0\) by the source equation. This proves the claim.

Now (457.1) holds with \(J_n=\varnothing\) for \(\tau_n\). Apply (457.3) and the assumed vanishing work to obtain strong convergence. The proof uses all source components. At no stage is an analytic continuation across the wire from an artificial cut face imposed.

# Proposition 459. A downstream limit for actual connected bodies, with all wire pressures and unbounded total length

## statement

Let \(\Omega_n\) be original bodies satisfying (458.1) in one downstream frame, with terminal reference solid tending to \(K\). Only the reference pieces are assumed smoothly compact. Write \(U_n^0\) for the zero extension of the true total for the prescribed \(p\), \(q_n=(\Delta+k^2)U_n^0\) and similarly \(U_K^0,q_K\) for the isolated terminal limit. Use \(D=1-d\cdot x\) on the half-cylinder. There exist nonzero complex scalars \(\sigma_n\) such that
\[
 \frac{q_n}{D\sigma_n}\ \longrightarrow\ \frac{q_K}{D}
       \quad\text{in }H^{-1}(\mathbb R^3),\qquad
 \frac{U_n^0}{\sigma_n}\ \longrightarrow\ U_K^0
       \quad\text{in }H^1_{\rm loc}(\mathbb R^3).                   \tag{459.1}
\]
The moduli can be taken equal to \(\|q_n/D\|_{H^{-1}}/\|q_K/D\|_{H^{-1}}\).

For two such sequences in the same frame with equal original FF4 at each \(n\), even with different wire layouts, reference sites and limiting terminal solids \(K,\widetilde K\), one has
\[
                  F_K(\,\cdot\,;d,k)=F_{\widetilde K}(\,\cdot\,;d,k).
\]
The terminal scales in (459.1) have ratio tending to one. This holds in both nested and crossing comparisons and does not assume equality in a hidden fluid pocket. For example if the two terminal limits are known to be distinguished, no equality persists down such a family of connected designs. An arbitrary number of large sites with independently chosen walls and thin interconnections is allowed by the hypotheses. The actual bodies need not have separate wall components at these sites.

## proof

Set \(E_n=\|q_n/D\|_{H^{-1}}>0\), \(\lambda_n=q_n/(D E_n)\). Nonvanishing follows from the zero-extension equation and the nonzero plane on the material. From the outgoing representation,
\[
 \frac{U_n^0}{E_n}=\alpha_n p-{\cal T}\lambda_n,\qquad
 \alpha_n=E_n^{-1}-\frac1{4\pi}\int\bar p\,d\lambda_n .              \tag{459.2}
\]
The coefficients \(\alpha_n\) are bounded. Indeed on a fixed interior ball of \(K\) the actual material fills all but vanishing volume, and \({\cal T}\lambda_n\) has bounded \(L^2\) norm there by Proposition 457. On any subsequence take further limits \(\alpha_n\to\alpha\), \(\lambda_n\rightharpoonup\lambda\) in \(H^{-1}\). The local capacity condition and escaping reference positions imply \(\operatorname{supp}\lambda\subset\bar K\), by testing off \(\bar K\) as in Proposition 458. The normalized fields converge weakly in local \(H^1\), strongly in local \(L^2\), to
\[
       W=\alpha p-{\cal T}\lambda
        =\sigma p-\Phi*(D\lambda),\qquad
       \sigma=\alpha+\frac1{4\pi}\int\bar p\,d\lambda .
\]
Thus \(W=0\) in \(K\) by the filling condition. The connected exterior, zero trace and outgoing correction give \(W=\sigma U_K^0\) globally, including when \(\sigma=0\). Applying the source equation yields \(D\lambda=\sigma q_K\).

The key issue is that this limit cannot lose all or part of its norm into the rest of the physical body. Pair (459.2) with \(\lambda_n/D\). By the true zero trace,
\[
 \langle\lambda_n,{\cal B}\lambda_n\rangle
               =\alpha_n\langle\lambda_n,p/D\rangle .
\]
The function \(p/D\) on the cylinder has an \(H^1(\mathbb R^3)\) extension, by a transverse cutoff and a smooth cutoff at \(t<1\), since \(D^{-1}\) is square integrable in the negative axial variable. Thus the right side tends to \(\alpha\langle\lambda,p/D\rangle\), which is the limiting charge work \(\langle\lambda,{\cal B}\lambda\rangle\) by \(W=\sigma U_K^0\). Both cross terms with the compact \(\lambda\) converge by Proposition 457. Consequently \(\tau_n=\lambda_n-\lambda\) has vanishing \({\cal B}\) work. Equation (458.2) holds for \(\lambda_n\) with \(c_n=E_n^{-1}\). Proposition 458 proves strong \(H^{-1}\) convergence, so
\[
                 1=\|\lambda\|=|\sigma|\|q_K/D\| .
\]
Then (459.2) and Proposition 457 give strong local \(H^1\) convergence as well. Every subsequence thus has a further limit on the same circle of simultaneous multiples of \((q_K/D,U_K^0)\). Choose the phase of \(\sigma_n\) by projecting \(\lambda_n\) onto \(q_K/D\) in the complex \(H^{-1}\) metric, taking the phase of the coefficient. This coefficient is nonzero eventually, and arbitrary phases on finitely many initial terms are harmless. With the moduli in the statement this gives (459.1) for the whole sequence.

For the comparison use an open ball in \(t>0\). At equal FF4 the actual fields coincide there by Rellich and the unbounded joint component. The two normalized limits are nonzero on this ball in \(L^2\) by continuation. Thus the scale ratios stay bounded above and below in modulus, and every limiting ratio makes the isolated terminal fields proportional on that ball. Continue into the free end. The two incident planes have coefficient exactly one, so decay of the scattered corrections forces the ratio to be one. This gives the full asserted FF4 equality.

For instance \(Z_n\) may include arbitrarily long axial connections of radii tending uniformly to zero. The capacity bound on each fixed length portion follows by a logarithmic radial cutoff from the wire radius to its square root and an axial cutoff on a slightly longer interval. The squared gradient integral is \(O(1/|\log \text{radius}|)\) plus a vanishing volume term. No relation to the total length is required. The argument differs from convergence on a fixed housing as in native record 72-MA4. The positive-capacity concentrations and trapped rooms possible in Proposition 202 are not removed by a pointwise small perturbation argument here. Condition (458.1) on the whole sequence is material. A single unrestricted pair need not admit any such degeneration, and distinct arbitrary terminal limits would themselves still require the original proof or counterexample.
