# Proposition 314. An exact cost for fitting an oscillating unit plane on a real line, including ramified intersections

## statement

Let \(\Lambda\) be a nonempty finite multiset in \(\Re z>0\), closed under conjugation with the same multiplicities. Take real \(\delta\) and \(|a|=1\). Among \(g\in L^2(0,\infty)\) for which
\[
              a e^{-i\delta z}+\int_0^\infty e^{-tz}g(t)\,dt
\]
vanishes to the prescribed orders on \(\Lambda\), the minimum squared norm is
\[
 2\sum_{\lambda\in\Lambda}\Re\lambda+
 \tfrac12\|(A-A^{-*})c\|^2,\qquad
 A=\exp(i\delta H).
\]
Here \(H=\partial_t\) on the span \(\mathcal K\) of \(t^j e^{-\bar\lambda t}\), \(0\le j<m_\lambda\), with its actual \(L^2\) norm. The vector \(c\) represents evaluation at zero and \(A^{-*}=(A^*)^{-1}\). Equality with the first term alone holds exactly when \(\delta=0\) or all nodes are simple and real and their differences belong to \((2\pi/\delta)\mathbb Z\). Thus merely changing the relative plane phases cannot lower the sum, even when the Cauchy matrix is ill conditioned.

## proof

Inner products are linear in the second entry. By integration by parts \(H+H^*=-cc^*\). The exponential polynomials are independent, as follows by applying the annihilating factors of all but one exponent in succession. The spectrum of \(H\) consists of the exponents with their multiplicities, so \(\|c\|^2=2\sum\Re\lambda\) by the trace. The constraints prescribe \(\langle v,g\rangle=-a\overline{v(-i\delta)}\) for every \(v\in\mathcal K\), by checking each of the listed generators, including its polynomial factor. Translation is the exponential of differentiation on this finite space. Thus the minimizing vector is \(-a(A^{-1})^*c\). Conjugation preserves this space, \(H\) is real, and \(c\) is real, so its squared norm equals \(\|A^*c\|^2\).

For any invertible \(L\) commuting with \(H\),
\[
 \|Lc\|^2=-2\Re\operatorname{tr}(LHL^*)
         =-2\Re\operatorname{tr}(HLL^*)=\|L^*c\|^2 .
\]
Consequently \(\|Ac\|=\|A^{-*}c\|\), and \(\langle Ac,A^{-*}c\rangle=\|c\|^2\). Expanding the square proves the formula.

If the excess vanishes, \(M=A^*A\) fixes \(c\). For any eigenvector \(x\) with eigenvalue \(\mu\ne1\), we have \(c^*x=0\), whence
\[
 -|c^*Ax|^2=\langle x,(H^*M+MH)x\rangle=-\mu |c^*x|^2=0.
\]
The identity \(H^*M+MH=-A^*cc^*A\) then gives \(MHx=\mu Hx\). Such an eigenspace would be invariant under \(H\) with a skew-Hermitian restriction, impossible since all its eigenvalues have strictly negative real part. Thus \(A\) is unitary. It commutes with \(H\), hence also \(H^*\), and preserves the line of \(c\). The span of \((H^*)^j c\) is all of \(\mathcal K\) since a vector orthogonal to these has every derivative zero at zero. Therefore \(A\) is scalar. When \(\delta\ne0\), its modulus forces real nodes, the nonvanishing derivative of the scalar exponential rules out every nontrivial Jordan block, and equality of its values gives the claimed congruence. Each allowed case indeed makes \(A\) scalar unitary.

# Proposition 315. A measured global height budget for every oriented family of physical wall intersections

## statement

