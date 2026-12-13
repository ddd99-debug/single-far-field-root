# Forward and backward amplitudes limit a chain of closed walls on one data line

## Statement

Fix the original \(k,d\) and a nonzero attainable complex FF4 pattern \(F\). Consider the full family of original smooth CB bodies with one-plane pattern \(\gamma F\), \(\gamma\in\mathbb C\). No common location, size, topology or convexity is assumed. The following two conclusions sharpen the known countable descending-chain alternative.

* If \(|F(-d)|\ge |F(d)|\), this family is finite. In particular a genuinely infinite projective ambiguity requires strict forward dominance. For any chain of \(N\ge2\) representatives of distinct scalars inside an outermost representative \(D_o\), if the backward modulus is strictly larger, \(N-3\le N_{D_o}(<k^2)\); in the equal-modulus case \(N-2\le N_{D_o}(\le k^2)\).
* At most two distinct scalars can be represented by bodies lying in any fixed open slab normal to \(d\) of phase width strictly less than \(\pi\) (geometric width \(<\pi/k\)). For each of those scalars at most one such body can occur. In any infinite descending chain of distinct projective levels the compact intersection of the closed materials therefore has width at least \(\pi/k\) in the actual incident direction.

No phase retrieval or additional observation is needed for the test on the forward and backward entries. The assertions also illustrate why the chain energy by itself does not rule out an isolated original equality.

## Proof

We include the original projective ordering proof. Different levels are strictly nested. In a finite ordered sequence from inner to outer write \(a_j=-1/\gamma_j=a_*+t_jQ\), where \(Q=-F(d)\ne0\) and \(t_j\) is real by the outgoing optical flux. The normalized scattered field \(v=s_{\rm inner}/\gamma_{\rm inner}\) is defined through every shell and agrees with the corresponding normalized field outside each wall. Its trace is \(a_jp\) on that wall. Define \(W=(v-a_*p)/Q\); its traces are \(t_jp\). Write
\[
             P=(\Re p,\Im p),\qquad T=(\Re W,\Im W).
\]
For complex functions put \([f,h]_j=\int_{\Gamma_j}(f\partial_\nu h-h\partial_\nu f)\,dS\), material-outward normal. The real matrix \(M_{\ell m}=[P_\ell,T_m]_j\) is independent of the chosen wall by Green's formula on each shell. The two Wronskians with the entire test waves are
\[
                 [\bar p,W]=1,\qquad [p,W]=F(-d)/F(d).
\]
Indeed \([\exp(-ik\theta\cdot x),v]=-F(\theta)\) by the outgoing representation in the stated FF4 convention, and the Wronskians of two entire solutions on a closed wall vanish. The imaginary part of the first identity gives \(M_{12}=M_{21}\). For a unit vector \(c=(\cos\beta,\sin\beta)\), expansion gives
\[
        c^T M c=\tfrac12\big(1+\Re(e^{-2i\beta} F(-d)/F(d))\big).
\]
Thus the two eigenvalues are \((1\pm |F(-d)/F(d)|)/2\).

To compute the exact real energy on the chain take vector traces \(r_j\cdot P\), \(r_1=r_N=0\). In shell \(j\) use the real solution \(h=\alpha_j\cdot P+\eta_j\cdot T\), with \(\eta_j=(r_{j+1}-r_j)/(t_{j+1}-t_j)\) and \(\alpha_j=r_j-t_j\eta_j\). Matching traces give an \(H^1_0(D_o)\) function after filling the innermost material by zero. The map from the vectors \(r_j\) is injective, since the real functions \(\cos(kd\cdot x),\sin(kd\cdot x)\) are independent on every complete closed wall. Otherwise the connected two-surface would be contained in a plane, impossible for the boundary of a bounded solid. In integration by parts on the shells, face terms \(\int(r_j\cdot P)\partial_\nu(r_j\cdot P)\) cancel across internal faces. The remaining term on a face with material normal is \(r_j^T M\eta\): replacing \(T_m\) by its trace \(t_jP_m\) in its Wronskian with \(P_\ell\) changes no integrated term since \([P_\ell,P_m]_j=0\). The exact quadratic form is consequently
\[
         \sum_{j=1}^{N-1}\frac{(r_{j+1}-r_j)^TM(r_{j+1}-r_j)}{t_{j+1}-t_j}.
\]
For an indefinite \(M\) choose one negative line for each of these \(N-1\) signed forms. Imposing that the vector increments sum to zero costs at most two dimensions. The resulting negative subspace has dimension at least \(N-3\). For singular \(M\) take every increment on its fixed null line. The sum constraint costs just one dimension and the resulting space of dimension \(N-2\) has identically zero energy. Min-max gives the displayed counts. The previous projective theorem provides an outermost level and a fixed finite-fiber bound at each level. More explicitly choose one representative for each level; above any chosen one there are only finitely many, so there is a greatest one in the strict nesting order. A bounded smooth greatest body has finite spectrum below any fixed energy threshold. The counts exclude infinitely many different levels in either modulus case, and finitely many levels each have finitely many original representatives.

