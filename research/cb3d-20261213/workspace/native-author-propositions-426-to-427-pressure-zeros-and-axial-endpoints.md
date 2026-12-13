# Proposition 426. The outgoing axial derivative detects every finite-order wall failure, including pressure zeros

## statement

At any point of a complete physical wall where the line parallel to \(d\) has finite contact order, the total \(U\) extends analytically from its own fluid if and only if \((\partial_d-ik)U\) does. No nonvanishing of any pressure at the point is needed. The outgoing field in this test has the measured pattern \(ik(\theta\cdot d-1)F(\theta)\). The contact order is that of a local smooth defining function restricted to the line.

## proof

Only the reverse implication is needed. Take \(t\) along \(d\) with the point at zero, and \(b=(x,y)\) transverse. The constant phase from translating the origin is immaterial. Write \(f=e^{-ikt}U\) and use the **pair of real components** of \(f\) when taking determinants. Its axial derivative extends analytically. If a half-interval of the axial line is in the fluid, integrate that derivative from a nearby point as in Proposition 424. We are left with the wall
\[
             x=\phi(y,t),\quad x>\phi(y,t)\ \text{in the fluid},
       \qquad \phi(0,t)=a t^m+O(t^{m+1}),\quad a>0 ,
\]
where \(m\ge2\) is even and \(\phi(0,0)=0,\ \nabla\phi(0,0)=0\). On any sufficiently narrow open sector \(S\) in \(z=x+iy\) about the positive real axis and for sufficiently small \(|z|\), \(t=0\) is in the fluid. The interval from zero in the positive \(t\) direction ends at a transverse root
\[
                  t=T(b)=(x/a)^{1/m}(1+o(1)).
\]
Indeed \(\phi(y,t)-\phi(0,t)=O(y^2+|yt|)\), with derivative difference \(O(|y|)\). On \(0\le t\le C x^{1/m}\) the error is \(o(x)\). On every fixed compact interval of positive rescaled \(t/x^{1/m}\) the rescaled graph converges with first derivatives to the corresponding power. This proves both the first-root property and smoothness of \(T\) at interior base points.