Use any single original realizer \(A\) and its measured \(F\). For any unit \(n\) and any \(b\ge\max_{\bar A} n\cdot y\), \(x\in n^\perp\), set
\[
 \begin{split}
 \xi(t,v)&=(k+it)n+\sqrt{t^2-2ikt}\,v,\qquad v\in S^1\subset n^\perp,\\
 g_x(t)&=\frac1{4\pi}\fint_{S^1}
     e^{i\xi(t,v)\cdot(x+bn)}F(\xi(t,v)/k;d,k)\,dv,\qquad
 M(x)=\int_0^\infty |g_x(t)|^2\,dt .
 \end{split}
\]
These are determined by the one column at real \(k\). In particular the angular continuation never changes the incidence. Consider the entire family of real zeros of \(U_A(x+(b+r)n)\) at \(r>0\), including any intersections with other physical zero sheets. Count once per zero with its order along that line, irrespective of how many descriptions of the same sheet are available. Then
\[
                        2\sum r\ \le\ M(x).
\]
For nonempty lists the inequality is strict at almost every transverse point, and at **every** point for \(n=d\). It also holds with the sum of real parts for any conjugation-stable list of complex zeros on the physical right half-plane, with the exact extra cost of Proposition 314 at \(\delta=k(1-d\cdot n)\).

For a distinct matching \(B\), let \(E\) be the unbounded joint fluid and \(S\) the part of \(\partial B\cap\partial E\) above \(b\). Then
\[
       2\int_S (n\cdot y-b)|n\cdot\nu_B(y)|\,dS_y
                  \ \le\ \int_{\pi_{n^\perp} S} M(x)\,dx ,
\]
strict if the left side is positive. One can combine disjoint subsets of any true zero sheets in this estimate, counting only distinct intersections. No visibility through the bounded joint fluid is required for \(S\).

## proof

The physical representation \(F(\theta)=-\int_{\partial A} e^{-ik\theta\cdot y}q_A(y)\,dS_y\) gives a holomorphic continuation on the complex sphere determined by restriction to its maximally totally real sphere. The sign choice for the square root in the mean has no effect. The integral is entire in \(t\) by cancellation of odd powers. For bounded real \(x\), \(g_x\) and all its fixed \(t\)- and transverse derivatives decrease faster than any negative power as \(t\to+\infty\), **also at the supporting height**. Indeed in the pressure integral the large exponent is
\[
 t[n\cdot y-b+i v\cdot(x-y)]
\]
and the remaining smooth multiplier and its fixed derivatives are uniformly bounded since \(\sqrt{t^2-2ikt}=t-ik+O(t^{-1})\) on one branch. The complex phase has no critical point on the real wall. Its tangential differential would vanish only if \(n,v\) were both normal. Its norm is uniformly bounded below by compactness. Tangential integration by parts using the conjugate tangential gradient divided by its squared Hermitian norm gives a factor \(1/t\) each time, and the real part of the exponent is nonpositive. Additional powers from derivatives are absorbed by additional integrations. This argument includes nonisolated and flat support sets.

One has for \(\Re z>0\)
\[
 e^{-ikz} U_A(x+(b+z)n)
   =a_x e^{-i\delta z}+\int_0^\infty e^{-tz}g_x(t)\,dt,\quad
                      a_x=e^{ikd\cdot(x+bn)}.
\]
Here the left side means continuation from positive real \(z\). For a direct derivation of the kernel identity underlying native 39-filter, fix a source \(y\) and write \(L=b+z-n\cdot y,\ u=|x-\pi_{n^\perp}y|\). The Laplace representation of the scattered kernel after restoring \(e^{ikz}\), omitting \(1/(4\pi)\), is
\[
 \int_0^\infty e^{(ik-t)L}\fint_{S^1}e^{i\sqrt{t^2-2ikt}\,v\cdot(x-y)}\,dv\,dt .
\]
It solves Helmholtz by \(\xi^2=k^2\), is radial and analytic in the transverse variables locally for real \(x\) and \(\Re L>0\), and at \(u=0\) equals \(e^{ikL}/L\). A radial series in \(u^{2j}\) has successive coefficients fixed by \(4(j+1)^2 c_{j+1}=-(\partial_L^2+k^2)c_j\). Hence for real \(L>0\) the integral equals \(e^{ik\sqrt{L^2+u^2}}/\sqrt{L^2+u^2}\) by real analyticity. Integration on the wall is absolutely justified for \(\Re z>0\). The resulting profiles also obey
\[
      (\Delta_x+t^2-2ikt)g_x(t)=0,\qquad
                 g_x(0)=e^{ikb}F(n)/(4\pi).
\]
Proposition 314 now applies to every finite selection. The real line is not identically zero by its far asymptotic. Passing to increasing finite selections proves the sum bound.