For the slab assertion suppose three distinct levels occur, with \(D_1\Subset D_2\Subset D_3\). Choose \(\beta\) so \(P_c=\cos(kd\cdot x-\beta)>0\) on the closed outer material, and set \(P_s=\sin(kd\cdot x-\beta)\), \(T_c=\Re(e^{-i\beta}W)\), \(T_s=\Im(e^{-i\beta}W)\). In the connected shell \(D_3\setminus\bar D_1\) consider the two real solutions divided by \(P_c\),
\[
          f=\frac{T_c-t_3 P_c}{(t_1-t_3)P_c},\qquad
          g=\frac{T_s-t_3 P_s}{(t_1-t_3)P_c}.
\]
They solve \(\nabla\cdot(P_c^2\nabla h)=0\). The shell is connected because the inner closed solid has connected exterior and is strictly inside the connected outer material: any point in the shell can follow a path in the inner exterior to its first exit from the outer body and reach its connected inner boundary collar there. Both functions vanish on the outer wall; on the inner wall \(f=1,\ g=\tau(x)=\tan(kd\cdot x-\beta)\). Thus \(0<f<1\) inside and
\[
                  g\le \max_{\Gamma_1}\tau\, f
\]
by the maximum principle, including when the maximum is negative. On the full middle wall \(g=f\tau\). Since the tangent is strictly increasing over the phase interval, its value at the downstream supporting point of the middle material strictly exceeds its maximum on the strictly contained first material. This is impossible. The comparison uses the two real quadratures of the single specified plane.

Two representatives with the same level in this slab also coincide. For a distinct equal-data original pair there would be a nonempty bounded comparison chamber in the filled union, with a nonzero zero-Dirichlet Helmholtz field at \(k\) by the usual restriction of either true wave. The closed union lies in a slightly smaller slab; any point outside that smaller slab connects to infinity, so the same holds for the chamber. The one-dimensional Dirichlet Poincaré inequality in the normal direction gives \(\lambda_1>k^2\), a contradiction. An infinite decreasing chain of compact material closures converges to its intersection in Hausdorff distance by compactness of the initial body. If its limiting width were strictly less than \(\pi/k\), a common slab of admissible width would contain a tail, contrary to the three-level exclusion.

The complete original problem concerns a fixed level \(\gamma=1\). The extra freedom of varying \(\gamma\) in the argument is a mathematical comparison of possible outputs.

## Native projective ordering and complex energy

# Proposition 33. Strict inclusion and a finite upper bound along a complex line of far fields

## statement

Fix a nonzero attainable FF4 pattern \(F\) at the prescribed unit plane. For every physical body on its complex line write \(F_j=\gamma_j F\), \(a_j=-1/\gamma_j\), and \(v_j=s_j/\gamma_j\). Bodies with different \(\gamma_j\) are strictly nested. For any member \(A\), only finitely many members contain \(\overline A\) in their interiors. The entire complex line contains at most countably many physical bodies. If there are infinitely many different \(\gamma_j\), they can be ordered in a strictly descending chain.

## proof

A zero pattern would give \(s_j=0\) in the own exterior and \(p=0\) on the wall, so all coefficients are nonzero. The normalized waves have the same outgoing far field and hence agree in the unbounded common exterior \(E\). At an exposed point belonging to both walls, their continuous limits would be \(a_i p=a_j p\). This gives \(a_i=a_j\).

Suppose the coefficients differ. The visible part \(\Gamma_i\cap\partial E\) of either wall \(\Gamma_i\) is closed. Every point of it lies in the other body's exterior. In a ball missing the other body the fluid side of \(\Gamma_i\) is connected, meets \(E\), and hence lies in \(E\). This proves openness in \(\Gamma_i\). Each visible wall is therefore visible in full. If only \(\Gamma_j\) is visible then \(\partial E=\Gamma_j\), and connectedness of \(G_j\) gives \(E=G_j\). As \(\Gamma_j\subset G_i\), we obtain \(\overline D_i\subset D_j\).

If both walls are visible, they are disjoint and each lies outside the other body. Separation by each complete one-sided connected wall then gives disjoint closures. Their common exterior is connected. For example, a path avoiding one body can be rerouted around the other along its connected exterior collar, chosen disjoint from the first. One can take a transverse path with finitely many boundary intersections before rerouting. The two normalized fields consequently glue across their whole overlap to an entire outgoing Helmholtz field, which must vanish. This contradicts its nonzero far field.

