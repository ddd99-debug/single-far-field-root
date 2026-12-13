# Recovering a smooth enclosing wall through critical zeros of a single-plane field

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). A solid has nonempty bounded connected material, compact connected full smooth embedded one-sided boundary, and connected exterior. It may have handles. Suppose \(A_j,B_j,A\) are such solids,
\[
 \overline A_j\subset B_j,\qquad
 \operatorname{dist}(\overline A_j,\partial B_j)\ge\delta>0,\qquad
 A_j\longrightarrow A\quad\hbox{smoothly}.
\]
Smooth convergence here can be taken as convergence by smooth normal graphs with their bounded material sides. All \(\overline B_j\) lie in a fixed ball. Suppose the entire solutions \(I_j\) of \((\Delta+k^2)I_j=0\) converge to \(p\) locally in \(L^2(\mathbb R^3)\). For each \(j\) the actual Dirichlet far fields of \(A_j,B_j\) for the same \(I_j\) agree in all directions as complex numbers.

Let \(M\) be any Hausdorff subsequential limit of the full outer walls. Use this subsequence throughout. Write \(U=p+s_A\) for the physical total of \(A\) at the prescribed experiment. At \(x\in M\) let \(D_x\) be the greatest common divisor, up to a holomorphic unit, of the complexified germs of \(\Re U,\Im U\) at \(x\).

1. \(M\) is a connected compact subset of the exterior of \(\overline A\) on which \(U=0\). At *every* \(x\in M\), \(D_x\) has positive order. Its first nonzero homogeneous polynomial can be made real by multiplying \(D_x\) by a unit. This polynomial is square-free over \(\mathbb C\). Each of its irreducible factors is real up to scale and changes sign on \(\mathbb R^3\).
2. If \(\operatorname{ord}_xD_x=1\) at every \(x\in M\), then \(M=\partial B\) for an original solid \(B\), \(\overline A\subset B\), and \(\partial B_j\) are single normal graphs over \(M\) converging in \(C^\infty\). The distinct \(A,B\) have exactly equal full complex far fields for the prescribed unit plane. Vanishing of both physical first derivatives on part of \(M\) is allowed.
3. A sufficient finite-jet condition for the order test in part 2 is the following pointwise test. Choose two invertible real combinations of the two quadratures and take their first nonzero homogeneous terms \(P,Q\). If \(\deg\gcd_{\mathbb C[X_1,X_2,X_3]}(P,Q)\le1\) at every point of \(M\), the conclusion holds. The choice of basis may depend on the point. In particular the test holds when the two leading terms are independent quadratics. It also holds when in a suitable basis one leading term is a nonsingular quadratic form and the other has degree three or four. If recovery in part 2 fails, there must be an \(x\in M\) with \(\operatorname{ord}_xD_x\ge2\), whose initial divisor divides *both* leading terms for every such basis.

The argument assumes no uniform reach, derivative bounds for the outer graphs, or genus bound for the sequence. All smoothness and topology conclusions concern a wall in the free space at positive distance from the limiting inner body.

## Proof

For every \(j\), Rellich's lemma and unique continuation in the connected exterior of \(B_j\) identify the two outgoing scattered fields there. The field \(U_j=I_j+s_{A_j}[I_j]\) is smooth across \(\partial B_j\) and vanishes on it. Elliptic interior estimates give \(I_j\to p\) in \(C^\infty_{\rm loc}\). Dirichlet exterior solution operators for the smoothly convergent inner boundaries are locally uniformly bounded and converge on convergent data. One way to see this is to pull back the usual combined double and single layer equation with nonzero real coupling to \(\partial A\). Its invertible second-kind operator varies continuously in operator norm under these smooth changes of boundary. The pulled-back data converge, and differentiation of the potentials on every free compact set gives \(U_j\to U\) in all derivatives there. The compact limit of the connected walls is connected, its distance from \(\overline A\) is at least \(\delta\), and it is exterior to \(\overline A\). Thus \(U|_M=0\).

Write \(f,g\) for the two real quadratures, with the same subscripts for their approximants. Every nonzero real combination of \(f,g\) is a nontrivial real analytic solution of Helmholtz in the connected exterior. Otherwise its incident sinusoid at large distance would be \(O(1/|x|)\) everywhere. It has finite vanishing order at every point. About any \(x\in M\) the real analytic solutions \(f_j,g_j,f,g\) have holomorphic extensions to a fixed complex ball, converging uniformly on its smaller compact subsets. For instance apply the interior Helmholtz Green formula for each *real quadrature*, integrating its Cauchy data on an enclosing real sphere compactly inside the free space. For the argument in a sufficiently small complex ball about its center the free fundamental solution on that integration sphere and its normal derivative have one holomorphic square-root branch with uniformly bounded derivatives. Convergence of the Cauchy data proves the assertion.

Translate \(x\) to the origin. For a real axis \(t\) outside the zero directions of the two initial homogeneous polynomials, both restrictions to the complex \(t\)-axis have an isolated zero at zero. Take coordinates \((w,t)\in\mathbb C^2\times\mathbb C\) whose real slice is \(\mathbb R^3\). Choose a small closed \(t\)-disc containing no other zeros on that axis and shrink the \(w\)-bidisc about zero until both functions are nonzero on the vertical circle throughout the base. The same holds for the approximants for all large \(j\). Their roots inside the circle, counted with multiplicity, are those of monic Weierstrass polynomials \(F,G,F_j,G_j\) in \(t\), of the same respective fixed degrees. Their coefficients are holomorphic over the bidisc and converge uniformly on compact subsets. Indeed the contour argument principle gives both the counts and the power sums of the roots, and the Newton identities give the coefficients. All roots lie strictly inside the vertical disc.

For large \(j\) the interior real cylinder contains a point of \(\partial B_j\). On a small smooth wall patch about such a point the projection to the real \(w\)-base has an open subset in its image. All vertical fibers are finite by the polynomial for \(f_j\). If the maximum differential rank on the patch were at most one, the constant-rank theorem near a point of maximum rank would give a positive-dimensional fiber. Both polynomials have a common zero over each point of that real open subset. Their resultant is therefore identically zero on the connected complex base, by the identity theorem on the real slice. Continuity gives \(\operatorname{Res}_t(F,G)\equiv0\). The monic polynomials have a nonconstant monic common divisor over the field of fractions of holomorphic germs in \(w\). By the Weierstrass factorization theorem and Gauss's lemma over the factorial ring of convergent power series, this gives a common analytic factor at the origin. In detail all roots of the specializations \(F(0,t),G(0,t)\) equal zero, so a nonconstant monic common polynomial factor specializes to a positive power of \(t\) and is a nonunit there. Equivalently, obtain its coefficients by extending the bounded symmetric functions of its roots across the exceptional base set. This proves \(\operatorname{ord}_0D_0\ge1\).

Conjugation of coefficients takes a greatest common divisor of two real germs to an associate. Its leading polynomial is therefore real after a constant rescaling. The leading polynomial of a real Helmholtz solution at a zero is a harmonic homogeneous polynomial \(P\), and the leading polynomial of each analytic divisor divides \(P\). A real nonzero harmonic homogeneous \(P\) admits no nonconstant nonnegative real homogeneous divisor \(H\). Otherwise \(P=HR\) with \(\deg R<\deg P\). Orthogonality of spherical harmonics to all lower-degree polynomials gives
\[
       0=\int_{S^2} P R=\int_{S^2} H R^2>0.
\]
The strict inequality follows since both nonzero polynomials are nonzero on a common open patch of the sphere. A genuinely nonreal conjugate pair of irreducible factors would supply a nonnegative divisor \(|L|^2\); a repeated real irreducible factor would supply \(L^2\). A real factor of one sign can itself be made nonnegative. This proves the stated restrictions on the initial divisor.

Suppose now that \(D_0\) has order one. Its smooth complex zero germ is invariant under conjugation. Its tangent hyperplane has a real equation. In the preceding choice of real \(t\)-axis also avoid this hyperplane. The implicit function theorem gives the common sheet \(t=h(w)\) with real structure. Shrink the polydisc if necessary. The monic common polynomial divisor of \(F,G\) over the field of fractions of base germs has degree exactly one. Indeed the analytic gcd is an associate of \(t-h(w)\), and every positive-degree monic common factor specializes to a nonunit as above. Division by \(t-h\) leaves two coprime monic polynomials. Their resultant is a nonzero holomorphic function (a constant polynomial of degree zero presents no difficulty). Consequently some real \(w_0\) arbitrarily close to zero has precisely one common root of \(F(w_0,\cdot),G(w_0,\cdot)\), of common multiplicity one. The rank of the finite Sylvester matrix there implies that for all large \(j\) the specialized common divisor at \(w_0\) has degree at most one. Its degree is at least one by the identically vanishing resultant. Over the field of meromorphic functions on the base the gcd of \(F_j,G_j\) also has degree exactly one, by the same rank bound and resultant.

Denote this monic divisor by \(t-h_j(w)\). Euclidean division over that field expresses \(h_j\) meromorphically in the coefficients. Off a proper analytic subset it is a root in the vertical disc and hence bounded. The removable singularity theorem extends it holomorphically across that subset, and divisibility holds everywhere by the identity theorem. Its conjugate agrees with it by uniqueness over the field, so its graph is real over the real slice. The \(h_j\) are uniformly bounded and converge locally uniformly to \(h\) by normal families: any limit is a common root and hence equals \(h\) wherever the latter is the unique common root. All derivatives converge on smaller bidiscs.

Divide the approximating polynomials by \(t-h_j\). Their resultant is not identically zero because the generic common multiplicity is one. If an open wall patch in the cylinder lay outside the graph, its projection would contain a real open set by the finite-fiber argument and this residual resultant would vanish identically. Any point of the wall off the graph has such a patch, so every point of the wall in the cylinder is on the graph. Conversely the wall is relatively closed there, and near every point it is relatively open in the graph since both embedded real manifolds have dimension two. On a smaller real base disc the graph lies strictly inside the cylinder and is connected. It meets the wall for large \(j\) by Hausdorff convergence to the origin. It therefore equals the entire wall in that smaller cylinder. The same limit argument identifies the full local portion of \(M\) with the graph of \(h\). These steps prevent both locally disappearing handles and multiple sheets from being hidden by Hausdorff convergence in an order-one chart.

If every point has this property, a finite cover gives a compact connected analytic embedded surface \(M\) without boundary. The walls are contained in its tubular neighborhood for large \(j\). Nearest projection from them to \(M\) is a local diffeomorphism by the just-proved smooth graphical convergence. It is surjective by compactness and connectedness. Each fiber has one point: otherwise a subsequence of double fibers would converge to one point of \(M\); in a fixed graph chart there the projection in coordinates has derivative uniformly close to the identity on a convex smaller disc and is injective there. Thus these are single normal graphs with convergence in all smooth norms. A compact connected closed embedded smooth surface in \(\mathbb R^3\) separates into a bounded and an unbounded component, both with this full smooth boundary. The small normal graphs extend to ambient diffeomorphisms supported in a tube disjoint from \(\overline A\). They identify the bounded sides; any fixed interior point of \(A\) lies in \(B_j\) eventually. By connectedness, distance from \(M\), and smooth inner convergence, \(\overline A\) lies in the bounded side \(B\). In the exterior of \(B\), \(U\) has zero trace, \(U-p\) is outgoing and the unit incident plane is unchanged. Exterior Dirichlet uniqueness identifies it with \(U_B[p]\). Equality of the complete complex far fields follows.