For strictness, even if there are infinitely many real nodes, all have bounded positive height by the sum estimate. We treat infinite lists directly, since the support plane can contain a flat part of the physical wall.

For \(N\) selected real nodes with sum \(S_N\), use the notation of Proposition 314. The projection \(p_N\) of \(g_x\) to the interpolation space equals \(-a_x A^{-*}c\). If equality holds for the full sum \(S>0\), \(p_N\to g_x\) in \(L^2\) and \((A-A^{-*})c\to0\), using nested finite selections. There is uniform derivative control since
\[
          \|H\|_{\rm HS}^2=2 S_N^2-\sum_{j\le N}r_j^2\le2S^2
\]
by tracing \((H+H^*)^2\). On the closure of the increasing union, differentiation thus defines a bounded operator \(H_\infty\), with \(H_\infty+H_\infty^*=-c_\infty c_\infty^*\), since evaluation at zero has norm at most \(\sqrt{2S}\). The \(c_N\) are the orthogonal projections of \(c_\infty\). Compressing \(H_\infty\) on both sides to the increasing spaces gives convergence strongly for the operator and its adjoint, with uniformly bounded norms, hence for their exponentials. In particular \(p_N\to g_x=-a_x\exp(i\delta H_\infty^*)c_\infty\) and \(A_\infty c_\infty=A_\infty^{-*}c_\infty\). For \(n=d\), \(\delta=0\) and this gives \(g_x(0)=-2S a_x\). Evaluation agrees with the continuous value since the finite functions converge in \(H^1(0,\infty)\). This would make \(F(d)=-8\pi S\) real, contrary to \(\Im F(d)=k\|F\|^2/(16\pi^2)>0\) by the optical identity and the nonzero incident on the wall.

For \(\delta\ne0\), \(H_\infty\) is Hilbert–Schmidt by the same bound on each initial subspace in an adapted orthonormal basis. Hence \(A_\infty^*A_\infty-1\) is compact. If nonzero it has an eigenspace of finite positive dimension with eigenvalue different from zero. The argument of Proposition 314 makes that space invariant under differentiation with a skew-Hermitian restriction. This is impossible because no nonzero \(L^2(0,\infty)\) function has distributional derivative \(i\beta\) times itself for real \(\beta\). Thus \(A_\infty\) is unitary. Evaluation is still cyclic for the adjoint: for \(v\) in the closure the translate by \(s\ge0\) is \(\exp(sH_\infty)v\), by density and continuity of translation \(v(t)\mapsto v(t+s)\) in \(L^2\). Its value at zero is the continuous value \(v(s)\). Vanishing of every derivative pairing with \(c_\infty\) therefore forces \(v=0\). Unitarity again forces a scalar exponential, so each finite list has simple real nodes congruent modulo \(2\pi/\delta\). Boundedness makes the list finite.

At saturation, \(|g_x(0)|=2S\) since \(p_N\) on the full finite list is a unit scalar times \(c\). Thus \(S\) is fixed by \(F(n)\). For the fixed \(\delta>0\), only countably many such lists are possible, by specifying the cardinality and integer differences, then using their sum. For each list the scalar is fixed by \(g_x(0)\), so \(g_x(\cdot)\) belongs to a countable family of nonzero fixed functions. None occurs on a positive-area set of \(x\): at some \(t>0\) that would give a nonzero constant solution of the transverse equation everywhere by real analyticity. This proves the strictness.

Finally on \(S\) the total of \(A\) vanishes by continuity from \(E\), and the field of \(A\) is regular there by the height assumption. Integration by the ordinary surface area formula for orthogonal projection gives the estimate including its strict case. The argument does not assert that a bounded component of joint fluid has the end field.

# Proposition 316. The limiting space of all line tests coalescing at a support height

