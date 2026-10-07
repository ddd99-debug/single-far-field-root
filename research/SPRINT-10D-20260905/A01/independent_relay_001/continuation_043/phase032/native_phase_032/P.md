# Complete proof of the selected physical limit theorem

## Definitions, hypotheses and carrying boundary

All fields are complex, all volume sets are Lebesgue measurable, and H1 spaces use distributional weak derivatives. Distribution tests below are complex bilinear; inserting conjugates throughout gives the equivalent anti-dual convention. The outward obstacle normal points into the exterior. A source supported on a compact set is paired with an entire test by multiplying the test by a smooth cutoff equal to1 near that support.

The geometric and actual-pair hypotheses are exactly those of S. No outer approximation, source replacement, normalization factor, source removability, or geometry compactness is assumed. The complete fixed-frequency outgoing/Fredholm foundation C, carried exactly from phase031/C (itself the phase030 section2 extraction), is included below. Its Wronskian proof is used, so its optional reference to an old section5 is unnecessary. The new proof supplies the singular-space convergence, actual shell identities, nonzero mass, binary-mask limit, both source limits and their nonzero detection away from K. No old verdict is a premise.

Primary context: Chandler-Wilde, Hewett, Moiola and Besson, Boundary element methods for acoustic scattering by fractal screens, Numerische Mathematik147(2021),785--837, DOI10.1007/s00211-021-01182-y, Lemma2.5. Its precise abstract assertion is: for closed Hilbert subspaces W_n Mosco-converging to W, a bounded form which is coercive plus compact and invertible on W is eventually uniformly invertible on W_n, and its fixed-load solutions converge strongly. Mosco means strong recovery of each W vector and containment in W of all subsequential weak limits from W_n. The complete relevant definitions, statement and proof were read in the previously downloaded primary text and checked again this phase. We prove the needed specialization below; its screen boundary-element spaces are not substituted for V_K. paper_id=DOI10.1007/s00211-021-01182-y; theorem_id=Lemma2.5; arXiv_id=not used. The outgoing and modulus-cutoff methods are antecedents, not new general theorems here.

## F. Complete exact outgoing foundation

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.


## 1. The actual retained Dirichlet space

Fix R with closure(A_1) contained in B_R, and L>R. Write H=H1(B_L), V_n={f in H:f=0 almost everywhere on A_n}, and V=V_K^L. As follows in a flattened smooth boundary chart from the one-dimensional H1 trace theorem, V_n is precisely the zero-extension space for zero whole inner trace. In particular a function in V_n can be approximated in H1(B_L) by smooth functions vanishing near closure(A_n). One explicit construction is to flatten the boundary, extend the zero-trace function by zero, shift this extension a small distance into the exterior in each chart, mollify at a smaller scale, and use a finite partition of unity; charts away from the inner boundary are treated by ordinary mollification. The shifts converge in H1 by continuity of translations. This is an individual smooth-obstacle density statement; no uniform chart constant is claimed.

Therefore V_n is a closed subspace of V. The V_n increase. Their union is dense in V: if a smooth f vanishes on an open neighborhood N of K, then closure(A_n) is contained in N for sufficiently large n. Otherwise a sequence of points in closure(A_n) outside N would have a limit in every closure(A_m), hence in K, a contradiction. Thus f belongs to V_n eventually, and the definition of V gives density. It follows that every f in V has strong recovery f_n in V_n, while any weak limit from V_n belongs to V because V is closed. Notice that V is not all H.

Indeed p does not belong to V when cap(K)>0. If smooth f_j vanishing near K converged to p in H, choose a fixed smooth compact rho in B_L equal1 near K. Then eta_j=Re[rho p^(-1)(p-f_j)] is real smooth compact, equals1 on a neighborhood of K, and has gradient norm tending0. The capacity definition would imply cap(K)=0. Multiplication by p^(-1) and rho is bounded in H1 on this fixed ball, so the inference is valid.