The ideal of the quadratures is unchanged by an invertible real change of basis. The leading term of their analytic divisor divides both initial polynomials. In particular two independent quadratics cannot have a common quadratic divisor. For the second concrete test let the first leading term be \(P(X)=X^T H X\), where \(H\) is real symmetric, trace zero and invertible. A common divisor of degree two would force the other leading term to be \(PR\). If \(R\) is linear, harmonicity forces \(H\nabla R=0\). If \(R=X^T C X\) is quadratic, write \(H=\operatorname{diag}(a_1,a_2,a_3)\) in an orthonormal frame. The equation \(\Delta(PR)=0\) gives
\[
       2\operatorname{tr}(C) X^T H X+8X^T H C X=0 .
\]
For unequal indices \(a_i+a_j=-a_\ell\ne0\), so all off-diagonal \(C_{ij}\) vanish. The diagonal equations give \(C_{ii}=-\operatorname{tr}(C)/4\), hence \(C=0\). Both cases contradict a nonzero leading term. This completes the proof.

## Local tests and the smoothness hypothesis

At the actual critical circle constructed for the single-plane exterior field in the previously checked third-order calculation, the full conormal vanishes. In analytic adapted spherical coordinates its two phase-adjusted initial polynomials are proportional to \(ns\) and \(n(3s^2-n^2)\). Their polynomial gcd is the single normal factor \(n\), exactly as in the finite-jet test. The example is a critical circle on an actual wall of an identifiable obstacle. The calculation illustrates the test at a physical jet and supplies no nested pair.

There are also exact *local* Helmholtz tests at the other side of this criterion. The fields \(e^{ikz}(xy-\epsilon)\) have independent real quadratures and a smooth common branch on \(x,y>0\) for \(\epsilon>0\). This branch converges locally as a closed set to a bent union of coordinate half-planes at the \(z\)-axis. The limiting analytic divisor is \(xy\). An invertible traceless quadratic does occur as a common divisor of independent Helmholtz germs with leading degrees two and five. In its orthonormal eigenframe put \(P=\sum_i a_i X_i^2\), \(L=X_1X_2X_3\). Since \(\sum a_i=0\), both \(P\) and \(PL\) are harmonic. For a harmonic homogeneous polynomial \(H_\ell\), \(H_\ell(X)j_\ell(k|X|)/|X|^\ell\) extends analytically across the origin, solves Helmholtz and has initial polynomial proportional to \(H_\ell\). Apply this construction to \(P,PL\) as the two quadratures. These local tests make no assertion about outgoing radiation for unit plane incidence on a closed solid.

Jiří Lebl's *Tasty Bits of Several Complex Variables*, §§1.6 and 6.2, gives the removable singularity and Weierstrass preparation theorems used above. [Author's text](https://jirilebl.github.io/scv/scv.pdf)



# Supporting original proof 2026-12-02-inner-compactness-enclosure-dichotomy-and-escaping-beam-volume.md

# Limits of exactly matching double walls when only the inner body is compact

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). An original body is a bounded path-connected smooth solid with compact connected entire boundary and connected exterior, as in CB.md. Let \(A_j\Subset B_j\) be original bodies and let \(I_j\) be entire complex Helmholtz solutions. The sound-soft scattered fields of \(A_j\) and \(B_j\), for the same \(I_j\), have exactly equal complete complex far fields. Assume \(A_j\to A\) smoothly as original bodies, for example by smooth normal graphs over \(\partial A\) with their bounded material sides. Write \(U=U_A[p]\), \(G_A=\mathbb R^3\setminus\bar A\),
\[
  N_\infty=\text{unbounded component of }\{x\in G_A:U(x)\ne0\},
  \qquad T_A=G_A\setminus N_\infty,\qquad
  v_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
All distances and volumes below are Euclidean. The assumptions on the illumination are stated separately in each case.

1. Suppose all \(\bar B_j\) lie in a compact set \(K\) contained in an open ball \(Q\), and \(I_j\to p\) in \(L^2(Q)\). Then
   \[
     2v_k\ \le\ \liminf_j|B_j\setminus\bar A_j|
          \ \le\ \limsup_j|B_j\setminus\bar A_j|
          \ \le\ |T_A\cap K|.                                             \tag{1}
   \]
   Also
   \[
      \limsup_j\operatorname{dist}(\bar A_j,\partial B_j)
                    \le\operatorname{dist}(\bar A,N_\infty).               \tag{2}
   \]
   In particular a limit \(A\) with connected physical nonzero set rules out the entire bounded construction. A single point of \(\partial A\) in \(\overline{N_\infty}\) rules out uniformly positive clearance in that construction. The exterior bodies need no uniform geometric regularity for (1) or (2).

2. Under the same bounded-housing hypotheses, assume \(\operatorname{dist}(\bar A_j,\partial B_j)\ge\delta>0\). Take any Hausdorff-convergent subsequence of the compact outer walls and call its limit \(M\). Then \(M\Subset G_A\). If
   \[
               (U(x),\nabla U(x))\ne(0,0)\qquad(x\in M),                  \tag{3}
   \]
   \(M\) is the compact connected real-analytic boundary of an original body \(B\), the outer walls on this subsequence converge smoothly to \(M\), \(A\Subset B\), and \(A,B\) give **exactly equal complete complex far fields for the prescribed single unit plane**. A sufficient condition for (3) is a uniform positive lower bound on the absolute values of the actual complex normal derivatives on the approximating outer walls. In particular failure to yield a smooth outer wall on a given Hausdorff subsequence requires at least one point of \(M\) where the full complex first jet vanishes. This statement applies to arbitrary genera and nonconvex solids.

3. Now assume \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), with no common housing assumption on \(B_j\). On any subsequence on which \(\sup_{x\in B_j}|x|\to\infty\), every fixed centered closed ball is contained in \(B_j\) eventually. Thus, if \(|T_A|<2v_k\), every exactly matching sequence must exhaust space in this sense. The same conclusion holds if there is a uniform positive clearance and \(\operatorname{dist}(\bar A,N_\infty)=0\).

   There is a quantitative version for \(I_j=H\alpha_j=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha_j(\omega)\), where \(\alpha_j\) are finite complex measures. Assume \(\alpha_j(S^2)\to1\) and both absolute moments
   \[
      s_j^\perp=\int_{S^2}|\omega-(\omega\cdot d)d|\,d|\alpha_j|,\qquad
      s_j^\parallel=\int_{S^2}(1-\omega\cdot d)\,d|\alpha_j|
   \]
   tend to zero. On every such escaping subsequence, all sufficiently large \(B_j\) contain the cylinder
   \[
      |x-(x\cdot d)d|<\frac1{16k s_j^\perp},\qquad
      |x\cdot d|<\frac1{16k s_j^\parallel}.                              \tag{4}
   \]
   A zero denominator means the corresponding extent is infinite and therefore prevents escape through such indices. If \(\|\alpha_j\|_{\rm TV}\le M_0\) and the supports lie in forward caps of half-angle \(\delta_j\downarrow0\), the required transverse radius and axial half-length are respectively at least \(c/(M_0 k\delta_j)\) and \(c/(M_0 k\delta_j^2)\). The required outer volume is at least \(c'/(M_0^3 k^3\delta_j^4)\), with absolute positive constants. The mass hypothesis remains in force.

4. Under \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), even escape through **exact spherical** outer walls is impossible if their centers stay bounded. More generally take \(I_j=H\alpha_j\) with finite complex measures. Suppose \(R_j\to\infty\), the centers \(o_j\) stay bounded, and each point of the sphere \(S(o_j,R_j)\) is within distance \(\eta_j\) of \(\partial B_j\), where
   \[
                        R_j\eta_j(1+\|\alpha_j\|_{\rm TV})\to0.            \tag{5}
   \]
   Such a sequence is also impossible. The condition is one-sided in the distance from the comparison sphere. For exact spheres no bound on the growth of the entire incident fields at infinity is needed.

## Proof

**Convergence from the inner body.** Let \(u_j=I_j+w_j\) be the total field for \(A_j\). The functions \(I_j-p\) solve the Helmholtz equation. Interior estimates give smooth convergence on compact subsets of every open set on which the stated local \(L^2\) convergence holds. On any fixed housing ball compactly containing the inner solids this gives convergent Dirichlet data, with every derivative, after pullback to \(\partial A\). The usual exterior Dirichlet solution then gives \(w_j\to w_A[p]\) smoothly on compact subsets of \(G_A\) and convergence of the far fields in every smooth norm. One way to see this is to truncate outside the inner solids at a fixed sphere inside the calibration ball. Pull back by diffeomorphisms equal to the identity near the sphere and use its exact outgoing exterior Dirichlet-to-Neumann map. The pulled-back variational operators converge in norm \(H^1\to (H^1)^*\) on the subspace with zero inner trace. The limiting operator is invertible by exterior uniqueness and the Fredholm alternative, so the inverses converge as well. Subtracting smooth lifts of the inner data gives \(H^1\) convergence. Interior elliptic regularity gives convergence in all smooth norms on interior compact sets. The outgoing representation on a slightly larger, fixed sphere also gives this convergence on arbitrary compact exterior patches and
   \[
            |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
                       \quad\text{outside a fixed ball}.                   \tag{6}
   \]
   The second assertion concerns the scattered fields, whose entire exterior propagation is determined by their Cauchy data on the fixed sphere. To choose this sphere for an arbitrary calibration ball \(Q\), use its own center and a slightly smaller radius enclosing the compact housing. Relation (6) does not require \(\|\alpha_j\|_{\rm TV}\) to be uniformly bounded.

Rellich's lemma and connectedness of \(G_{B_j}\) give equality of the two total fields in \(G_{B_j}\). Strict nesting and continuity give \(u_j=0\) on the entire \(\partial B_j\), inside \(G_{A_j}\). The unit modulus of \(p\) and the outgoing decay give \(U\ne0\) outside a fixed ball, so \(N_\infty\) is well defined and \(T_A\) is bounded.

**Trapped volume and clearance.** A fixed point \(x\in N_\infty\cap K\) can be joined inside \(N_\infty\) to a point outside \(K\) by a compact path inside \(Q\). Indeed, start with a path to the unbounded region and stop it at its first hit on a sphere compactly contained in \(Q\) and enclosing \(K\). The minimum of \(|U|\) on the path is positive. The \(u_j\) converge uniformly there and hence the path meets no \(\partial B_j\) eventually. Its endpoint lies outside \(\bar B_j\), so \(x\) also lies outside \(\bar B_j\). Every fixed interior point of \(A\) lies inside \(A_j\) eventually. Integrating the resulting upper bound for the pointwise upper limit of \(\mathbf 1_{B_j\setminus\bar A_j}\) on \(K\), using that \(\partial A\) has measure zero, gives the upper bound in (1).

For any \(x\in N_\infty\), the preceding argument applies if \(x\in K\), and \(x\notin\bar B_j\) holds automatically if \(x\notin K\). For \(y\in\bar A\), choose \(y_j\in\bar A_j\) tending to \(y\). The segment from \(y_j\) to \(x\) must meet \(\partial B_j\). Taking the limiting upper bound and then the infimum over \(x,y\) proves (2).

No real phase multiple of \(U\) is real-valued on an open fluid ball. Such real-valuedness would extend through connected \(G_A\) by unique continuation of the missing quadrature, whereas evaluating \(p+O(|x|^{-1})\) along \(x=td\) arbitrarily far away gives every phase. Consequently for large \(j\) no real linear combination of the two quadratures of \(u_j\), with unit coefficient vector, vanishes identically in its own fluid. Otherwise extract a limiting real unit vector and pass to the limit on a fixed fluid ball in \(Q\). Unique continuation also gives independence on every nonempty open subset of that fluid. The real and imaginary parts on \(W_j=B_j\setminus\bar A_j\) are therefore independent, vanish on the whole boundary and are Dirichlet eigenfunctions at \(k^2\). Choose a nonzero real combination with integral zero over \(W_j\). Both its positive and its negative parts have nonzero \(L^2\) norm. Each belongs to \(H^1_0\) of its respective sign domain, by truncating at positive levels and using the zero trace on the smooth shell walls. Testing the eigenfunction equation on the signed parts gives Rayleigh quotient \(k^2\) for both. The Faber–Krahn inequality in dimension three gives volume at least \(v_k\) for each sign domain. This proves the lower bound in (1). If the nonzero set is connected then \(T_A\) is a zero set of a nonidentically vanishing real-analytic function, for instance \(|U|^2\), and has volume zero.