## statement

Use the Laplace transform \(\mathcal L_0 f(z)=\int_0^\infty e^{-tz}f(t)\,dt\). Let \(K_\Lambda\) be the closed span in \(L^2(0,\infty)\) of the test functions in Proposition 314, now allowing any countable list of positive real heights, with finite multiplicities and finite sum. Write \(P_\Lambda\) for its projection. For any sequence of such lists with largest height tending to zero and sums tending to \(S\in[0,\infty]\), one has strong convergence
\[
                P_\Lambda\ \longrightarrow\
                \mathcal H\,{\bf1}_{[0,2S]}\,\mathcal H ,
 \qquad
 \mathcal L_0(\mathcal H f)(z)=z^{-1}\mathcal L_0 f(1/z).
\]
Here \(\mathcal H\) is a unitary involution. For \(S=\infty\) the limiting operator is the identity. This limit controls the full least norm for interpolation of arbitrary line data already generated by an \(L^2\) profile, with **all** cross terms among the selected heights and derivative orders.

## proof

For real \(a>0\) the operator \(I-2a V_a\), where \(V_a f(t)=\int_0^t e^{-a(t-u)}f(u)\,du\), is an isometry by Fourier Plancherel after zero extension, since the multiplier is \((i\xi-a)/(i\xi+a)\). Its range is the orthogonal complement of \(e^{-at}\). In fact the kernel equation for its adjoint is \(f(t)=2a\int_t^\infty e^{-a(u-t)}f(u)\,du\), equivalent to \(f'=-af\) among these functions. The Laplace multiplier is \((z-a)/(z+a)\). The product of these isometries over a finite list has range \(K_\Lambda^\perp\) by its prescribed zeros and the codimension count, since codimensions add under composition of isometries. The independent derivative evaluations have the stated number by exponential polynomial independence.

For \(k_z(t)=e^{-\bar z t}\) and positive real \(z,w\), it follows that
\[
 \langle k_z,(1-P_\Lambda)k_w\rangle
   =\frac{B_\Lambda(z) B_\Lambda(w)}{z+w},\qquad
 B_\Lambda(z)=\prod_{a\in\Lambda}\frac{z-a}{z+a}.
\]
This passes to summable countable lists by increasing closed spans. At each fixed positive \(z\), when the largest height tends to zero the product tends to \(\exp(-2S/z)\), zero for infinite sum, by expanding the logarithms with relative error bounded by a constant times the squared largest height. The rule \(k_z\mapsto z^{-1} k_{1/z}\) for real \(z>0\) preserves all their inner products and is an involution. These vectors span densely by Laplace uniqueness (or by changing variables \(u=e^{-t}\) and using polynomial density for positive integral \(z\)). Thus the rule defines \(\mathcal H\) and gives its displayed formula by analyticity.

The limiting matrix element is precisely that of \(\mathcal H{\bf1}_{(2S,\infty)}\mathcal H\), by integration of the two exponentials. Density gives weak convergence and convergence to a projection gives strong convergence by expanding the squared difference on each vector. If the input profiles themselves converge in norm, contraction gives the same limit on those profiles. Finally interpolation amounts exactly to prescribing the projection, since the constraints are its inner products with the generating vectors.

# Proposition 317. Unequal physical columns passing simultaneous line norm constraints of unbounded order

## statement

Fix a true body \(A\) whose scattered field extends as a Helmholtz solution through its entire wall to a collar on the inside. Such bodies include balls. For \(|p_0|=1\) take the true translated body \(B=A+\epsilon p_0\) at the same prescribed incidence. For every finite \(C,L>0\), all sufficiently small positive \(\epsilon\) give the following simultaneously in both orders of the two bodies and for **every** oriented normal \(n\).

Call the first body \(D\) and the second \(H\). Use any \(b\) between their two support heights with \(b\) at least that of \(D\), and any \(x\) in the transverse projection of the part of \(\bar H\) at height at least \(b\). Consider any list as in Proposition 316 with largest height \(\le L\epsilon\) and sum \(\le C\). Prescribe the true values and listed derivatives of \(e^{-ikz}s_H(x+(b+z)n)\) on those nodes, using its continuation in the collar when necessary. Its least squared \(L^2\) cost in the Laplace representation is strictly less than \(M_D(x)\) of Proposition 315, even by a uniform positive margin depending on \(A,k,C,L\). This permits only actual exterior and wall nodes if desired. In particular one may use the genuine highest wall hit with a number of derivatives of order \(1/\epsilon\), or unrestricted infinite summable lists in the continuation. The bodies nevertheless have different FF4. This tests the norm inequalities, not equality of the profiles or of the individual data.

## proof

The collar assumption supplies an equivalent smooth compact interior source by cutting the continued scattered field to zero farther inside and applying \(-\Delta-k^2\). Its support has positive distance from the complement of the body. It and its translations with the appropriate constant incident phase represent the actual scattered fields in a fixed outer neighborhood. For balls one can also check the collar assumption by expanding the plane about the center in spherical harmonics. At radius \(R\) its degree \(l\) coefficients have size at most \(C^{l+1}/l!\) in angular \(L^2\), by the ordinary plane exponential series and orthogonality to lower-degree polynomials. Each scattered coefficient is the negative boundary coefficient times \(h_l^{(1)}(kr)/h_l^{(1)}(kR)\). These quotients grow at most geometrically for \(R/2\le r\le 2R\). Indeed the outgoing radial solution is
\[
 h_l^{(1)}(z)=(-i)^{l+1}e^{iz}z^{-1}
       \sum_{m=0}^l \frac{i^m(l+m)!}{m!(l-m)!(2z)^m}
\]
by substitution in the radial equation. Dividing the sum by its last term, the term \(j\) steps back is bounded by \((2|z|)^j/j!\) and converges for each fixed \(j\) to \((-iz)^j/j!\). This gives uniform convergence of the ratio to \(e^{-iz}\) on compact positive intervals. Finite degrees have no positive zero by the radial Wronskian. Thus the series extends through the sphere (local \(L^2\) convergence and the equation suffice).

Both profiles \(g_{D,x},g_{H,x}\) from the formula of Proposition 315 at \(b,n\) now have common exponential decay at large \(t\), uniformly for small translations in the stated ranges. This follows directly from the fixed positive interior source margin in the exponent. Consequently whenever \(\epsilon\to0\) take a subsequence with limiting \(n,b,x\); the base \(x+bn\) is a genuine support point of \(A\), by compactness. Both profiles converge in \(L^2\) to the same \(g_*\) there, independently of which body went first. This conclusion uses only continuity of the angular mean, with a local orthonormal frame. The Laplace identity holds at the trial heights for the second body too by the interior representation.

At the limit \(\mathcal H g_*\) cannot have bounded support. Otherwise \(f(z)=\mathcal L_0g_*(z)\) on the right half-plane would have the form
\[
                   f(z)=z^{-1}\int_0^T e^{-u/z}(\mathcal H g_*)(u)\,du.
\]
This extends holomorphically to \(\mathbb C\setminus\{0\}\) and decays at infinity. Yet the original profile decays exponentially, so \(f\) is regular at zero. Liouville would give zero, contradicting \(f(0)=-e^{ikd\cdot(x+bn)}\) at the true support. In particular \(\|{\bf1}_{(2C,\infty)}\mathcal H g_*\|_2^2>0\).

If the uniform gap failed, take such a subsequence also with converging height sums, of limit \(S\le C\). The least cost for the second profile is \(\|P_\Lambda g_{H,x}\|^2\). Proposition 316 makes the limiting difference from \(M_D(x)\) equal to \(\|{\bf1}_{(2S,\infty)}\mathcal H g_*\|_2^2>0\), a contradiction. Finally the translated pattern is \(e^{ik\epsilon(d-\theta)\cdot p_0}F_A(\theta)\). Since \(F_A\) is nonzero on an open set, this is different for every positive translation length. This test does not assert that any wall interpolation would be sufficient to match in the full common exterior.