As in Proposition 424, choose the analytic drift solution \(H\) with \(H_t=f_t\), now with \(l=0\). In real components on each of these intervals,
\[
                      f=H+c(b),\qquad \Delta_b c=0 .
\]
The harmonic pair \(c=f(b,0)-H(b,0)\) has smooth one-sided jets at the sector vertex with Taylor remainders to every order by the smooth physical extension up to the wall. On the sector
\[
                      c=A(z)+B(\bar z),\qquad B(w)=\overline{A(\bar w)}
\]
for a holomorphic pair \(A\) and its reflected pair on the conjugate sector. Indeed the Wirtinger derivatives \(c_z\) are holomorphic and can be integrated on the sector, with the real constants of integration split equally. Their one-sided smooth derivatives give Taylor expansions of \(A,B\) to all finite orders with the ordinary remainders on smaller closed sectors, by integration along segments. In particular the limits at zero exist (the derivatives are bounded and the sector is convex). Use the independent variables \(z,w\) in the analytic extensions, so \(x=(z+w)/2,\ y=(z-w)/(2i)\). Put
\[
  E=H(z,w,t)+A(z)+B(w),\qquad
  D(z,w,t)=\det\big(H_t,\ H_w+B'(w)\big).                            \tag{426.1}
\]
We have
\[
                    E_1=E_2=D=0
\]
at \(w=\bar z,\ t=T(b)\). For \(D\) this follows by differentiating the two endpoint identities with respect to \(\bar z\), requiring just a smooth real endpoint. The determinant is analytic in the full \(z\)-disk, the punctured \(w\)-sector and the \(t\)-disk.

It is essential that \(D\) is not identically zero there. Otherwise on the real fluid box inside these intervals we would have
\(\det(f_t,f_x)=\det(f_t,f_y)=0\) by taking real and imaginary parts, since \(\partial_w=(\partial_x+i\partial_y)/2\). Where \(f_t\ne0\) the field would have real rank at most one, contradicting Proposition 32. The derivative \(f_t\) cannot vanish on an open set: the outgoing derivative would vanish throughout the own fluid, while its pattern is nonzero.

**A product of sectors for root elimination.** Choose a real component \(H_1\) whose \(t\)-derivative is not identically zero, interchanging labels if needed. Let \(j\ge0\) be the least total transverse order occurring in its analytic \(t\)-derivative (as a series in \(z,w\) with analytic coefficients in \(t\)). Choose the component to attain the least order for the pair. The leading homogeneous polynomial at this order is harmonic in \(b\): the order \(j-2\) part of the differentiated drift equation gives this since all \(t\)-terms involve orders at least \(j\). For \(j<2\) it is automatic. Thus in \(H_1(z,w,t)-H_1(z,w,0)\) the leading part is
\[
 \begin{cases}
       a_0(t),& j=0,\\
       a_1(t)z^j+\overline{a_1(\bar t)}\,w^j,& j>0,
 \end{cases}
\]
with the indicated analytic coefficient nonzero as a germ and vanishing at \(t=0\). On the real sector \(E_1(z,\bar z,0)=O(|z|^j |T|)=o(|z|^j)\) by the endpoint equation. Its Taylor polynomial through degree \(j\) must therefore vanish identically. The complexified expression \(E_1(z,w,0)\) is \(O((|z|+|w|)^{j+1})\) on the two sectors, since the formal change between \((x,y)\) and \((z,w)\) is invertible.

Set \(z=\lambda w\) and keep \(|\lambda|\) bounded. Then \(w^{-j}E_1(\lambda w,w,t)\) differs by \(O(|w|)\), uniformly for \(t\) in a fixed small complex disk, from
\[
        a_0(t)\quad\text{or}\quad a_1(t)\lambda^j+\overline{a_1(\bar t)}
                                                               \tag{426.2}
\]
respectively. The order of (426.2) at \(t=0\) is a fixed positive integer except for finitely many \(\lambda\), all on the unit circle, since the two conjugate coefficients have the same order and equal leading moduli. Choose a real-base direction \(\arg z=\gamma\) inside \(S\) with \(\lambda_0=e^{2i\gamma}\) avoiding those values. On the entire closed segment from zero to \(\lambda_0\) the leading coefficient is bounded away from zero. It remains so on a sufficiently thin open neighborhood of that segment. Thus there is a circle \(|t|=\delta\) on which (426.2) has a uniform positive lower bound there, and its only zero inside is zero, counted at the indicated order.

Use the connected open parameter region
\[
 0<|w|<\epsilon,\quad |\arg w+\gamma|<\eta,\qquad
 0<|\lambda|<1+\eta,\quad |\arg\lambda-2\gamma|<\eta ,
\]
for sufficiently small \(\eta,\epsilon>0\), with angles taken locally. This keeps \(\lambda\) in that neighborhood and \(z,w\) strictly inside their sectors. The argument principle gives a fixed positive finite number of roots in \(|t|<\delta\) for \(E_1\), with none on the circle. Throughout this region **at least one** such root also kills \(E_2\) and \(D\). Indeed for an auxiliary scalar \(u\) form the product over the roots of \(E_2+uD\), including multiplicities. The coefficients in \(u\) are holomorphic in the parameters, as is seen by computing power sums with the logarithmic derivative of \(E_1\) on the circle and applying Newton identities. They vanish on the open real-base patch by (426.1), since \(T\to0\). In \(z,w\) coordinates this is an open subset of the maximally real plane \(w=\bar z\), and the parameter change is locally invertible for \(w\ne0\). The identity theorem gives vanishing identically. A finite product of linear polynomials is identically zero only if one factor vanishes identically.

**Freezing one opposite coordinate.** Fix \(w\) in the indicated sector such that \(D(z,w,t)\) is not identically zero in \(z,t\); such a choice exists by (426.1) and identity. Divide by a power of \(z\) so that the resulting analytic function has a nonzero restriction as a function of \(t\) at \(z=0\). Enlarge the \(t\)-circle slightly within the original analyticity box, if necessary, to avoid its finitely many zeros on the circle at \(z=0\). For \(|z|\) small its inside roots now give, for each \(i=1,2\), a monic polynomial in \(X\) with coefficients analytic even at \(z=0\), namely the product of
\[
                      X+H_i(z,w,t)+B_i(w)
\]
over these roots. The simultaneous-root assertion shows that \(A_i(z)\) is a root on an open subsector down to zero, since \(\lambda=z/w\) can tend to zero at this fixed \(w\). In particular the product cannot be empty.

A holomorphic function on that subsector with Taylor asymptotics to all orders satisfying such a polynomial extends analytically at zero. Indeed its formal series converges by the simple-root reduction in Proposition 424, which also works for complex coefficients. Any nonzero flat difference from that convergent root is impossible by expanding the polynomial about it and comparing the first nonzero analytic coefficient with the remaining higher powers of the difference. Thus \(A\) extends and so does its reflection \(B\). This gives the analytic extension of \(f\), and hence of \(U\), agreeing first over the interior sector and then throughout the local connected side by identity.

No spatially varying incoming parameter or analytic extension through material was postulated. The complex separation into two one-variable functions uses precisely the cancellation \(k^2-\kappa^2=0\).

# Proposition 427. The two ends of every axial segment of physical continuation failures survive the outgoing filter

## statement

On an arbitrary original wall \(M\), let \(S\) be the closed set where the total does not extend analytically across the wall from the own fluid. Let \(S_1\) be the corresponding set for \(V=(\partial_d-ik)U\). For each real line \(L\) parallel to \(d\), the endpoints of every connected component of \(S\cap L\), including any singleton component, belong to \(S_1\). In particular
\[
   S_1\subset S,\qquad
   \operatorname{conv}(S_1\cap L)=\operatorname{conv}(S\cap L)
   \quad\text{for every such }L .
\]
The coincident convex hulls here are taken separately on each line, with the empty hull allowed. If \(V\) extends through the entire physical wall, then so does \(U\). This does not require finite type. The test is local on the boundary and is distinct from convex support of representations of the free germ by compact sources.

## proof

Suppose \(a\in S\setminus S_1\). By Proposition 426 the contact is flat to all orders. Use its coordinates, drift primitive \(H\), harmonic remainder at \(t=0\), real pair \(E\) and choice of the first component with least transverse derivative order \(j\), all centered at \(a\). Here \(x=\phi(y,t)\) is the wall and the fluid has \(x>\phi(y,t)\). We have \(\phi(0,t)=O_N(|t|^N)\) for every \(N\).

If \(\phi(0,t)>0\) at arbitrarily small positive \(t\), then for **every** \(b\) sufficiently close to zero in the inward sector about the \(x\)-axis the first positive endpoint \(T(b)\) of the fluid interval containing zero exists and tends to zero. Indeed for each small upper bound on \(T\) one may first fix a positive value of \(\phi(0,t)\) below that bound on \(t\), and then take \(b\) small enough to be in the material at that \(t\). No transversality of this first endpoint is needed. On the sector \(x\asymp |b|\), and
\[
 x=\phi(0,T)+O(y^2+|y|\,|T|).
\]
Consequently \(x=O_N(|T|^N)\) for all \(N\).

As in Proposition 426 the equation \(E_1(z,\bar z,T)=0\) implies \(E_1(z,\bar z,0)=o(|b|^j)\) throughout the open sector, so its Taylor jet through \(j\) vanishes. Choose a fixed ray \(z=r e^{i\gamma}\) in the sector on which the order-\(j\) term of \(H_1(b,t)-H_1(b,0)\) is \(r^j h(t)\) with \(h\) a nonzero analytic germ, vanishing at zero. Such a ray exists because the leading homogeneous term is nonzero. The endpoint equation divided by \(r^j\) now gives
\[
                         h(T)=O(r).
\]
The remainders are uniform as \(T\to0\) by analyticity of \(H\) and smoothness at \(t=0\). Taking \(N\) greater than the order of \(h\) contradicts \(r=O_N(|T|^N)\). Negative sequences are excluded by the identical estimate with negative endpoints.

Thus \(\phi(0,t)\le0\) on an interval about zero. If it is strictly negative anywhere sufficiently close to zero, integrate the extended \(f_t\) from such a point of the own fluid on the axis. The resulting analytic primitive agrees with \(f\) on an open subset and across the small connected fluid box by identity. In detail one can use a transverse disk of radius \(\rho\) about zero at that starting height and shrink \(\rho\) to ensure interior data on the disk. For \(y=0,\ 0<x<\rho\) the entire segment to height zero lies in the fluid, giving agreement on an open set near these points. The analytic extension at zero follows by restriction to a smaller connected one-sided neighborhood. This contradicts \(a\in S\). We conclude that a whole open axial segment through \(a\) lies on \(M\).

Every sufficiently close point of this segment also belongs to \(S\). If the total extended through one, integrate \(f_t\) from its analytic transverse data. Again the segments \(y=0,\ x>0\) provide agreement on an open patch of fluid all the way back to the original point, giving the same contradiction. Thus \(a\) is interior to an interval of \(S\cap L\). Compactness of the wall now gives the endpoint assertion. The inclusion \(S_1\subset S\) follows by differentiation.

The argument neither assumes nor proves that the filtered field extends through the unknown obstacle. In a strict inclusion the analytic continuation through the outer wall provided by the inner total already extends both fields there. The obstruction at the inner wall remains.
