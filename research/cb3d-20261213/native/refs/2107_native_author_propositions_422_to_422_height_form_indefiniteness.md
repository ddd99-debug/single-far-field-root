# Proposition 422. Infinite positive and negative index using just two intervals of heights and one transverse offset

## statement

Suppose two distinct original bodies give the same column. Extend the totals by zero through the respective solids, denoting them by \(U_D^0\). Fix **any** unit vector \(n\), set \(x=y+tn\), \(y\in n^\perp\), and define the following transverse \(L^2\) vectors at almost every height:
\[
                V_D(t)(y)=\partial_n(U_D^0-p)(y+tn).
\]
Let \(I\) be any bounded open interval of heights meeting the projection of
\((A\cap G_B)\cup(B\cap G_A)\). Let \(J\) be any bounded open interval strictly above both bodies and disjoint from \(I\). For \(b\in n^\perp\) and scalar complex tests \(a,c\) supported in \(I,J\) respectively, put
\[
 \mathcal L_{D,b}(a,c)(y)=\int_I a(t)V_D(t)(y)\,dt
                              +\int_J c(T)V_D(T)(y+b)\,dT .
\]
Then, outside a countable union of proper real analytic zero sets in the offset plane, the Hermitian form
\[
               \|\mathcal L_{A,b}(a,c)\|_2^2-\|\mathcal L_{B,b}(a,c)\|_2^2       \tag{422.1}
\]
has infinite positive and infinite negative index, even on smooth compactly supported tests. One offset works for all such intervals for the given direction, and can be arbitrarily small. The same assertion holds for intervals strictly below both bodies.

For \(n\perp d\) and a strict nesting the diagonal section energies alone are ordered by Proposition 301. No ordering up to finite rank survives in (422.1). The offset changes the comparison of two transverse functions, with no physical change of incidence.

## proof

At large transverse radius and bounded heights the outgoing layer gives \(V_D=O(|y|^{-2})\), since differentiation of the distance in direction \(n\) gains a factor \(O(|y|^{-1})\). On bounded sets the gradients are bounded, with no surface distributions by the zero total trace. Thus all maps are bounded on the indicated scalar \(L^2\) spaces. Rellich gives a common outgoing end \(s\) and a compactly supported difference
\(v=V_A-V_B=\partial_n(U_A^0-U_B^0)\).
In particular the \(J,J\) block of (422.1) is zero.

First, the functions
\[
             f(y)=\int_I a(t)\overline{v(t,y)}\,dt,\qquad a\in C_c^\infty(I),
                                                                            \tag{422.2}
\]
form an infinite-dimensional space with fixed compact support. There is a product box in the indicated private open volume over a subinterval of \(I\). There \(v\) is up to sign \(\partial_n U_D\) for the body with fluid in the box. If the space were finite dimensional, restriction to a smaller transverse disk and approximation of height delta derivatives would put all \(\partial_n^j\bar U_D\), \(j\ge1\), at any one interior height in that finite-dimensional space. For every fixed \(N\), the columns of orders \(1,\dots,N\) are independent at some height in the box. To see this, repeat the transverse Taylor determinant argument of Proposition 420. On a high whole plane the transverse Fourier densities of these columns away from the atoms are a nonzero common amplitude on an open disk times \((-i\sqrt{k^2-|\eta|^2})^j\). The powers are independent there. Hence the determinants cannot all vanish in the box, since they are real analytic throughout that own exterior. This proves the assertion. No agreement of continuations on a bounded joint chamber is involved.

For any \(f\) in (422.2) consider the outgoing field on the upper free half-space
\[
           R_f(x)=\int_{n^\perp} f(y)\,\partial_n s(x+y)\,dy .
\]
Its pattern is
\(ik(\theta\cdot n) F(\theta)\widehat f(-k\theta_\perp)\),
using the negative exponential Fourier transform, by compact support. The off-diagonal test pairs exactly with \(R_f(b+Tn)\), up to conjugation of the free test coefficient. If that analytic function of \(T\) vanishes on \(J\), the rotational average of \(R_f(b+x)\) around the \(n\)-axis is zero on its upper half-space. Indeed it is analytic there and its expansion at the axis in powers of \(|x_\perp|^2\) has first coefficient identically zero on \(J\). Successive coefficients satisfy \(4(j+1)^2 c_{j+1}=-(\partial_T^2+k^2)c_j\) by Helmholtz. Analytic continuation proves vanishing and thus zero pattern on the upper hemisphere. Taking that average in the far field, for every \(0<r<k\) we obtain
\[
 B_b f(r)=\int_{\mathbb S^1\subset n^\perp}
  e^{ir\omega\cdot b} F\left((r\omega+\sqrt{k^2-r^2}\,n)/k\right)
                               \widehat f(-r\omega)\,d\omega=0 .       \tag{422.3}
\]
The normal derivative factor is nonzero here. Consequently the rank on \(J\) is at least that of \(B_b\).

Choose \(f_1,f_2,\ldots\) from (422.2) whose Fourier transforms have strictly increasing finite orders of vanishing at zero. This is possible since finite jets impose only finitely many linear conditions, and a nonzero compactly supported function has a nonzero entire Fourier transform. Choose a transverse real unit \(\beta\) for which each leading polynomial is nonzero at \(-\beta\). Also require
\[
                 r\longmapsto F((r\beta+\sqrt{k^2-r^2}\,n)/k)
\]
not identically zero. The first exclusions are countably many finite sets and the last condition holds on a nonempty arc by the nonzero measured pattern. For each \(N\) we can choose \(N\) radii \(r_i\in(0,k)\) giving an invertible matrix of these common factors times \(\widehat f_j(-r_i\beta)\), \(1\le j\le N\). Indeed the restrictions are independent by their distinct orders and multiplication by a nonzero analytic function preserves independence.

Now \(\det[B_b f_j(r_i)]\) is entire in the two complex coordinates of \(b\). At \(b=-iL\beta\), divide each row by \(\int_{\mathbb S^1}e^{Lr_i\omega\cdot\beta}d\omega\). The resulting probability weights concentrate at \(\beta\) as \(L\to\infty\) by the strict maximum there. Thus the normalized determinant tends to the chosen nonzero determinant. It cannot vanish identically for real offsets, by the identity theorem in each coordinate. Its squared modulus defines a proper real analytic exceptional zero set. Taking the countable union over \(N\) proves infinite off-diagonal rank. Restricting first to rational subintervals and taking one further countable union covers all intervals. Lower intervals follow by reversing \(n\), changing only common signs and height orientation.

Finally for every \(N\) take \(N\) tests in each interval giving an invertible off-diagonal block. Existence of the free tests follows by separation of independent functions on \(J\) by smooth compact tests. After changing bases the matrix has blocks \((H,\mathrm{Id};\mathrm{Id},0)\) with \(H\) Hermitian. Replacing the second coefficient vector by itself minus half \(H\) times the first gives inertia \((N,N)\). This proves both index statements.

The upper block and its analytic radiation use the single true column. The private block (422.2) still depends on where the physical fields stop. Neither positivity nor a finite-index bound for this difference is inferred from the Dirichlet condition.