Use the material-outward normal on each wall. Integration over a wall carrying \(v_j=a_jp\) gives
\[
 Q=\int_{\Gamma_j}(\bar p\,\partial_\nu v_j-v_j\partial_\nu\bar p)\,dS=-F(d),
 \qquad
 P=\Im(\bar a_j Q)=\frac{k}{16\pi^2}\|F\|_{L^2(S^2)}^2>0.
\]
For the first identity, extend \(v_j\) by \(a_jp\) inside its body and take the outgoing far field of its single-layer representation. The term from the normal derivative of \(p\) integrates to zero since \(\int_{\Gamma_j} d\cdot\nu=0\). For the second, integrate the imaginary outgoing flux on a large sphere. In particular \(Q\ne0\).

Fix \(A\) and use \(v_A\) in its entire own fluid. There the real function
\[
 R(x)=P+\Im\big(\bar Q\,e^{-ikd\cdot x}v_A(x)\big)
\]
tends uniformly to \(P\) at infinity. At every enclosing physical wall it vanishes, by the two flux identities and agreement of the normalized fields outside that wall. It also vanishes on \(\Gamma_A\). If \(f=p^{-1}v_A\), then \(\Delta f+2ik\partial_d f=0\). Applying \(\Delta-2ik\partial_d\) shows that \(R\) satisfies \((\Delta^2+4k^2\partial_d^2)R=0\).

Choose a supporting point of \(A\) in a direction \(n\). A wall patch about it is the last intersection graph \(y=b+g(b)n\) above a transverse disk. Indeed the graph property holds at the support point, and compactness excludes other hits above it in a sufficiently small disk. Every ray \(y+tn\), \(t>0\), above that patch is in \(G_A\). At some \(y\) in each such patch a finite derivative of \(R(y+tn)\) at \(0^+\) is nonzero. Otherwise all these derivatives vanish everywhere on the patch. Differentiation in \(b\) makes all mixed jets vanish. Zero extension across the patch solves the same constant-coefficient elliptic equation in a neighborhood, thus is real analytic and vanishes there. Continuation in \(G_A\) contradicts the positive limit \(P\).

For such a \(y\), the positive real zeros on the ray are finite. They cannot accumulate at zero by the nonzero derivative, at an interior point by analyticity, or at infinity by the limit \(P\). Each enclosing body supplies its last-intersection zero on the ray. Two distinct coefficients cannot give the same last point because the fixed \(v_A/p\) there would take two different values. The possible coefficients are finite, and the complete fixed-pattern theorem C023, references 25–26, gives finitely many bodies for each. Finally choose one representative of each coefficient. Their volumes are strictly ordered and each has only finitely many greater ones. The number of greater elements gives an injection into the nonnegative integers. This proves countability and the asserted order.

# Proposition 34. The Helmholtz quadratic form between projectively matched walls

## statement

For finitely many strictly nested projective representatives with consecutive distinct coefficients, write \(a_j=a_*+t_j Q\), \(t_j\in\mathbb R\), in order from the inside to the outside. On functions taking a constant multiple \(r_jp\) on each successive wall there is an explicit finite-dimensional subspace on which the Helmholtz quadratic form is
\[
 \sum_j\frac{|r_{j+1}-r_j|^2}{t_{j+1}-t_j},\qquad r_0=r_N=0 .
\]
If a single coefficient is repeated at the ends of a shell, the quadratic form vanishes on the field \(v-a_jp\) there.

## proof

The imaginary flux identity fixes \(\Im(\bar a_j Q)\) for every \(j\), giving the real coordinates \(t_j\). Write \(v\) for the innermost normalized scattered field. It continues through each outer wall with the correct exterior trace. On a shell the sesquilinear Helmholtz energy of \(p\) with \(v\) is zero by Green's formula applied with \(\partial_\nu p=ik(d\cdot\nu)p\) and the constant multiples on the boundary. The energy of \(p\) is zero pointwise. That of \(v\) is
\[
  (\bar a_{j+1}-\bar a_j)Q=|Q|^2(t_{j+1}-t_j).
\]
Here \(\int_{\Gamma_j}\bar p\,\partial_\nu v=Q\) follows from the first flux identity above. Hence the energy of \(x_jp+y_jv\) on the shell is \(|y_j|^2|Q|^2(t_{j+1}-t_j)\). For distinct levels choose \(y_j=(r_{j+1}-r_j)/(a_{j+1}-a_j)\) and \(x_j=r_j-y_ja_j\). The matching traces give a single \(H^1\) function on the chain, whose zero extension is in \(H^1_0\) of a containing ball. Summing gives the displayed form. In particular the number of negative increments is at most one more than the number of Dirichlet eigenvalues of that ball below \(k^2\), with multiplicity. Indeed increments supported on the negative edges and summing to zero form a negative subspace of dimension one less than their number when that number is positive. For a repeated coefficient the separate energy calculation gives zero directly, as does the shell Dirichlet eigenvalue equation. It gives no contradiction to the original equality.