The class of inner approximations is concrete at arbitrary k: for the planar disk K={z=0,x^2+y^2<=a^2}, a>0, take A_n={(x^2+y^2)/(a+1/n)^2+n^2 z^2<1}. These are strictly decreasing analytic solids with connected exteriors and intersection of closures K. The disk has positive capacity, independently of scattering frequency. For smooth real f>=1 near K, the one-dimensional trace estimate gives
 pi a^2 <= (1/a) integral_C |f|^2+2a integral_C |partial_z f|^2,
where C={|x'|<a,|z|<a}. Hardy's R3 inequality integral |f|^2/|x|^2<=4 integral|grad f|^2 follows from div(x/|x|^2)=1/|x|^2 by integration by parts and Cauchy--Schwarz. Since C is contained in B_(sqrt(2)a), its L2 integral is at most8a^2 integral|grad f|^2. Hence cap(K)>=pi a/10>0. This only demonstrates an actual inner approximation; it supplies no same-data B_n.

## 2. Fixed-space outgoing inverse and convergence to the actual K field

Use on H the fixed real-frequency form
 a(f,g)=integral_BL(grad f dot grad conjugate(g)-k^2 f conjugate(g))
                    -<T_k gamma f,gamma g>.
By F it is a coercive form a_0 plus a compact perturbation on this fixed H. Its restriction to V is Fredholm of index0. It has zero kernel. In fact the imaginary identity tested with f gives zero outer trace by strict positivity of Im T_k in EVERY harmonic degree. The associated outgoing extension is zero outside B_L and, by analytic unique continuation, zero throughout the connected G_K. Since |K|=0, it is zero as an H1 function on the ball. This establishes injectivity and hence invertibility on V, without silently treating K as removable for arbitrary fields.

The variational solution u in V is defined by
 a(u,g)=<partial_r p-T_k p,gamma g>, g in V.                  (1)
Tests compactly supported outside K show (Delta+k^2)u=0 on G_K. At S_L the exact conormal relation allows the outgoing extension of u-p. This is the capacitary Dirichlet scattering problem for K. Uniqueness on different balls proves consistency of these representatives, defining u in H1_loc(R3). Interior analyticity on G_K follows from the harmonic lift in F. The solution is nontrivial because p plus an outgoing field cannot vanish identically on G_K. Its zero set in G_K has measure zero: a nontrivial real-analytic scalar function has a measure-zero zero set, by applying the one-variable discreteness of analytic zeros to coordinate slices and then inducting on dimension for the exceptional slices where all coefficients vanish. Apply this to a nontrivial real or imaginary component. Thus |u|>0 almost everywhere in R3, since |K|=0 as well.

The inverses restricted to V_n are uniformly bounded for all large n. Otherwise choose f_n in V_n with H norm1 and restricted residual norm tending0. A weak subsequence has limit f in V. Recovery tests g_n->g for every g in V give a(f,g)=0, hence f=0. Compactness of a-a_0 and testing with f_n then imply a_0(f_n,f_n)->0, contradicting coercivity. This is the complete uniform-inverse argument in the actual spaces.

Let u_n be the actual zero-extended field of A_n. It solves (1) with tests in V_n. Choose recovery z_n in V_n tending to u. Since V_n is contained in V,
 a(u_n-z_n,g)=a(u-z_n,g), g in V_n.
The uniform inverse therefore gives ||u_n-z_n||_H<=C||u-z_n||_H. Hence u_n->u strongly in H1(B_L). Repeat on any fixed larger ball; uniqueness identifies the limits. On any fixed compact subset of G_K, the A_n are eventually absent and interior elliptic estimates upgrade convergence of scattered fields to every C^m order. Fixed-sphere Cauchy data and the full outgoing Green representation then give far-field convergence in every angular C^m norm. These are the actual fields, not chosen source approximants.

The limiting scattered field and F_K are nonzero. If F_K=0, Rellich and connectedness of G_K give u=p there; since K has measure zero this is equality in H, contradicting p not in V. The source T=(Delta+k^2)u is supported on K because the equation holds off K. If T=0 globally, u-p would be an entire outgoing field and hence zero by F, giving the same contradiction. Thus T!=0. This proves(A) and expressly retains the positive-capacity source.

## 3. Uniform exterior confinement of the ACTUAL outer walls

Choose a fixed sphere S_r enclosing closure(A_1). Strong convergence on a surrounding collar and interior estimates bound the Cauchy data of s_n=u_n-p uniformly there. For |x|>=2r, the outgoing representation using G_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and its normal derivative gives |s_n(x)|<=C/|x|, uniformly for all large n. This follows directly from |G_k|+|partial_ny G_k|<=C'/|x| on the fixed sphere. Choose M_0 sufficiently large that |U_An|>=1/2 for |x|>=M_0, for every such n. No small capacity is used: the bound is supplied by the actual nonfree limit.

For any admissible same-data competitor B_n, if its maximum radius r_max were at least M_0, a maximizing point x_0 would be outside closure(A_n). The radial ray beyond x_0 lies in the unbounded common exterior and tends to infinity. Rellich gives U_An=U_Bn there. Whole boundary continuity at x_0 would give U_An(x_0)=0, contradicting the preceding bound. Thus closure(B_n) is contained in B_M0. This argument does not require nesting, although nesting will be essential for the source identity next. Fix L>M_0 with an additional margin. All subsequent global norms of compact functions and sources can be taken in this one fixed ball.

## 4. Both whole walls: exact shell identity, energy and mass

Now use closure(A_n) compactly contained in B_n. The connected exterior of B_n lies in G_An, so full far-field equality gives equality of the actual total fields throughout G_Bn. Their zero extensions satisfy exactly
 w_n=u_n-v_n=1_Omega_n u_n,  v_n=u_Bn,
 Omega_n=B_n minus closure(A_n).                            (2)
There is no equality assumption in a buried component: nesting and the connected G_Bn justify precisely the equality used in(2). The restriction U_An on Omega_n is smooth up to both disjoint smooth boundaries and has zero trace on BOTH whole walls. It belongs to H_0^1(Omega_n), and extension by zero gives w_n in H_0^1(B_L) with
 grad w_n=1_Omega_n grad u_n almost everywhere,
 ||grad w_n||_2^2=k^2||w_n||_2^2.                           (3)
For disconnected shells, the trace statement and weak test apply on every component and then to the union. w_n is nonzero: Omega_n contains a nonempty open ball, and a vanishing U_An on that ball would contradict analytic unique continuation in connected G_An and its plane behavior at infinity. Also v_n in V_n is contained in V, and w_n=u_n-v_n is in V.

For clarity, the full support-volume estimate is included. Temporarily normalize f=w_n/||w_n||_2. Its unitary Fourier transform satisfies integral|xi|^2|fhat|^2=k^2. The part on |xi|>2k has squared L2 norm<=1/4, while the complementary part has squared L-infinity norm<= (2pi)^(-3)|B_(2k)|=4k^3/(3pi^2). Integrating |f|^2<=2|f_low|^2+2|f_high|^2 over Omega_n gives
 |Omega_n|>=v_k:=3pi^2/(16k^3).                              (4)
Only this calculation uses normalization. The fields in the sequel retain their actual amplitudes.

Since u_n are bounded in H1(B_L), (2),(3) make w_n bounded in H_0^1(B_L). More importantly their actual L2 norm cannot tend to zero. As u!=0 almost everywhere in B_M0, choose delta>0 such that |{x in B_M0:|u(x)|<=2delta}|<v_k/2. Strong L2 convergence gives |{|u_n-u|>=delta}|<v_k/4 for large n. At least v_k/4 of Omega_n remains after removing these two exceptional sets, and |u_n|>=delta there. Hence
 ||w_n||_2^2>=delta^2 v_k/4>0                               (5)
uniformly for all sufficiently large n. This lower bound concerns the actual physical shell fields. It does not assume an upper or lower bound on an arbitrary chosen normalization.

## 5. Binary masks and strong H1 convergence

Write chi_n=1_Omega_n, extended by0 outside B_M0. By weak compactness in H_0^1, compactness in L2 (zero extension to a cube and Fourier tail truncation), and weak-star compactness of bounded L-infinity masks, take one subsequence such that
 w_n weakly converges to w in H1, strongly in L2;
 chi_n weak-star converges to rho in L-infinity,
 0<=rho<=1, integral rho>=v_k.
Sequential weak-star extraction is justified by a diagonal argument on a countable dense subset of L1(B_M0).

Equation(2) and strong u_n->u show w=rho u. Further, |w_n|^2=chi_n|u_n|^2. Both squared field sequences converge in L1 where strong L2 applies. Testing against arbitrary bounded functions gives |w|^2=rho |u|^2 almost everywhere. Therefore rho^2|u|^2=rho|u|^2, and since u!=0 almost everywhere, rho takes only0 and1 almost everywhere. A fractional mask is thus excluded by the ACTUAL amplitudes, not by an assumption of set convergence.

The gradient identity in(3) and strong grad u_n->grad u give grad w=rho grad u. Also
 lim ||grad w_n||_2^2 = lim integral chi_n|grad u_n|^2
                    = integral rho|grad u|^2
                    = integral rho^2|grad u|^2=||grad w||_2^2.
Thus w_n->w strongly in H1(R3), with zero extensions, and the exact energy identity(3) passes to w. The mask convergence is also strong:
 integral |chi_n-rho|=integral chi_n+integral rho-2 integral chi_n rho ->0.
Since |A_n|->|K|=0 by continuity of measure for decreasing bounded compact closures, 1_Bn differs from chi_n by a set of volume tending0. Hence 1_Bn->rho in L1 as well.

On any compact ball in O={x in G_K:u(x)!=0}, the quotient w/u is an H1 function. Its gradient is zero because w=rho u and grad w=rho grad u. It is therefore constant on each connected component of O, by the Poincare inequality on balls and a chain of overlapping balls. Its value is0 or1. Let M be the union of components with value1. It is open, bounded since rho=0 outside B_M0, and nonempty since integral rho>=v_k. Its indicator equals rho almost everywhere: the omitted K and analytic zero set of u have measure zero. Thus |M|>=v_k, w=1_Mu, and(5) gives w!=0.

Closedness of V and w_n in V imply w in V. Also v_n=u_n-w_n converges strongly in H1 on every fixed ball to v=u-w, and v in V. For larger balls the same conclusion uses the actual field convergence of section2 and the fixed compact support of w_n. Outside B_M0, v=u, so its incident plane and nonzero outgoing far field are exactly those of U_K. No H1 assertion about the bare characteristic function, no regularity of boundary(M), and no smooth outer-obstacle identification is hidden here. This proves(B).

## 6. Full signed sources, moments and outer-source survival

For each original smooth obstacle D, its zero extension has
 (Delta+k^2)u_D=alpha_D dS_boundary(D), alpha_D=partial_nu_D U_D.   (6)
To check the sign, integrate u_D Delta phi over its exterior. Its outward domain normal on the inner boundary is -nu_D; the zero trace eliminates U_D partial_n phi and the remaining term is +phi partial_nu_D U_D. The distribution therefore has the plus sign in(6). This is the actual normal source, including every component.

Strong H1 convergence on a fixed ball containing all supports implies strong H^-1(R3) convergence of these compact sources. Indeed pair their difference with a global H1 test multiplied by a fixed smooth cutoff equal1 on the common support; the distributional Laplacian plus k^2 is bounded from local H1 to this dual. For the compact w_n, the same assertion is immediate from the global H1 convergence. Thus
 T_An->T=(Delta+k^2)u,
 T_Bn->T_out=(Delta+k^2)v,
 T_An-T_Bn->(Delta+k^2)w=T-T_out.                            (7)
This retains both complete actual source distributions. On each component of O, v is either u or0, hence solves Helmholtz there. Consequently supp(T_out) outside K lies in the actual zero set {u=0}.

The difference (Delta+k^2)w is NOT supported only on K. If it were, w would solve Helmholtz on the connected G_K and vanish outside a fixed ball. Analytic unique continuation gives w=0 on G_K, and |K|=0 would imply w=0 in H1, contradicting(5). Therefore choose phi in C_c^infinity(G_K) such that <(Delta+k^2)w,phi>!=0. Since T is supported on K, <T_out,phi> is the negative of this nonzero number. Moreover closure(A_n) is eventually disjoint from supp(phi), by the decreasing compact-set argument of section1. Formula(7) and(6) then imply
 |integral_boundary(B_n) phi partial_nu_Bn U_Bn dS|
       >= (1/2)|<T_out,phi>|>0                              (8)
for all sufficiently large n along the subsequence. In particular T_out is nonzero and differs from T, which was already shown nonzero. A genuine outer normal source survives away from the inner support. It cannot all disappear into a zero normalization or be erased by the limiting moment equations.

For every entire solution q of (Delta+k^2)q=0, use a cutoff equal1 near the compact support of w and distributional integration by parts to obtain
 <T-T_out,q>=<(Delta+k^2)w,q>=integral w(Delta+k^2)q=0.       (9)
All cutoff derivative terms vanish near the support of w. This exact identity includes every regular Helmholtz moment and does not imply either source is zero. Equality of the exterior fields and their full far fields already follows from v=u outside a fixed ball; no finite moment approximation is used. This proves(C).

## 7. Downstream implication and first remaining physical line

If O has no bounded component, M cannot exist, so the stated ACTUAL nested pair sequence is excluded. The theorem has not established that premise for a general positive-capacity screen. Nor has it turned M into an original admissible obstacle: its boundary may meet K, or lie at singular intersections of the analytic zero set; M excludes K by definition even when its closure contains K. The volume/field/source convergence proves neither a smooth complete outer boundary nor absence of a residual source on K in T_out. The next unsupported step would be to delete that residual source or replace the measurable/open nodal selection by an admissible smooth whole zero wall without proof.

The input assumptions concern actual pair sequences and are not constructed by this proof. For a single arbitrary hypothetical original pair there is no granted deformation decreasing its inner wall to K. Therefore no original full-class uniqueness or exact original counterpair follows. This is a standalone source-capture bridge for the identified positive-capacity degeneration. Its material new content is the unnormalized binary-mask/strong two-source passage and fixed test detecting the surviving outer source, not the classical Mosco limit or old spectral volume estimate by themselves.

Reproducibility: build.py materializes exact S/P/req1 with write_bytes and includes the complete foundation C. The argument is analytic and requires no numerical certificate. The source/context retrieval is preserved separately. A fresh independent verifier must inspect the complete statement and proof before acceptance; author algebra is not its substitute.

## Main scoped theorem statement

# Actual two-source capture at a positive-capacity zero-volume inner limit

Fix the original k>0,d in S2 and coefficient-one p(x)=exp(ik d dot x). Admissible obstacles are bounded open one-sided C-infinity sets in R3 with connected exteriors; arbitrary permitted components are allowed. Their actual sound-soft fields have outgoing scattered parts and zero TOTAL trace on the whole boundary. Extend each total field by zero into its obstacle, denoting this H1_loc function by u_D. For an obstacle normal nu_D pointing into its exterior, put T_D=(Delta+k^2)u_D=partial_nu_D U_D times surface measure, as a distribution. Thus signed normal sources are retained.

Let A_n be admissible obstacles with closure(A_(n+1)) compactly contained in A_n, all inside one fixed ball, and let K=intersection_n closure(A_n). Assume K has Lebesgue measure zero, positive Newtonian capacity, and connected complement. Capacity is inf integral_R3|grad eta|^2 over real smooth compact eta>=1 near K. For a ball B_L containing K, define V_K^L as the H1(B_L) closure of smooth functions on a neighborhood of closure(B_L) that vanish on a neighborhood of K. This is the capacitary Dirichlet space, not the free H1 space.

(A) There is a unique actual outgoing Dirichlet scattering field U_K in this variational sense for incidence p. Its representatives on different balls agree, giving u=U_K in H1_loc(R3), analytic on G_K=R3 minus K. The actual u_An converge to u strongly in H1 on every fixed ball. Their scattered fields converge in C^m on every fixed compact subset of G_K, and their far fields converge in C^m(S2), for every nonnegative integer m. The far field F_K and the compact source T=(Delta+k^2)u supported on K are nonzero.

Now suppose, as an ACTUAL physical hypothesis, that each A_n has a distinct admissible outer competitor B_n with closure(A_n) compactly contained in B_n and identical FULL complex far field for the SAME p. No B_n sequence, continuation or equality is asserted to exist. No uniform outer radius, curvature, boundary parametrization, topology, component count or collar is assumed.

(B) The B_n are contained in one fixed ball for all sufficiently large n. Put Omega_n=B_n minus closure(A_n) and w_n=u_An-u_Bn; this is exactly 1_Omega_n u_An, belongs to H_0^1 of a fixed ball, and satisfies ||grad w_n||_2^2=k^2||w_n||_2^2. Its ACTUAL L2 norm is bounded above and bounded away from zero for large n. After a subsequence there is a nonempty bounded open M which is a union of connected components of {x in G_K:U_K(x)!=0} such that

 1_Omega_n -> 1_M in L1(R3),  1_Bn -> 1_M in L1(R3),
 w_n -> w=1_M u strongly in H1(R3),
 u_Bn -> v=u-w strongly in H1 on every fixed ball.

One has |M|>=3pi^2/(16k^3), w!=0, w in H_0^1 of a fixed ball, w and v in V_K^L on every larger ball, and ||grad w||_2^2=k^2||w||_2^2. In particular no normalized substitute or fractional limiting mask replaces the actual shell field. No H1 regularity of 1_M itself is asserted.

(C) All three actual source distributions converge strongly in H^-1(R3):
 T_An -> T, T_Bn -> T_out=(Delta+k^2)v,
 T_An-T_Bn -> (Delta+k^2)w=T-T_out.
Both limiting sources are nonzero and distinct. Outside K, T_out is supported on the actual zero set of U_K. There are a fixed phi in C_c^infinity(R3 minus K) and c>0 such that, along the subsequence for all large n,

 | integral_boundary(B_n) phi partial_nu_Bn U_Bn dS | >= c.

Thus a nonzero actual outer source survives a fixed distance away from the inner limit. For every entire Helmholtz test q, the exact compact-source moment identity <T-T_out,q>=0 holds. The exterior field of v equals U_K outside a fixed ball and has the same nonzero scattered far field F_K and the SAME coefficient-one incoming plane.

Consequently, if the ACTUAL limiting U_K has no bounded nonzero component in G_K, no such nested pair sequence is possible. This criterion is not asserted to hold for every screen or every k.

Scope: this is a conditional physical limit theorem with an actual-pair hypothesis. It closes mass/source loss in that limit mechanism. It does not construct any B_n, prove nonexistence of all such sequences, establish a smooth admissible outer limit, erase the positive-capacity inner source, or resolve the original full-class uniqueness/counterpair alternative. K has zero volume and is not itself an admissible nonempty open obstacle. No auxiliary incidence replaces p.