**Smooth recovery of a bounded outer wall.** The positive clearance, smooth inner convergence and uniform housing imply \(M\Subset G_A\cap Q\), with \(\operatorname{dist}(M,\bar A)\ge\delta\). The Hausdorff limit of nonempty connected compact sets is nonempty, compact and connected. For every \(x\in M\) choose \(x_j\in\partial B_j\) tending to \(x\). Smooth local convergence gives \(U(x)=0\). Equation (3) gives a real quadrature \(f\) with nonzero gradient at \(x\). In a small coordinate cylinder around \(x\), \(\{f=0\}\) is a single real-analytic graph over a disk. Choose its smaller concentric disks and its top and bottom so that \(f\) has fixed opposite signs on the two faces and its vertical derivative is bounded away from zero in the closed cylinder. The corresponding quadrature \(f_j\) of \(u_j\) then has exactly one smooth graph in this cylinder, converging to the graph of \(f\) in every smooth norm after restricting to a smaller disk.

Every point of \(\partial B_j\) in the open cylinder lies on this graph. The set of graph points belonging to \(\partial B_j\) is relatively closed and relatively open. Openness follows since two embedded surfaces of equal dimension, one locally contained in the other, agree locally by the inverse function theorem. The graph is connected and the chosen \(x_j\) intersect it for all sufficiently large \(j\). Thus the **whole graph** belongs to \(\partial B_j\). Hausdorff passage shows the same whole graph belongs to \(M\); every point of \(M\) in the smaller cylinder belongs to that graph by the limit equation. These neighborhoods prove that \(M\) is a compact connected embedded real-analytic surface without boundary. A finite cover and the local smooth graph convergence imply that, for large \(j\), the nearest-point projection makes \(\partial B_j\) a single global normal graph over \(M\), converging smoothly. In detail, Hausdorff convergence puts all of \(\partial B_j\) in a tubular neighborhood; any two points above the same base point of \(M\) would eventually lie in one of these smaller cylinders, in which the normal projection of the converging single graph is locally injective with a uniform inverse neighborhood. Surjectivity follows by compactness and openness of the projection on the connected \(M\).

Jordan–Brouwer separation gives a bounded inside \(B\) and connected unbounded outside. The sidedness of the convergent graphs identifies the inside as the limit of \(B_j\): exterior points far from the housing are outside all bodies, and a small ambient isotopy supported in the tubular neighborhood carries \(M\) onto \(\partial B_j\) and thus carries its bounded side onto \(B_j\). Smooth convergence of \(A_j\) and the clearance give \(A\Subset B\). The zero trace \(U|_M=0\) and the same incident and outgoing conditions identify \(U\) in \(G_B\) as the physical field of \(B\). Its complete far field agrees with that of \(A\). Finally \(\nabla u_j\) on \(\partial B_j\) is the complex scalar normal derivative times the real unit normal. A positive uniform lower bound there passes to \(|\nabla U|\) on \(M\), proving the sufficient condition and its contrapositive.

**Escape and the angular moments.** Fix any sufficiently large \(R\) with \(U\ne0\) on \(S_R=\partial B_R(0)\) and \(\bar A_j\subset B_R(0)\) for large \(j\). Local convergence gives no zeros of \(u_j\) on \(S_R\) for all sufficiently large \(j\). On a subsequence escaping in circumradius, \(B_j\) has a point outside \(S_R\) eventually. A material path from \(A_j\) to this point gives \(B_j\cap S_R\ne\varnothing\). Since \(S_R\) is connected and misses \(\partial B_j\), it lies entirely in \(B_j\). If a fluid point were inside \(S_R\), it could not reach infinity in the connected open \(G_{B_j}\). No boundary point can be inside the sphere either, since every boundary point has fluid points arbitrarily close. This proves \(\bar B_R(0)\subset B_j\). Apply this to every fixed sufficiently large \(R\). Under either extra hypothesis in part 3, (1) or (2) forbids every bounded subsequence, so the full sequence escapes.

For the angular version write \(x_\perp=x-(x\cdot d)d\). Factoring out \(p(x)\) and using \(|e^{it}-1|\le|t|\) yields
\[
  |I_j(x)-p(x)|\le|\alpha_j(S^2)-1|
           +k s_j^\perp |x_\perp|+k s_j^\parallel|x\cdot d| .             \tag{7}
\]
This implies local convergence and is \(<1/4\) on (4) for large \(j\). Take a fixed \(R\) so large that \(|w_j|<1/4\) outside \(B_R(0)\), by (6). The part of the cylinder (4) outside the closed ball is connected for large \(j\); every radial direction contains its segment of radii between \(R\) and \(2R\), and each other point can be joined to the sphere of radius \(3R/2\) along its ray. The whole connected set misses \(\partial B_j\) by (7), and it meets \(B_j\) since \(\bar B_{2R}(0)\subset B_j\) eventually. The portion inside the closed ball already lies in \(B_j\). This proves (4), including the infinite-extent interpretation. The cap estimates follow from \(s_j^\perp\le M_0\sin\delta_j\) for small \(\delta_j\), \(s_j^\parallel\le M_0(1-\cos\delta_j)\), and the cylinder volume formula.

**Large spherical walls.** Pass to a subsequence on which \(o_j\to o\) and \(e^{-2ikR_j}\to\tau\), \(|\tau|=1\). Use orthonormal complex spherical harmonics \(Y_{\ell m}\). The regular expansion of \(I_j\) about \(o_j\) has coefficients \(a_{j,\ell m}\) multiplying \(j_\ell(kr)Y_{\ell m}(\theta)\). For each fixed \(\ell,m\), convergence on a fixed ball about the moving centers yields
\[
    a_{j,\ell m}\longrightarrow
       a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.
\]
For example, project onto that spherical harmonic at one fixed radius with \(j_\ell\ne0\). The scattered expansions outside a common large sphere about those centers have coefficients \(b_{j,\ell m}\) multiplying \(h_\ell^{(1)}(kr)Y_{\ell m}\), and each converges to \(b_{\ell m}\), the corresponding coefficient of \(w_A[p]\) about \(o\). This follows by the same projection at a fixed radius, using smooth scattered convergence and the nonvanishing of \(h_\ell^{(1)}\) on positive real arguments.

For exact spheres \(u_j(o_j+R_j\theta)=0\). Under (5), a segment of length at most \(\eta_j\) joins each sphere point to a wall point in the far fluid of \(A_j\), where \(u_j\) is smooth. The full gradient is bounded there by \(k\|\alpha_j\|_{\rm TV}+C/R_j\). Hence the trace on the sphere is uniformly \(o(1/R_j)\). Project it at each fixed \(\ell,m\) and use the fixed-order asymptotic \(h_\ell^{(1)}(z)\sim(-i)^{\ell+1}e^{iz}/z\). In both cases
\[
  b_{\ell m}=-\tfrac12 a_{\ell m}\bigl[1+(-1)^{\ell+1}\tau\bigr],
\]
since \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis. In the specified \(e^{ikr}/(4\pi r)\) convention the centered far-field coefficient is \(4\pi(-i)^{\ell+1}b_{\ell m}/k\). All these coefficients together are those of the distribution
\[
       \frac{8\pi^2 i}{k}e^{ikd\cdot o}
                   \bigl(\delta_d-\tau\delta_{-d}\bigr).
\]
Here \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\). The true centered far field is \(e^{ik\theta\cdot o}F_A(\theta)\), a smooth function. It cannot equal a distribution with two distinct nonzero atoms. This contradiction proves part 4.

The bounded recovery criterion isolates the remaining existence step. It requires actual exact matches calibrating throughout a housing of the inner body and the prospective second wall. The compact double-wall construction with calibration on a slit exterior does not supply that hypothesis. The unbounded estimates allow outer walls departing sufficiently from spheres, and they do not control families in which the inner body also escapes.


# Supporting original proof third-order-physical-crossing-test-complete-review-packet.md

# A third-order obstruction to a second complex zero wall on a true critical circle

## Statement

For every preassigned \(k>0,d\in S^2\), take the coefficient-one incident \(e^{ikd\cdot x}\) and the full complex far field in the \(e^{ikr}/(4\pi r)\) convention. There exist smooth solid tori of revolution in the original CB class with an equatorial circle on a spherical wall patch such that, for the true total \(U\) and its radial conormal \(q\),
\[
 q=0,\qquad \Im(\overline{q_s}\,q_{ss})\ne0
\]
on the entire circle. Here \(s\) is signed meridional arclength on the spherical wall and \(n\) is signed radial distance from it using the same radial orientation for \(q\). In the analytic continuation through the wall one has, near that complete circle,
\[
                 c\,|n|(|s|+n^2)\ \le\ |U|\ \le\ C\,|n|(|s|+n^2).
\]
A nonexceptional real phase has a unique additional nodal sheet normal to the wall there; its quadratic meridional bending coefficient distinguishes it from that of every other nonexceptional phase modulo \(\pi\). The exceptional real phase has two additional sheets, with meridian tangents \(s=\pm n/\sqrt{3}\). These bodies are determined against all legal competitors by the same original complete complex far field.

More generally, at a smooth curve of complex conormal zeros of a smooth physical Dirichlet wall, a second smooth complex zero wall transverse to the first at a point with \(q_s\ne0\) requires \(\Im(\overline{q_s}q_{ss})=0\). Here \(s\) is the surface geodesic coordinate perpendicular to the critical curve. The conclusion concerns the fluid-side jet alone. In particular the actual example violates a necessary crossing condition at finite order on the very circle where its total and gradient both vanish.

## Proof

**The normalized conormal of the two apertures.** Use the true smooth tori and both aperture asymptotics of the appended construction. At unit radius the frequency \(t\) belongs to \([18/25,39/50]\), the northern opening has geodesic radius \(\epsilon\), and the southern one has radius \(\epsilon\lambda^{1/3}\), \(1/5\le\lambda\le7/10\). The fixed-\(\epsilon\) thickness is chosen before applying the two-parameter zero argument, uniformly small enough for \(o(\epsilon^9)\) accuracy of the actual conormal and its first two meridian derivatives about the equator after radial pullback. This accuracy uses convergence on a fixed smooth spherical patch away from the openings; higher local norms follow by ordinary boundary regularity there. Thus the equatorial complex zero is exact for the smooth positive-thickness body.

Write \(b=\cos\vartheta\) for the observation on that sphere, \(K_t(b)\) for the interior ball's off-diagonal outward conormal Poisson kernel with source at the north pole, and \(K_{\rm eq}(\alpha)\) for its azimuthal average with a source at polar distance \(\alpha\) evaluated at the equator. Let \(R(b,\alpha)\) be the corresponding northern average at observation \(b\), divided by \(K_{\rm eq}(\alpha)\). The southern normalized kernel is \(R(-b,\alpha)\). Write \(Z(b)=K_t(b)/K_t(0)\). Then \(R(b,0)=Z(b)\). Writing \(R=Z+\alpha^2 R_2+O(\alpha^4)\), spherical averaging about the source and the spherical Laplacian on zonal functions give
\[
 R_2(b)=\tfrac14\big[(1-b^2)Z''(b)-2bZ'(b)-Z''(0)Z(b)\big].
\]
In particular
\[
 R_2''(0)=\tfrac14\big[Z''''(0)-6Z''(0)-Z''(0)^2\big].                \tag{1}
\]

**Uniform sign from all angular momenta.** For the ball the interior Dirichlet-to-Neumann multiplier of spherical order \(l\) is \(t j_l'(t)/j_l(t)=l-c_l\), with \(c_l=tj_{l+1}(t)/j_l(t)\). For this frequency interval \(0<c_l<1/4\) uniformly. Indeed the defining alternating power series of the spherical Bessel function divided by \(t^l/(2l+1)!!\) lies between \(1-t^2/[2(2l+3)]\) and 1, by the ratios of consecutive terms. This gives \(c_l\le t^2/(2l+3-t^2/2)<1/4\).

The sequence \(c_l\) has a positive Hausdorff moment representation \(c_l=\int_0^1 v^l\,d\mu_t(v)\). To see this, start with the zero sequence and iterate \(x_l\mapsto t^2/(2l+3-x_{l+1})\). The Bessel three-term recurrence makes \(c\) a fixed point. The iterates are nonnegative and bounded by \(c\), and the map is a strict contraction in sup norm on this order interval since \(t^2/(3-1/4)^2<1\). Each iterate is a moment sequence. Indeed \(a_l=(2l+3)^{-1}=\frac12\int_0^1 v^l\sqrt v\,dv\), shifts correspond to multiplying the measure by \(v\), and products of moment sequences correspond to pushing their product measures forward by multiplication. Expand \(t^2a_l\sum_{m\ge0}(a_l x_{l+1})^m\); the masses sum to a finite number. Weak compactness on \([0,1]\) gives the representation at the limit, of mass \(c_0<1/4\).

Let \(P_v(b)=(1-v^2)(1-2vb+v^2)^{-3/2}\) be the spherical Poisson generating function \(\sum(2l+1)v^lP_l(b)\) (in this single formula \(P_l\) is a Legendre polynomial). Abel regularization of the conormal kernel then yields off the diagonal
\[
 -4\pi K_t(b)=2(2-2b)^{-3/2}+\int_0^1 P_v(b)\,d\mu_t(v).             \tag{2}
\]
In detail, the \(l\) multiplier gives \(\rho\partial_\rho P_\rho\) and the \(c_l\) multiplier gives \(\int P_{\rho v}\,d\mu_t\) before letting \(\rho\uparrow1\). On a band about \(b=0\) the kernels and any fixed number of derivatives in \(b\) converge uniformly under the integral. Distributional uniqueness of the spherical harmonic expansion identifies this smooth off-diagonal limit with the DtN kernel.

Normalize (2) at zero. The result is an average of \((1-u b)^{-3/2}\) over a probability measure on \([0,1]\), with an atom of mass at least \((1/\sqrt2)/(1/\sqrt2+1/4)>1/2\) at \(u=1\). The Laplace term has weight \(1/\sqrt2\); the remaining terms have \(u=2v/(1+v^2)\) and total unnormalized weight at most \(c_0\). Write \(m_j\) for the moments of this probability. Then \(Z'(0)=3m_1/2\), \(Z''(0)=15m_2/4\), and \(Z''''(0)=945m_4/16\). Since \(m_4\ge m_2^2\) and \(m_2\) is uniformly larger than \(1/2\), (1) gives
\[
 4R_2''(0)\ge 45m_2^2-\tfrac{45}{2}m_2>c>0,\qquad Z'(0)>c .
\]
These signs concern the full conormal kernel.

**The complex third-order jet.** Write \(Q(b)\) for the actual pulled-back conormal divided by the northern complex weight \(A_N\) of the appendix. The southern-to-northern weight ratio is \(-1+o(\epsilon^6)\) and \(|A_N|\asymp\epsilon^3\). The appendix's normalized disk moment formula applies also to the real tests \(\partial_b^j R\), \(j=0,1,2\), because these are uniformly smooth polar tests away from the two disks' observation diagonal. Its strictly positive variance constant is denoted \(C_*\). North and south are related by \(b\mapsto-b\). Thus
\[
\begin{aligned}
 Q(0)&=0,&
 \Re Q'(0)&=2Z'(0)+O(\epsilon^2),& \Im Q'(0)&=O(\epsilon^4),\\
 \Re Q''(0)&=O(\epsilon^2),&
 \Im Q''(0)&=\epsilon^4 C_*(\chi_N-\lambda^{4/3}\chi_S)R_2''(0)+o(\epsilon^4).
\end{aligned}
\]
Here \(\chi_N<-9/10\) and \(\chi_S>2/5\) throughout the interval by the rational spherical-pressure certificate in the appendix. The thickness errors are \(o(\epsilon^6)\) after division by \(A_N\). Uniformity of the disk expansion follows equivalently by passing to a convergent parameter subsequence. It follows that \(\Im(\overline{Q'}Q'')<-c\epsilon^4\) for all sufficiently small members of the construction. In the actual unnormalized conormal the absolute value is bounded below by \(c\epsilon^{10}\) in these unit-size coordinates. Multiplication of the conormal by a nonzero scalar and a real local change \(b=b(s)\) preserve nonvanishing, since the Wronskian is multiplied by the scalar's absolute square and by \((b')^3\). Radial pullback changes the conormal by a constant nonzero real factor. Ordinary spatial scaling now gives all prescribed \(k,d\).

**Intrinsic crossing test and the real nodal branches.** Use Euclidean normal distance \(n\) to a smooth wall, and geodesic coordinates \(s,y\) on it, with \(s\) signed distance from the critical curve and \(y\) along it. On the spherical example take \(s\) measured from the equator. The Dirichlet equation on the wall gives
\[
 U_{nn}=-Hq,\qquad U_{nnn}=(H^2-\partial_nH-k^2)q-\Delta_\Gamma q ,
\]
where \(\Delta=\partial_n^2+H_n\partial_n+\Delta_{\Gamma_n}\), \(H=H_0\). Since \(q=0\) along the curve, \(\Delta_\Gamma q=q_{ss}+h q_s\) there, with \(h\) real. In the plane perpendicular to the curve, the leading nonzero homogeneous term of a real quadrature with \(a_\phi=\Re(e^{-i\phi}q_s)\ne0\) is \(a_\phi n s\). In the full chart the leading term is still this one because \(q_y=0\). Any transverse second complex wall through the point must therefore have tangent plane \(s=0\). Indeed every tangent vector of that wall lies in the zero set of \(ns\), and a two-plane contained in two distinct two-planes lies in one of them. Its tangent plane consequently contains the \(n\) direction. For the phase with \(a_\phi=0\) the Hessian of the real total vanishes at the point; its Taylor coefficient on the \(n\) axis of degree three is \(-\Re(e^{-i\phi}q_{ss})/6\). A curve on the transverse wall tangent to the \(n\) axis forces this coefficient to vanish. Since all the Hessian terms of this real quadrature vanish, the same conclusion uses only its one-sided expansion. When \(q_s\ne0\) this gives the stated necessary condition.

For the constructed axisymmetric circle the Wronskian is nonzero, so the exceptional real quadrature has \(b_\phi=\Re(e^{-i\phi}q_{ss})\ne0\). Its cubic term is
\[
                    (b_\phi/6)n(3s^2-n^2).
\]
Its analytic quotient by \(n\) has a nondegenerate indefinite quadratic critical point, giving exactly two transverse analytic branches with tangents \(s=\pm n/\sqrt3\) by the real analytic Morse lemma. For every other real phase the quotient has nonzero derivative \(a_\phi\) in \(s\) at zero, so its unique secondary graph has
\[
 s=\frac{\Re(e^{-i\phi}(q_{ss}+h q_s))}{6\Re(e^{-i\phi}q_s)}\,n^2+O(n^3).
\]
The Wronskian makes this fractional linear function of the real phase line injective away from its pole. Rotation and compactness extend the statements around the entire circle. For the complex total its analytic quotient by \(n\) equals \(q_s s-(q_{ss}+h q_s)n^2/6+O(s^2+|sn|+|n|^3)\). The two coefficients in front of \(s,n^2\) are independent over \(\mathbb R\), giving the upper and lower bounds after shrinking the neighborhood. Finally the global far-field uniqueness of these same finite tori against every original body is proved in the appended construction. No assumption on a competitor's topology is involved.

## Historical scope

The original two-window example supplied \(q=0\), \(q_s\ne0\) on a true physical ring. Its corrected secondary-sheet proof uses propagation through a finite radial interval and leaves the higher branches of the derivative-null phase unspecified. The present conormal-kernel moment calculation tests the complex crossing at the wall itself, gives its finite order and proves the behavior of that phase for the chosen finite bodies. The general original CB conjecture remains open.



# Appendix. Complete physical torus, two aperture moments, certificates, and unrestricted comparison

# Pairwise distinct secondary real phase sheets on a genuine critical wall circle

## Statement

For each fixed \(k>0,\ d\in S^2\) there is a smooth original sound-soft solid torus for which the true coefficient-one plane field has a complete circle of critical zeros on a spherical wall patch. Its conormal has a simple meridional zero on that circle. Write \(q_\vartheta\ne0\) for the meridional derivative at the critical circle. Every phase \(\phi\) satisfying \(\Re(e^{-i\phi}q_\vartheta)\ne0\) has an additional real analytic nodal surface germ meeting the physical wall at a right angle along the whole circle. This derivative test covers all phases modulo \(\pi\) except the unique line on which it vanishes. The higher-order real nodal branches of that remaining phase are left unspecified. **No two different phases modulo \(\pi\) with these germs have the same secondary germ.** The complex zero set close enough to this circle consequently contains just the physical wall in the two-sided analytic continuation. The complete FF4 of the solid determines it against all original competitors, with arbitrary topology and no housing assumption. In particular a common critical circle with the correct crossing angle and real nodal sheets for independent phases can fail the local complex crossing condition itself.

The terms of order four in the disk radius in the normalized interior field distinguish the secondary sheets. All observations and the constructed smooth body concern the original one plane. The two polar test kernels in the proof are real interior Poisson kernels, not additional experiments.

## Proof

We use the fully stated and proved two-window construction and rational polar-pressure inequalities in the appendix. Work in its unit-radius spherical geometry, \(t\in I=[18/25,39/50]\), \(1/5\le\lambda\le7/10\). The physical radii of the two disk openings in these coordinates are \(h_N=\epsilon,\ h_S=\epsilon\lambda^{1/3}\). The material for a fixed positive thickness has its inward equatorial face at \(r=1-\delta\). The reference screen field has interior trace \(w=w_N+w_S\) supported on the disks and \(\|w\|_1=O(\epsilon^3)\). It is axisymmetric, including on each disk. Choose \(\epsilon_j\downarrow0\), and take the positive thickness at each \(j\) as small as desired **uniformly before** the degree argument selecting \(t_j,\lambda_j\) at an actual pressure zero. Besides the estimates of the appendix we can make the actual and screen totals, and inward equatorial derivatives, differ by \(o(\epsilon_j^9)\) in any fixed smooth norm on closed equatorial meridian collars, including the parts inside the ball. When comparing from inside, pull the finite field back by the radial map \(x\mapsto(1-\delta)x\) in the fixed unit ball. On the boundary patch compare radial derivatives of the pulled-back field, so its vanishing at the chosen zero is exact. The stated accuracy follows from the uniform fixed-\(\epsilon\) convergence on compact parameter rectangles in the appendix and ordinary interior/boundary estimates. In particular we can impose this accuracy in \(C^3\) on a fixed angular band about the equator with \(1/2\le r\le1\), as well as on the exterior testing sphere. The two fields vanish on the equatorial face. Division by \(1-r\) preserves the required \(C^1\) accuracy there by integrating the radial derivative. We retain the uniform far bound and the global single-realizer conclusion of the appendix.

### Complex second moments on the individual apertures

Use \(L=N_t^{\rm int}-N_t^{\rm ext,+}\) from the disk equation. Write \(L_{\mathbb R}\) for its real kernel part. Its restriction to real data is real symmetric, has positive principal symbol \(2|\xi|\), and its imaginary kernel is smooth (the two radiation choices have the same local real singular kernel, or use the Green far-field identity for the imaginary DtN part). The interior DtN is real and symmetric below the first eigenvalue. Compress \(L_{\mathbb R}\) to the zero-extended trace space of a single disk of radius \(h\) centered at \(p=N\) or \(S\); denote its inverse by \(S_h\). The Gårding estimate and small-support Sobolev estimate of the appendix give coercivity there and \(\|S_h f\|_1\le Ch^3\|f\|_\infty\), uniformly in \(t\). On each disk the true trace solves exactly
\[
   w_p=S_h f_p,\qquad
   f_p=g_t-L_{p,-p}w_{-p}-i(\Im L)_{p,p}w_p .
\]
The off-diagonal kernel between the two distinct polar neighborhoods and the same-disk imaginary kernel are smooth, uniformly in \(t\). Thus on a fixed neighborhood of \(p\), \(f_p-g_t=O(\epsilon^3)\) in every fixed smooth norm, by the trace \(L^1\) bound. Rotation invariance and smoothness give, in the polar distance \(\alpha\) from this pole,
\[
 f_p(\alpha)/f_p(0)=1+\beta_p\alpha^2+\alpha^4R_p(\alpha),\qquad
 \beta_p-\frac{g_{t,p,2}}{g_t(p)}=O(\epsilon^3),
\]
where \(g_{t,p,2}\) is the coefficient of \(\alpha^2\) in \(g_t\). All remainders are uniformly bounded; the polar values stay separated from zero.

In addition to (2) of the appendix the actual sphere pressures satisfy
\[
 \chi_N(t):=\Im(g_{t,N,2}/g_t(N))<-9/10,\qquad
 \chi_S(t):=\Im(g_{t,S,2}/g_t(S))>2/5                               \tag{1}
\]
throughout \(I\). In the Legendre expansion of \(g_t\), the coefficient of \(\alpha^2\) at the pole is obtained by multiplying each polar term by \(-\ell(\ell+1)/4\). This is the Taylor formula for \(P_\ell(\pm\cos\alpha)\). The appended certify_polar_pressure_phase_curvature.py verifies (1) by rational interval arithmetic with the same spherical Hankel recurrence. For terms \(\ell\ge14\) the real-part lower bound \(10^{13}2^{\ell-14}\) for \(H_\ell\) from the appendix applies. The *upper bounds* on consecutive curvature terms then have ratio \((2\ell+3)(\ell+2)/(2(2\ell+1)\ell)\le (31/29)(16/14)/2<2/3\). This yields the stated all-mode enclosure, also sufficient for the undifferentiated sums.

Let \(K(\alpha)\) be the azimuthal average on the polar ring of radius \(\alpha\) of the interior outgoing-in-radius conormal Poisson kernel evaluated at the equatorial point on the unit sphere. Here “outgoing-in-radius” denotes solely the outward unit normal of the bounded ball in this real kernel. Reflection makes \(K(\alpha)\) the same at the two poles. It is real and smooth there, \(K(0)<0\). Define
\[
 A_p=\int_{O_p}K(\alpha)w_p\,dS,\qquad
 \mu_p[T]= A_p^{-1}\int_{O_p} K(\alpha)T(\alpha)w_p\,dS .
\]
The leading disk limit gives \(|A_p|\asymp\epsilon^3\), uniformly, since both weights and polar pressures stay bounded away from zero. The screen conormal at the equator is \(A_N+A_S\), so the exact actual zero and the thickness choice give \(A_N+A_S=o(\epsilon^9)\).

For real smooth even \(T(\alpha)=T_0+T_2\alpha^2+O(\alpha^4)\) in a compact smooth family the means satisfy
\[
 \Re\mu_p[T]=T_0+O(h^2),\qquad
 \Im\mu_p[T]= h^4 c_0\,\chi_p(t) T_2 +o(h^4),                       \tag{2}
\]
uniformly also on convergent parameter sequences. We give the calculation to keep the complex phase and the smoothing terms separate. Put
\[
 M_{mn}=\langle |y|^{2m},S_*|y|^{2n}\rangle_{B_1},\quad m,n=0,1,
 \qquad S_*=(2|D_y|)^{-1}_{B_1},
 \qquad c_0=\frac{M_{11}M_{00}-M_{10}^2}{M_{00}^2}>0 .
\]
Here \(S_*\) is the positive real inverse tested in the zero-extension trace space of the unit disk. Strict positivity of its Gram determinant follows because \(1\) and \(|y|^2\) are linearly independent as functionals on that space. The one-disk blow-up proof in the appendix gives
\[
 h^{-3-2m-2n}\int\alpha^{2m}S_h(\alpha^{2n})\,dS\longrightarrow M_{mn}.
\]
Indeed the geodesic coordinate rescaling sends \(\alpha/h\) exactly to \(|y|\) on the unit disk, and its weak limit with polynomial right-hand side is the same coercive disk operator. The estimates are uniform under \(t\) in \(I\).

Remove the scalar \(f_p(0)\) from both numerator and denominator. Set \(D_0=\int K S_h1,\ D_1=\int K S_h(\alpha^2)\), \(N_0=\int K(T-T_0)S_h1,\ N_1=\int K(T-T_0)S_h(\alpha^2)\). These numbers are real; \(D_0\asymp h^3\) in absolute value, \(D_1,N_0=O(h^5)\) and \(N_1=O(h^7)\). In \(\mu_p[T]-T_0\) the numerator is \(N_0+\beta_p N_1+O(h^9)\) and the denominator is \(D_0+\beta_p D_1+O(h^7)\). The remainders use the above \(L^\infty\)-to-\(L^1\) bound. Its imaginary part equals
\[
       \Im\beta_p\,\big(N_1/D_0-N_0D_1/D_0^2\big)+O(h^6).
\]
The disk limits, \(K(\alpha)=K(0)+O(\alpha^2)\) and the coefficient \(T_2\) now give (2). In particular no rate of convergence of the real disk inverse beyond its leading limit is being used.

### The secondary real surface and its complementary phase

Use the northern and southern interior Poisson kernels of the unit ball, and write
\[
 T_p(x,\alpha)=
   \frac{\operatorname{avg}_\varphi P_t(x,\omega_p(\alpha,\varphi))}
        {(1-r)K(\alpha)},\qquad x=(r,\vartheta)
\]
in axisymmetric meridian variables near the equator \(1/2\le r\le1\). Division by \(1-r\) extends smoothly up to the boundary in this band, since the poles are far from the band and the Poisson kernel has zero trace there. The same is true of meridional derivatives. All quantities in this test are real. If \(\mathcal V_j\) denotes the **actual** interior physical field pulled back as above and divided by \((1-r)A_N\), then
\[
 \mathcal V_j(x)=\mu_N[T_N(x,\cdot)]-\mu_S[T_S(x,\cdot)]+o(\epsilon_j^4)
\]
uniformly in the band, also with one meridian derivative. Indeed one uses the exact interior Poisson representation of the screen solution and \(A_S/A_N=-1+o(\epsilon_j^6)\). The thickness errors after division by \(A_N\) are \(o(\epsilon_j^6)\).

Its real part is uniformly \(O(\epsilon_j^2)\)-close in \(C^1\) there to
\[
 B_t(x)=\frac{P_t(x,N)-P_t(x,S)}{(1-r)K(0)} .
\]
This function vanishes at the equator and its meridional derivative there is bounded away from zero on \(1/2\le r\le1\), uniformly for \(t\in I\). For \(r<1\) this follows by the boundary point lemma on the flat plane for the positive northern half-ball kernel; at \(r=1\) it follows from the mixed derivative in the appendix. Thus the real zero of \(\mathcal V_j\) near the equator is a unique graph \(\vartheta_j(r)=\pi/2+O(\epsilon_j^2)\) through the equatorial wall point for \(1/2\le r\le1\). The graph is real analytic, including near the spherical face by the local analytic Dirichlet continuation. Its underlying real quadrature depends on the harmless constant phase of \(A_N\).

Suppose infinitely many of the chosen smooth bodies had a second coincident germ for two independent real phases. Both quadratures would vanish there, hence so would the complex total. The germ would lie on the above unique secondary real graph; in the full rotation-symmetric local chart it is that graph. By real analyticity the imaginary part of \(\mathcal V_j(r,\vartheta_j(r))\) would then vanish on the entire radial interval, including its interior. Pass to a subsequence \(t_j\to t_*,\lambda_j\to\lambda_*\). Apply (2), use reflection symmetry \(T_{N,2}(r,\pi/2)=T_{S,2}(r,\pi/2)\) for the coefficients in \(\alpha\), and use \(\vartheta_j(r)\to\pi/2\). Dividing the complementary phase by \(\epsilon_j^4\) gives on each \(1/2<r<1\)
\[
 0=c_0\big(\chi_N(t_*)-\lambda_*^{4/3}\chi_S(t_*)\big)
                         T_{N,2}(r,\pi/2;t_*).                        \tag{3}
\]
The coefficient before \(T_{N,2}\) is nonzero by (1).

This last test cannot vanish identically on the radial interval. The angular second coefficient of the circle average of a smooth sphere function about its pole is one fourth of its spherical Laplacian there, by the geodesic Taylor expansion and circle averaging. Hence identical vanishing of \(T_{N,2}\) gives, by real analyticity on the open equatorial radius, for every \(0<r<1\),
\[
  (\Delta_{p,S^2} P_{t_*})(r,\pi/2;N)
              = c\,P_{t_*}(r,\pi/2;N),\qquad c=4K_2/K(0),
\]
where \(K_2\) is the second coefficient of \(K\). At the center \(P_{t_*}(0,p)\) is independent of \(p\) and positive, so \(c=0\). In the spherical harmonic expansion of this ball Poisson kernel, its degree-two term on this radius is \(5j_2(t_*r)P_2(0)/(4\pi j_2(t_*))\). All denominators are nonzero by the subcritical Dirichlet gap. Taking \(\Delta_{p,S^2}\) kills the constant term, the odd degrees are zero on the equatorial radius, and the degree-two term contributes a nonzero coefficient of \(r^2\) since \(P_2(0)=-1/2\). Terms of higher even degrees vanish to order at least four at the center. This contradicts (3).

It follows that all sufficiently late true bodies in this construction have distinct secondary germs for any two independent phases admitting them. Moreover the normalized complex quotient by its radial wall factor has a nondegenerate real zero graph near the critical circle. The analytic imaginary part restricted to that graph is an axisymmetric function of the single radial variable, vanishes at the wall, and is nonidentically zero by the same argument. Its zeros are isolated; in a sufficiently small two-sided neighborhood the only zero of that quotient on the real graph is the circle itself. Multiplication back by \(1-r\) gives precisely the physical wall as complex zero set in this neighborhood, including the analytic continuation through it. Scaling to the preassigned \(k,d\) and the unrestricted uniqueness follow from the appendix.



# Appendix A. Exact curvature certificate with its interval dependency in Appendix B

```python
"""Exact signs of the angular phase curvatures of the two true polar pressures."""
from fractions import Fraction as F
from certify_opposite_polar_pressures import (
    add, neg, inv, mul, point, cadd, cneg, cscale, cmul, recip,
)

def phase_curvatures(t):
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    powers = (one, zero)
    g = [(zero,zero),(zero,zero)]
    curvature = [(zero,zero),(zero,zero)]
    for ell in range(14):
        term = cscale(point(2*ell+1),cmul(powers,recip(prev)))
        for p,sign in enumerate((1, (-1)**ell)):
            signed = term if sign == 1 else cneg(term)
            g[p] = cadd(g[p],signed)
            curvature[p] = cadd(curvature[p],cscale(point(-F(ell*(ell+1),4)),signed))
        powers = (neg(powers[1]),powers[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur),cneg(prev))
        prev,cur = cur,nxt
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    # From ell=14 onward 1/|H_ell| <= 1/(10^13*2^(ell-14)).
    # The ratio of successive cubic numerator factors is <= (17/14)^3 < 2.
    # The sharper elementary ratio bound below gives a rational geometric sum.
    a = F(29*14*15,4)
    ratio = F(31,29)*F(16,14)/2
    assert ratio < F(2,3)
    tail = 3*a/F(10**13)
    err=(-tail,tail)
    result=[]
    for h,b in zip(g,curvature):
        h=cadd(h,(err,err))
        b=cadd(b,(err,err))
        result.append(cmul(b,recip(h))[1])
    return result

if __name__ == "__main__":
    for j in range(720,780):
        n,s=phase_curvatures((F(j,1000),F(j+1,1000)))
        assert n[1] < -F(9,10) and s[0] > F(2,5)
    print("On [18/25,39/50], Im(g_N,2/g_N)<-9/10 and Im(g_S,2/g_S)>2/5.")


```

# Appendix B. Complete physical critical-circle construction, first certificate and disk proof

# A complete circle of critical wall points on a uniquely determined single-plane obstacle

## Statement

For every preassigned \(k>0,\ d\in S^2\) there is a genuine smooth bounded three-dimensional sound-soft material \(B\) of revolution about \(d\), diffeomorphic to a solid torus, with connected smooth one-sided full wall and connected own exterior. Its true total \(U_B=e^{ikd\cdot x}+s_B\) has vanishing normal derivative along an entire circle on an open spherical portion of its wall. At every point of that circle the meridional derivative of this complex conormal is nonzero. In particular the total and its whole gradient vanish all around the circle, with a nonzero mixed normal-meridional second derivative. Whenever the real quadrature of the nonzero meridional conormal derivative is nonzero, the corresponding real quadrature of the total has a second analytic nodal surface germ crossing the spherical wall orthogonally along the complete circle. The behavior of a phase for which this derivative vanishes is not specified. Agreement of these second germs for independent phases is not assumed.

At this same frequency and direction the full complex FF4 of \(B\) uniquely determines it against **all** original smooth CB competitors of any size or topology, allowing bounded components of the joint fluid. One can arrange \(B\subset B_{(4/5)/k}(0)\) and
\[
                 \sup_{k|x|\ge2}|s_B(x)|<1.                           \tag{1}
\]
Thus the wall condition at a full circle that an exposed transverse crossing would require can occur for the actual prescribed plane on a single-realizer obstacle.

## Proof

We first keep the comparison sphere of radius one and vary the dimensionless wave number \(t\) in \(I=[18/25,39/50]\). Rotate the axis to \(d\). Let \(N,S\) be its two poles and \(y\) a point of its equator, of polar angle \(\vartheta=\pi/2\). Let \(g_t\) be the outer radial derivative of the genuine solid ball total for the plane \(e^{itd\cdot x}\). We will use a shell with two polar windows and evaluate the field on its *inward* equatorial face.

### Relative phases of the two polar illuminations

On \(I\), \(g_t(S)\ne0\) and \(z(t)=g_t(N)/g_t(S)\) satisfies
\[
 -\tfrac12<\Re z(t)<-\tfrac3{10},\qquad
 \Im z(18/25)>\tfrac3{100},\quad \Im z(39/50)<-\tfrac4{100}.         \tag{2}
\]
Here is an exact certificate. The Wronskian \(j_\ell y_\ell'-j_\ell'y_\ell=1/t^2\) in the spherical expansion gives a common factor \(e^{-it}\) times the two absolutely convergent sums
\[
 S_\pm=\sum_{\ell=0}^\infty (2\ell+1)i^\ell(\pm1)^\ell/H_\ell,
 \quad H_0=1,\quad H_1=t^{-1}-i,\quad
 H_{\ell+1}=(2\ell+1)H_\ell/t-H_{\ell-1}.
\]
Indeed \(H_\ell=it e^{-it}h_\ell^{(1)}(t)\). The supplied exact rational interval calculation encloses the terms \(0\le\ell\le13\) on sixty intervals of length \(1/1000\), and separately at the two endpoints. On every interval it establishes \(\Re H_{14}>10^{13}\), \(\Re H_{15}>2\Re H_{14}\) uniformly (using the upper bound for the right side). Because \((2\ell+1)/t>3\) thereafter, the real parts at least double at every further step. The full truncation error in either sum is at most \((4\cdot14+6)/10^{13}\), by the geometric bound for the terms \(2\ell+1\). The complex reciprocals use a strictly positive interval lower bound for the squared modulus including for \(S_-\). All operations and the output inequalities (2) are reproduced in certify_opposite_polar_pressures.py, appended below. No floating-point zero or assumption of a simple crossing is used. The Wronskian and the spherical Hankel formulas are also recorded in [DLMF §§10.49–10.50](https://dlmf.nist.gov/10.50).

### Pressure inside the two windows

In the unit ball at \(t\in I\) the homogeneous Dirichlet eigenvalue gap is uniform, because the first eigenvalue is \(\pi^2\). Denote its Poisson kernel by \(P_t(x,p)\), so the free interior solution for smooth boundary data \(v\) is \(\int P_t(x,p)v(p)\,dS(p)\). Write \(K_t(y,p)=\partial_{\nu_y}P_t(y,p)\) off the boundary diagonal, with radial outward normal. Then
\[
  K_t(y,N)=K_t(y,S)\ne0,\qquad
  \partial_\vartheta K_t(y,N)=-\partial_\vartheta K_t(y,S)\ne0 .     \tag{3}
\]
The kernel is smooth off the diagonal and depends smoothly on \(t\). For completeness, \(P_t(x,N)>0\) in the ball, by the positive Dirichlet Green function below the first eigenvalue and the boundary point lemma at the boundary pole in its second variable. At a different boundary point its normal derivative is strictly negative by the same lemma. Reflection gives the first equality. In the northern half-ball \(H=P_t(\cdot,N)-P_t(\cdot,S)\) is strictly positive. Indeed its Green function is the Dirichlet ball Green function minus its reflected source; the positive Poisson kernel of the half-ball at \(N\) is its derivative in that source, giving just this difference. The reflection in the equatorial plane preserves the operator and the spherical face. Equivalently use positive approximations of the point datum in the northern half-ball. The plane and the spherical wall both have zero trace for \(H\) near their orthogonal intersection.

This axisymmetric field is analytic near the equator up to and through the sphere by analytic elliptic boundary regularity with zero Dirichlet data, away from both poles. In cylindrical meridian coordinates near \(y\) the equation is elliptic with Euclidean Laplacian principal part and smooth lower-order terms (the cylindrical radius is nonzero). The first nonzero homogeneous Taylor term is a nonzero harmonic polynomial in the two meridian variables, vanishes on the two perpendicular tangent rays, and is nonnegative inside their quadrant. It has degree exactly two: a nonconstant homogeneous harmonic polynomial vanishing on both rays is a multiple of \(r^m\sin(m\theta)\) for positive even \(m\) in suitable orthonormal axes, and every \(m\ge4\) changes sign in the quadrant. A constant term is excluded by zero trace. The linear or constant case also cannot vanish on two perpendicular directions without vanishing identically. Thus the mixed derivative normal to the two walls is nonzero, yielding the second assertion in (3) by reflection. Compactness of \(I\) makes the nonzero absolute lower bounds in (3) uniform.

Remove open geodesic disks of radii \(\epsilon,\ \epsilon\lambda^{1/3}\) about \(N,S\) from the unit sphere, with \(1/5\le\lambda\le7/10\). The remaining connected screen has connected fluid. For its physical total the Dirichlet trace \(w\) on the sphere is supported on the two openings, and the interior field is exactly the interior Poisson extension of \(w\). In the common radial normal the interface equation on the disks is
\[
     (N^{\rm int}_t-N^{\rm ext,+}_t)w=g_t .
\]
The restricted trace has zero extension in \(H^{1/2}\), and the equality is in the weak disk pairing. The two-window rescaling in the appended proof applies with the empty interior core and no eigenmode. In this case the interior Poisson map is the ordinary resolvent of the ball with no pole; the proof of the disk inverse is entirely on the outer wall and needs no core. Its principal symbol is \(2|\xi|\). In particular for every smooth test \(v\)
\[
 \epsilon^{-3}\int v w\,dS \longrightarrow
      c_*\big(v(N)g_t(N)+\lambda v(S)g_t(S)\big),\qquad c_*>0,       \tag{4}
\]
with \(\|w\|_{H^{1/2}}=O(\epsilon^{3/2})\), \(\|w\|_{L^1}=O(\epsilon^3)\). All these statements hold uniformly on \(I\) and the indicated compact \(\lambda\) interval and for tests in compact smooth families. Indeed along convergent parameter sequences the lower-order operators and elliptic bounds remain bounded, the two disk radii divided by \(\epsilon\) stay uniformly positive, and the rescaled equations on their individual unit disks have the same unique limits from the appended proof. The input functions \(g_t\) converge smoothly. The compact-parameter conclusion follows by the subsequence criterion.

Let \(q_\epsilon\) be the outward radial derivative of the interior field on an equatorial arc of the unit sphere. Apply (4) to \(K_t(y,\cdot)\) and its meridional derivative, multiplying by a cutoff equal to one on both polar caps and supported away from the equatorial arc. The exact Poisson expression for \(q_\epsilon\) uses precisely those tests. Write \(K=K_t(y,N),\ K'=\partial_\vartheta K_t(y,N)\). At the equator one obtains the uniform limits
\[
 \epsilon^{-3}q_\epsilon=c_*K\,(g_t(N)+\lambda g_t(S))+o(1),\qquad
 \epsilon^{-3}\partial_\vartheta q_\epsilon
       =c_*K'\,(g_t(N)-\lambda g_t(S))+o(1).                         \tag{5}
\]
In the exterior, the trace \(w\to0\) gives convergence to the true solid-ball total in every local free exterior smooth norm, uniformly in these parameters.

### Finite smooth materials and an exact complete critical circle

At each fixed \(\epsilon\), thicken the connected annular screen into a shell of width tending to zero, symmetric about the axis and rounded at its two rims. For instance use parallel concentric faces at \(1-\delta,1+\delta\) outside small collars of the rims and round in the meridian plane inside \(O(\delta)\) of each edge, with a smooth fixed rounding profile and monotone smooth transitions. The equatorial faces remain exactly spherical and both polar openings remain open. The solid is diffeomorphic to a solid torus: it is a rounded thickening of an annulus. It has one complete connected smooth wall, one connected material and a connected own exterior. Smooth rim transport gives continuous dependence on \(\lambda\) over the chosen compact interval. Take \(\delta\) small enough that \(t(1+\delta)<4/5\) uniformly.

For \(\delta\to0\) at fixed \(\epsilon\), the corresponding hard spaces converge in the Mosco sense to the closed screen space. One can include the screen mid-surface away from vanishing rim collars throughout the construction. Weakly bounded hard tests have zero trace on each compact interior subpatch of this surface; the two smooth rims are Newtonian polar by logarithmic tube cutoffs. Density of smooth tests missing the compact screen gives strong recovery by geometric confinement. Along any convergent sequence of \(\lambda\)'s, smooth diffeomorphisms between the nearby rims fix the equator and reduce to the same argument. On an enclosing sphere the outgoing Dirichlet-to-Neumann formulation has a Gårding bound with compact error, and its limiting homogeneous equation has only zero solution by connectedness, Rellich and continuation. Normalization and the recovery tests therefore bound all physical solutions at this fixed \(\epsilon\), and identify their weak \(H^1\) and strong \(L^2\) limits with the screen solution. Testing against the total minus a strong recovery sequence gives strong local \(H^1\) convergence. This argument also works as \(t,\lambda\) tend to any limiting point of the parameter rectangle. Interior elliptic boundary estimates upgrade convergence on the inward equatorial face, parametrized by its polar angle, to smooth convergence of radial derivatives and their meridian derivatives: flatten the concentric faces by smooth maps tending to identity in a fixed equatorial chart, use zero Dirichlet data there, the uniform local \(H^1\) bounds and successively smaller charts. Consequently these convergences are uniform on the compact parameter rectangle. The common free outer collar similarly gives smooth convergence there.

Let \(q_{\epsilon,\delta}\) be radial pressure on the true inner face. The outward material normal on this face has the opposite sign, which leaves its zero and first tangential nonvanishing unchanged. Normalize \(q_{\epsilon,\delta}\) by the nowhere-zero complex number \(\epsilon^3 c_* K g_t(S)\). By first taking small \(\epsilon\), and then small positive \(\delta\) at fixed \(\epsilon\), the resulting continuous map on the rectangle is uniformly as close as desired to \(z(t)+\lambda\). By (2), the real part has opposite strict signs on \(\lambda=1/5\) and \(\lambda=7/10\), and the imaginary part has opposite strict signs on the two \(t\)-ends. The intermediate value theorem in two dimensions (Poincaré–Miranda, equivalently degree on this rectangle) gives a zero of the **actual** complex pressure. The derivative in (5) remains nonzero there: at a root, \(z(t)+\lambda=o(1)\) while \(\lambda\ge1/5\), so \(z(t)-\lambda\) stays away from zero. Use the uniform lower bounds for \(K'\) and \(g_t(S)\) and the stated convergence also for \(\partial_\vartheta q_{\epsilon,\delta}\). These statements hold at every such zero for sufficiently small widths in this order. Rotational symmetry of the body and of the true plane makes the whole equatorial circle on the same true inward face a critical circle.

On its open spherical face the actual total admits an analytic local continuation through the wall. Divide it by \(r-(1-\delta)\); its quotient is analytic and has boundary value \(q_{\epsilon,\delta}\). At a pressure zero, the radial derivative of the quotient is zero because \(\partial_r^2 U_B=-2\partial_r U_B/r\) on the zero spherical face. Its meridional derivative is nonzero by (5). For a real quadrature with nonzero meridional derivative the implicit function theorem gives its unique second surface germ, of revolution about the axis, with normal tangent to the spherical face there. The two surfaces meet orthogonally. Compactness and rotation give the germ along the full circle.

### Global uniqueness against unrestricted original competitors

We give explicit control of the scattering away from the small reference ball. Temporarily measure distances in units \(1/k\) so that the reference radius is \(t\le4/5\), the comparison wave number is one, and \(r\) below is dimensionless. For the sound-soft ball the absolute scattered amplitude at \(r\ge2\) is bounded above by
\[
 \sum_{\ell\ge0}(2\ell+1)\frac{|j_\ell(t)|}{|h_\ell^{(1)}(t)|}
                          |h_\ell^{(1)}(r)|.
\]
Here \(|P_\ell|\le1\) on the real sphere. For \(\ell\ge1\), the same recurrence as above and \(0<t<1\) give
\(\Re H_\ell\ge 2^{\ell-1}(\ell-1)!/t^\ell\): the real parts start increasing, and the next real part is at least \(2\ell/t\) times the current one for \(\ell\ge1\). Also \(|j_\ell(t)|\le t^\ell/(2\ell+1)!!\) by the alternating series. For \(r\ge2\) use the finite spherical Hankel polynomial with coefficients \(A_{\ell m}=(\ell+m)!/(2^m m!(\ell-m)!)\) and \(|e^{ir}|=1\). Since \(A_{\ell,\ell-j}/A_{\ell,\ell}\le1/j!\), bounding each inverse power at \(r=2\) gives
\[
 |h_\ell^{(1)}(r)|\le (2\ell-1)!!\, e^2 /2^{\ell+1}.
\]
The monopole contributes at most \(t/2\). For degree one use \(|h_1^{(1)}(r)|\le1/2+1/4\) and \(1/|h_1^{(1)}(t)|\le t^2\), obtaining at most \(3t^3/4\). The sum at degrees \(\ell\ge2\) is bounded above by \(e^2 t^3(\exp(t^2/4)-1)/4\) by the preceding factorial bounds. Since \(e^2<8\) and \(\exp(4/25)-1<1/5\), the total is at most \(618/625<1\).

The exterior fields of the two-window screens and the thin smooth bodies tend to the respective ball fields on a common free sphere, for instance radius \(3/2\) in the earlier unit-radius coordinates, with both Cauchy traces. This follows in the first limit from the exterior Poisson map of the small trace, and in the second from the uniform strong convergence and exterior elliptic estimates. The outgoing Green representation from that sphere gives uniform convergence of scattered differences on the **entire** region \(t|x|\ge2\) in the unit-radius coordinates, since the kernel and its first derivatives there are uniformly bounded for \(t\in I\), at a fixed separation from the integration sphere. Take the parameters sufficiently small, uniformly before the exact zero is selected, to retain the strict inequality (1).

Return to the original prescribed \(k\) by multiplying all unit-radius coordinates of the chosen true body by \(t/k\). The coefficient-one incident field and the Dirichlet, radiation, critical-circle and nonzero derivative properties transform exactly. For any original competitor \(A\) with the same complete FF4, both totals equal on the unbounded common fluid by Rellich. If \(A\) had a farthest point of radius at least \(2/k\), approach that wall point along its outward radial ray from infinity. The ray is free of both bodies and the true \(B\)-field cannot vanish at its endpoint by (1), whereas the true \(A\)-total has zero wall trace. Thus both candidates lie in the ball of radius \(2/k\). Distinct original bodies in such a housing would have a nonempty bounded component of either own exterior minus the closure of the unbounded common exterior; to see existence, take an interior point of one material lying in the other's fluid, interchanging labels if needed. Smooth one-sided distinct solids have such an open difference. This chamber lies in the housing. The corresponding matched total restricts to a nontrivial Dirichlet \(k^2\)-eigenfunction there. Indeed its traces vanish on its own wall and on the exposed common exterior boundary of the other wall, by equality on the unbounded common fluid. Truncation of each real quadrature away from zero gives compactly supported \(H^1\) approximants on the chamber, proving the zero-trace assertion at arbitrary seams. At least one quadrature is nonzero there by continuation in the connected own exterior and the incident wave at infinity. Zero extension to the housing contradicts its first Dirichlet eigenvalue \((\pi k/2)^2>k^2\). This argument uses no prior restriction on the location of a competitor or on hidden joint fluid.



# Appendix A. Executable rational interval certificate

```python
"""Rational interval enclosure of the two true polar pressures of a sound-soft ball."""
from fractions import Fraction as F

def point(x):
    x = F(x)
    return (x, x)

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def neg(x):
    return -x[1], -x[0]

def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)

def inv(x):
    assert x[0] > 0 or x[1] < 0
    return 1/x[1], 1/x[0]

def sq(x):
    return (F(0) if x[0] <= 0 <= x[1] else min(a*a for a in x),
            max(a*a for a in x))

def cadd(z, w):
    return add(z[0], w[0]), add(z[1], w[1])

def cneg(z):
    return neg(z[0]), neg(z[1])

def cscale(x, z):
    return mul(x, z[0]), mul(x, z[1])

def recip(z):
    return cscale(inv(add(sq(z[0]), sq(z[1]))), (z[0], neg(z[1])))

def cmul(z, w):
    return (add(mul(z[0], w[0]), neg(mul(z[1], w[1]))),
            add(mul(z[0], w[1]), mul(z[1], w[0])))

def polar_ratio(t):
    # H_l = i*t*exp(-it)*h_l^(1)(t), and R*g has common factor exp(-it).
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    north = south = (zero, zero)
    power = (one, zero)
    nmax = 13
    for ell in range(nmax+1):
        hl = prev
        term = cscale(point(2*ell+1), cmul(power, recip(hl)))
        north = cadd(north, term)
        south = cadd(south, term if ell%2 == 0 else cneg(term))
        power = (neg(power[1]), power[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur), cneg(prev))
        prev, cur = cur, nxt
    # Re H_{nmax+1} positive; the recurrence gives at least doubling thereafter.
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    tail = F(4*(nmax+1)+6,10**13)
    err = (-tail,tail)
    north, south = cadd(north,(err,err)), cadd(south,(err,err))
    return cmul(north,recip(south))

def certify():
    # Grid includes both endpoints. Bounds use only exact rational arithmetic.
    left, right = 720, 780
    for j in range(left,right):
        ratio = polar_ratio((F(j,1000),F(j+1,1000)))
        assert -F(1,2)<ratio[0][0]<=ratio[0][1]<-F(3,10)
    lo = polar_ratio(point(F(left,1000)))[1]
    hi = polar_ratio(point(F(right,1000)))[1]
    assert lo[0] > F(3,100) and hi[1] < -F(4,100)
    print("Re(g_N/g_S) in (-1/2,-3/10) throughout [18/25,39/50].")
    print("Im(g_N/g_S) > 3/100 at 18/25 and < -4/100 at 39/50.")

if __name__ == "__main__":
    certify()


```

# Appendix B. Full proof of the disk limit

# Small openings at the actual shell frequency and the single-plane test for two nested solids

## Statement

Fix the original \(k>0\), \(d\in S^2\) and the unit incident plane \(p_d=e^{ikd\cdot x}\). Let \(C\Subset D\) be any two original bounded smooth sound-soft materials with connected material, complete smooth one-sided wall and own exterior, of arbitrary topology. Use FF4, with scattered field \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Write \(\Gamma=\partial D,\ \Omega=D\setminus\bar C\), and use the normal \(\nu\) from \(D\) into its exterior on \(\Gamma\). Fix a real \(L^2(\Omega)\)-orthonormal basis \(\phi_1,\ldots,\phi_m\) of the Dirichlet eigenspace at \(k^2\), allowing \(m=0\). Put \(q_l=\partial_\nu\phi_l\) on \(\Gamma\), and let \(g_e=\partial_\nu U_D(k,e)\) be the true Dirichlet conormal of \(D\) for the plane in direction \(e\).

Fix distinct \(x_i\in\Gamma\) and positive radii \(r_i\), \(1\le i\le J\), \(J\ge1\). Let \(Q_{il}=q_l(x_i)\), \(W=\operatorname{diag}(r_i^3)\), \(G_e=(g_e(x_i))_{i=1}^J\), and assume \(\operatorname{rank}Q=m\). Denote by \(P_Q\) orthogonal projection in the Hermitian inner product with weight \(W\) onto the complex range of \(Q\); for \(m=0\) set \(P_Q=0\). Excise the relatively open geodesic disks of radii \(\epsilon r_i\) centered at these points from the closed surface \(\Gamma\) and call their union \(O_\epsilon\). Take the hard compact set \(K_\epsilon=\bar C\cup(\Gamma\setminus O_\epsilon)\). For small \(\epsilon>0\) its fluid is connected. There is a universal constant \(c_*>0\), defined below independently of \(k\) and the shapes, such that
\[
 \epsilon^{-3}\big(F_{K_\epsilon}(k,d;\theta)-F_D(k,d;\theta)\big)
 \ \longrightarrow\ 
 c_* \sum_{i=1}^J r_i^3 g_{-\theta}(x_i)
       \big((I-P_Q)G_d\big)_i .                                      \tag{1}
\]
The convergence is uniform in \(d\) in each fixed \(C^a\) observation norm. The inner physical total on compact subsets of \(\Omega\) converges to the shell eigenfunction whose coefficients solve the weighted least-squares fit of \(G_d\) by \(Q\), including zero when \(m=0\). No frequency detuning is made, also at multiple resonances.

The right side of (1) is zero on any positive-area observation aperture exactly when \(G_d\in\operatorname{ran}Q\). The original comparison has the following equivalent condition at its one prescribed plane:
\[
 F_C(k,d)=F_D(k,d)
 \quad\Longleftrightarrow\quad
 \|F_{K_\epsilon}(k,d)-F_D(k,d)\|_{L^2(P)}=o(\epsilon^3)
 \text{ for every full-rank array of at most }m+1\text{ openings}       \tag{2}
\]
for any fixed measurable \(P\subset S^2\) of positive area. If the two original columns agree the auxiliary columns coincide exactly for every nonempty opening array, without a rank requirement. When they differ, \(m\) points can first be chosen independently of the incidence to identify all the shell modes, and one additional point witnesses a nonzero coefficient in (1). At \(m=0\) only the additional point is needed. When \(m>0\) and \(J=m\) with full rank, the leading discrepancy vanishes for **every** \(d\), even without any original match.

For each fixed array there also exist genuine connected, positive-volume, smooth original solids \(B_\epsilon\), with connected complete wall and own exterior, whose normalized column differences have exactly the limit (1). They may be chosen independently of \(d\) with \(\sup_d\|F_{B_\epsilon}(k,d)-F_{K_\epsilon}(k,d)\|_{L^2(S^2)}\le\epsilon^4\). Consequently (2) has the identical asymptotic test with these smooth families for its respective arrays. A supercubic small error for an insufficient set of openings is compatible with distinct original columns.

## Proof

The shell is connected. Each component can be reached from the connected inner collar of \(\Gamma\) by following paths in the own exterior of \(C\) to their first approach to the outer boundary. A nonempty opening then joins the shell and the exterior of \(D\). Hard scattering for the compact material and the remaining two-sided smooth screen is understood in the variational zero-trace space. The free-sphere outgoing formulation is Fredholm by a Gårding inequality and compact embedding. A homogeneous solution is zero in the connected fluid by Rellich and continuation, hence zero as an energy field. Equivalently the interface construction below gives the unique physical solution.

We recall the interface operators. Use \(N^+\) for the exterior outgoing Dirichlet-to-Neumann map on \(\Gamma\), in the stated material normal. In the shell use zero data on \(\partial C\). At \(k^2\), an outer trace \(w\) extends as a homogeneous interior solution precisely when \(\int_\Gamma q_l w=0\) for all \(l\). With these conditions choose its unique solution orthogonal in \(L^2\) to the eigenspace and denote its outer derivative by \(N^0 w\). Extend \(N^0\) to arbitrary traces by taking the constant term of the interior Dirichlet-to-Neumann map in the spectral parameter \(\lambda\) at \(k^2\). To see the compatibility and normalization, Green subtraction for the Dirichlet solution with trace \(w\) at \(\lambda\) gives \((\lambda-k^2)(u(\lambda),\phi_l)=\int_\Gamma wq_l\). Removing the finite-rank pole leaves the orthogonal solution on compatible data. Interior elliptic boundary factorization gives the principal symbol \(+|\xi|_\Gamma\) and the exterior map has symbol \(-|\xi|_\Gamma\). For the constant term this follows also by constructing the local elliptic Poisson parametrix holomorphically in \(\lambda\); its order-one symbol is independent of \(\lambda\). The global pole consists of smooth conormal products, and the correction to the parametrix is meromorphically smoothing. Only the outer component is under consideration, so the disjoint inner wall changes no local symbol. These are the usual smooth Helmholtz Dirichlet-to-Neumann properties; see Girouard, Karpukhin, Levitin and Polterovich, section 4, https://arxiv.org/abs/2102.06594. Set \(L=N^0-N^+\), a classical operator with scalar real positive principal symbol \(2|\xi|_\Gamma\) and smooth kernel off the diagonal.

Let \(X_\epsilon\subset H^{1/2}(\Gamma)\) be the traces zero off the openings in the zero-extension trace space, equivalently the closure of smooth tests compact in the union of the open disks. In smooth disk coordinates this is the usual zero-extension \(H^{1/2}\) space; the smooth boundary curves are polar for the ambient three-dimensional energy. The Fredholm shell compatibility uses these same interface traces. In the following the surface pairing is linear on the field and conjugate-linear on the test. The real Gårding lower bound for \(L\) is \(c\|w\|_{H^{1/2}}^2-C\|w\|_2^2\). Since \(\Gamma\) has dimension two, its \(H^{1/2}\) norm controls \(L^4\), whence \(\|w\|_2\le C\epsilon^{1/2}\|w\|_{H^{1/2}}\) on \(X_\epsilon\). The restricted form is coercive for small \(\epsilon\). Define \(S_\epsilon f\in X_\epsilon\) by
\[
 \langle L S_\epsilon f,v\rangle=\int_\Gamma f\bar v,\qquad v\in X_\epsilon.
\]
For a bounded \(f\), Hölder on a set of area \(O(\epsilon^2)\) gives
\[
 \|S_\epsilon f\|_{H^{1/2}}\le C\epsilon^{3/2}\|f\|_\infty,\qquad
 \|S_\epsilon f\|_{L^1}\le C\epsilon^3\|f\|_\infty.                  \tag{3}
\]

We give the local limit of this inverse. On the Euclidean unit disk \(B_1\subset\mathbb R^2\), let \(\psi\) be the real zero-extended \(H^{1/2}\) solution of \(2|D_y|\psi=1\) tested on \(B_1\). The homogeneous norm with Fourier multiplier \(|\xi|^{1/2}\) controls the full supported norm on this disk, so Lax–Milgram applies. Then \(c_*=\int_{B_1}\psi=\langle2|D_y|\psi,\psi\rangle>0\). For smooth functions \(f,t_1\) we have
\[
 \epsilon^{-3}\int_\Gamma t_1 S_\epsilon f
       \longrightarrow c_*\sum_i r_i^3 t_1(x_i)f(x_i).               \tag{4}
\]
To prove this, use geodesic normal coordinates based on an orthonormal frame at \(x_i\) and write \(\delta=\epsilon r_i\). Pull back \(w=S_\epsilon f\) from this disk by \(x=\exp_{x_i}(\delta y)\) and divide by \(\delta\); extend by zero on the rest of the tangent plane. Its \(H^{1/2}(\mathbb R^2)\) norm is uniformly bounded. Indeed a fixed cutoff first separates this component from the others, and its homogeneous squared norm rescales by \(\delta^{-3}\) from that of the unscaled component. Its scaled \(L^2\) norm is also controlled by this supported homogeneous norm. Test with \(\chi(\exp_{x_i}^{-1}(x)/\delta)\) for \(\chi\in C^\infty_c(B_1)\). On the same disk the surface adjoint acting on the test equals
\(\delta^{-1}(2|D_y|\chi)(y)+O_\chi(1)\) uniformly. In the local Fourier formula the order-one symbol differs from its value at the chart center by \(O(\delta)|\xi|\), and its order-zero remainder contributes \(O(1)\) because the Fourier transform of \(\chi\) is rapidly decreasing. The smooth kernel on each other disk gives \(O_\chi(\delta^2)\) there. Chart Jacobians converge uniformly to one. Using (3), dividing the weak equation by \(\delta^2\), and passing to a weak subsequence thus gives \(2|D_y|\tilde w=f(x_i)\) on \(B_1\). The weak limit stays in the closed zero-extension disk space, so it equals \(f(x_i)\psi\). This gives (4) by testing the resulting mass, with the bilinear product as displayed. The bounds (3) and the weak limit proof also give uniform convergence in (4) for \(f,t_1\) in fixed compact subsets of \(C(\Gamma)\), by approximation or finite nets. Smooth angular derivatives of \(g_{-\theta}\) range over compact sets of smooth functions.

Let \(w_\epsilon\) be the full interface trace. Its exterior solution is \(U_D+P^+w_\epsilon\), where \(P^+\) is the outgoing exterior Poisson operator. Its shell solution is the orthogonal Dirichlet extension of \(w_\epsilon\) plus \(\sum_l a_l^\epsilon\phi_l\). Matching the two conormals on the openings and imposing all compatibility conditions give exactly
\[
 w_\epsilon=S_\epsilon\big(g_d-\textstyle\sum_l a_l^\epsilon q_l\big),
 \qquad \int_\Gamma q_l w_\epsilon=0 .
\]
Conversely these equations give a global weak physical solution by Green's formula and the common trace. The matrix of the coefficient system has entries \(\int q_jS_\epsilon q_l\); after division by \(\epsilon^3\) it tends by (4) to \(c_*Q^TWQ\). The right side tends after the same division to \(c_*Q^T W G_d\). Full column rank gives uniform boundedness and convergence of \(a^\epsilon\) to the least-squares coefficients, uniformly in \(d\). Formula (3) gives \(w_\epsilon\to0\) in \(H^{1/2}\); the canonical interior solution operator on the compatible subspace is bounded into \(H^1(\Omega)\). This proves the assertion about the shell limit, with smooth convergence on inner compact sets by interior elliptic estimates.

For every exterior Dirichlet trace \(w\), the FF4 of \(P^+w\) is \(\int_\Gamma g_{-\theta}w\). This is the bilinear Green identity against the physical total for the opposite observation direction; the two outgoing waves have zero mutual flux, the incident test gives the FF4 with the displayed sign. Equation (4) now proves (1), including fixed observation derivatives. The functions \(\theta\mapsto g_{-\theta}(x_i)\) are complex-linearly independent on each positive-area aperture. Indeed an alleged relation continues by real analyticity to the whole sphere. It is the far field of the exterior Dirichlet Poisson solution with boundary distribution \(\sum_i c_i\delta_{x_i}\). The identity for this distribution follows by transposition or smooth approximation, since all angular kernels are smooth on the wall. On a smooth exterior the outgoing Dirichlet Poisson operator extends to distributional boundary data with that distributional Dirichlet trace (also by the elliptic combined layer system on Sobolev spaces of arbitrary order). If its far field is zero, Rellich on a free enclosing sphere and continuation throughout the exterior give the zero solution, whose distributional trace is zero. The point masses at distinct points are independent.

The \(q_l\) are linearly independent even on an arbitrary open patch. A linear combination with zero conormal there and zero Dirichlet trace has zero Cauchy data, and continuation in the connected shell forces the mode to vanish. Hence \(m\) evaluation rows can be chosen invertibly. On those anchors there is a unique interpolant \(q_h\) to \(g_d\) from the conormal eigenspace. Exact equality for \(C,D\) is equivalent to \(q_h=g_d\) on \(\Gamma\): the restriction of a matching \(C\)-total to the shell supplies the eigenfunction, and in the converse direction gluing \(h\) to \(U_D\) across their zero trace and matching conormal gives the true \(C\)-total. In the matching case this same \(C\)-total is the hard solution for every partially screened wall since its trace vanishes on all of \(\Gamma\); uniqueness uses connected fluid. In the mismatching case select another point where the complex residual is nonzero. Its row added to the anchors violates interpolation, hence has nonzero coefficient by (1) and the independence just proved. For \(m=0\), \(g_d\) cannot vanish on the whole wall since its total has a nonzero plane, so one row suffices. For \(J=m>0\) all data vectors lie in the column space. This proves (2).

For completeness the endpoints in this test can be approached with original smooth three-dimensional bodies. Fix \(\epsilon\) first. The compact smooth surface with nonempty boundary \(S=\Gamma\setminus O_\epsilon\) is connected. Join it to \(\bar C\) by a smooth embedded arc with interior in the shell and transverse endpoints, disjoint from the rims. It has zero Newtonian capacity. Take smooth arbitrarily thin regular neighborhoods of \(S\), a small enlargement of \(\bar C\), and a thin solid tube about the arc joining them. The sheet neighborhood is a rounded thickening of a two-sided connected surface with boundary; its single boundary consists of two copies joined around the nonempty rims. One connecting 1-handle joins its boundary to the single boundary of the enlarged \(C\). By rounding with arbitrarily small outward clearance these are smooth original solids containing \(K_\epsilon\) and lying in shrinking neighborhoods of \(K_\epsilon\) union the arc. The complete boundary and material are connected, hence the unbounded fluid is the whole exterior by separation of the compact embedded boundary. This construction keeps every opening nonempty for sufficiently small neighborhood widths at the fixed \(\epsilon\).

The hard spaces converge in Mosco sense on an enclosing ball to that of \(K_\epsilon\). Weak limits vanish on \(K_\epsilon\) by containment and closedness of its hard trace space. Strong recovery uses approximation by functions missing \(K_\epsilon\) and the polar arc, followed by a diagonal choice as the widths shrink. The free-sphere variational equation then gives convergence of the far fields uniformly for all incident directions at the fixed \(k\). Indeed a normalized unbounded subsequence would have a weak homogeneous limit in the hard space, zero by connected-fluid uniqueness; compact \(L^2\) and compact outer \(L^2\) trace convergence and the spherical radiation Gårding estimate contradict unit energy. For a bounded sequence, recovered tests identify the unique limit, and smooth convergence on a free outer collar gives the far fields. Compactness of \(S^2\) treats varying directions. For each fixed \(\epsilon\) choose the width small enough to meet the displayed \(\epsilon^4\) tolerance. This gives the claimed absolute asymptotic on genuine bodies, retaining the degree of accuracy asserted in (2).



# Supporting original proof CB.md

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。
