# N131. All returns of the profile periods to the exterior product

Use N129 with an axis-meeting inner disk, its actual first inward full-profile surface \(X\), and the coefficient-one pure experiment. No Green assumption is needed in this note. We consider **arbitrary transport of the marked relative integral** starting with (4) of N129, including histories with both coordinates in the inner disk. Whenever \(a,c\) are again in the physical exterior \(E\), with \(a,c,T\) distinct, the unweighted continued pair is of the form
\[
                         H+nW,\qquad n\in 2\mathbb Z+1.               \tag{1}
\]
Here \(H\) is the same entire half-sum as at the start, and \(W\) is either local cosine determination from the original exterior. Changing that reference determination reverses the sign of \(n\). The conclusion is an inclusion of the possible increments, with no assertion that each integer occurs. The profile and cosine conventions, the transposition \(b=-c\), and the local system must be those of N129.

In particular if two transported zero-curve germs in the exterior product have the same projected nonconstant analytic curve, **their full solution germs are equal**. On a regular real physical arc of the outer wall a return to that arc has its original full germ. This conclusion also holds on a true analytic arc of the inner wall if the two germs there can be compared on a common exterior product neighborhood and by continuation to the arc. For the latter formulation one needs equality of the projected curve after that continuation, not a second real-wall determination inferred from a one-sided real limit alone.

## 1. A primitive for interior cycles and for the circuit near infinity

Let \(M_-\) be the preimage in \(X\) of an open Jordan disk slightly larger than the closed inner signed section \(K\), chosen with closure disjoint from \(a,c,T\). Such a choice is possible also when the three points are close to the boundary. Over a collar of its rim there is just the physical sheet. Write \(s\) for the argument of the characteristic profiles and \(t\) for their second argument. Take \(s\in M_-\), and join \(T\) to \(c\) in the exterior of the disk, avoiding \(a\). Along this vertical path the actual weighted cosine profile
\[
           Y(s,t)=\sqrt{s-t}\,W(s,t)
\]
is available up to the common sign of the profile, with \(Y(s,T)=F(s)\). This is exactly where the full-profile surface is used. For the Riemann kernel \(R(a,c;s,t)\) use its regular value 1 at \(t=c\), continued backwards along the same path. Its two slots obey (1) of N129 in \(s,t\), as follows either by the symmetry of the source and evaluation pairs in (2) of N129 or the same mixed differentiation. It is single valued in \(s\) on the projected disk along this continuation, since \(t,a,c\) all stay outside. Then
\[
 \partial_s\left[Y(s,c)-\int_T^c R_t(a,c;s,t)Y(s,t)\,dt\right]
                       =R(a,c;s,T)F'(s).                              \tag{2}
\]
Indeed \(\partial_s(R_tY)=\partial_t(RY_s)\), and \(R(a,c;s,c)=1\). The primitive has the same sign changes as \(F\) on every loop on \(M_-\) by continuation on the vertical path. Thus the period with this kernel is zero on every closed one-chain with the compensating sign coefficients. This integration by parts does not require a single projected choice of the profile on the plane.

It holds for **both** independent kernel coefficients. To see this, continue in \(c\) once around \(a\) while staying outside the disk and avoiding \(T\), using a connecting path to a small loop. For each \(s\) the cross ratio
\[
           \zeta=\frac{(a-s)(T-c)}{(a-c)(s-T)}
\]
has a pole at \(c=a\). The monodromy at infinity on the two kernel coefficients has a repeated eigenvalue \(-1\) and just one eigenline, with primitive integral eigenvector reducing modulo 2 to \((1,1)\). For example, in a basis based at \(-1<\zeta<0\), the positive circuits at zero and \(-1\) in column notation give
\[
           A=\begin{pmatrix}1&-2\\0&1\end{pmatrix},\qquad
           C=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]
These follow from the negative \(1/\pi\) logarithm coefficient of the regular hypergeometric solution at the opposite endpoint and the factor \(-i\) in the second basis vector. The products \(CA,AC\) and their inverses give the asserted eigenline property; conjugations from changing paths are trivial modulo 2. The kernel in (2) starts with its regular vector at \(\zeta=0\), hence reduces to \((1,0)\), so is moved to an independent vector. The zero-period identity continues identically to zero. The two coefficients so obtained span over \(\mathbb Q\), and the sign homology is the same for both, since the kernel has trivial \(s\)-monodromy over the disk. This proves that the period map on the whole interior homology is zero.

Exactly the same primitive works on a circle of sufficiently large \(|s|\) in the physical exterior, choosing the vertical path and the \(c\)-continuation inside the circle. Here the weighted profile has trivial sign around this circle: the cosine sign and the sign of \(\sqrt{s-t}\) both reverse. The kernel has trivial monodromy in \(s\) around that circle as the cross ratio is regular and avoids \(0,-1,\infty\) near \(s=\infty\). Thus both classes carried by the circle at infinity have zero period too. The argument does **not** require that the profile be holomorphic at infinity.

## 2. Reduction to the physical three endpoints

For clarity all statements about dimensions here use rational coefficients. Integrality and parity are recovered on actual chains below. The monodromy around a collar of \(K\) inside the chosen disk is \(-I\): \(dF\) changes sign while the two kernels do not. Both degree-zero and degree-one homology of this annulus with the local system vanish, by the invertibility of \(-I-I\). Thus relative homology splits as the direct sum from the interior and the ordinary planar exterior of the rim, with the three marked circles \(a,c,T\) relative on the latter. This follows by cutting chains in the collar and closing their boundaries there, or by the exact sequence of the union. The first summand was just killed.

The exterior calculation can be made at a convenient configuration. Move both parameters in \(E\) to the initial neighborhood of \(T\) with \(c<T<a\) on the translated real coordinate line. In this notation the inequalities mean negative and positive real offsets. This can be done avoiding coincidences and \(T\), in the exterior of a common slightly smaller rim. Transport along such an exterior path exists for any class, as all the moving points are in one physical sheet; the interior supports are unaffected. For the determination of the relative periods it therefore suffices to do the calculation here and continue back. The cosine on this exterior product changes at most by sign.

Choose a base point just above \(T\) and short spokes to \(a,c,T\) with no interior intersections. Use signs as in (4) of N129, with continuation from the right to the left leg above \(T\) in the \(s\)-plane. A spoke to the inner rim may be placed in the sector between the \(T\) spoke and the \(a\) spoke, passing across the free open interval between \(T\) and \(a\) and then to the rim. The positive peripheral word enclosing all four holes can consequently be read in the cyclic order \(a,c,T,K\), starting just before the \(a\) spoke. Indeed the first three small points in left-to-right order are \(c,T,a\); the counterclockwise outer boundary goes from right to left across its top. A stem for the enclosing circuit may occupy the gap before the \(a\) spoke, and changing the stem only changes the arbitrary initial vector of the circuit. In this configuration the two small peripheral matrices at \(a,c\) are \(A,C\) as displayed above. More explicitly the upper \(s\) half-plane maps to the lower \(\zeta\) half-plane by the displayed real Möbius map in translated coordinates. The regular solutions on the two spokes are transported from the interval \((-1,0)\) through that half-plane, with the factor \(-i\) on the left as in N129. Neither small circuit changes the sign of \(F\). The matrix at the fixed \(T\) is thus
\[
                  J=-(CA)^{-1}=\begin{pmatrix}3&-2\\2&-1\end{pmatrix},
\]
since the inner rim matrix is \(-I\) and the circuit at infinity has matrix \(I\).

In the relative group a loop following a spoke to a relative circle and back with input \(v\) is exactly its spoke with coefficient \((I-M)v\), where \(M\) is the peripheral matrix. This follows by putting the circular part in the relative boundary. Retraction onto spokes and circles therefore describes a class by the three arbitrary radial coefficient vectors, with the remaining base boundary canceled by a unique rational coefficient on the inner rim circuit. No relation is imposed among those vectors: cut the planar surface along the spokes, or retract the surface to the three relative circles joined to the base and the additional rim loop. This also follows by the cellular chains of that graph modulo the relative circles.

At a moving endpoint the original regular coefficient has zero class over \(\mathbb Q\) in the coinvariants. This condition survives transport. At \(T\) the initial pair of legs together has coefficient \(-(1,1)^t\) in the chosen spoke convention, which is also zero in the rational coinvariants of \(J\). To check the convention, split the two integrals from \(T\) along the short common spoke to the base and then to their two endpoints. Near \(T\) the short arcs used in this splitting give vanishing contributions by N129, and the sign of \(\sqrt{s-T}\) on the left leg is \(+i\) times \(\sqrt{T-s}\). The radial vectors of every transported physical class are thus of the form
\[
                l_a(1,0)^t,\quad l_c(0,1)^t,\quad l_T(1,1)^t .
\]
In fact **all three scalars are odd integers**. Even though closing in the inner rim used rational coefficients, the portions near the marked circles come from the unchanged integral chain. Cutting off and closing at the rim does not change their integral coinvariant classes at the three endpoints. At each small circle the image of \(I-M\) on the integral lattice is twice the primitive displayed line. The reduced mod-two classes transported from (4) are nonzero at each, in particular at the unique exterior lifts after return. Equivalently choose the spokes with integral radial coefficients before closing the remaining base boundary at the rim. This proves the parity assertion.

Start the enclosing circuit with \((x,y)^t\). After the first, second and third loops the vectors are \((x-2y,y)^t,\ (x-2y,2x-3y)^t,\ (-x,-y)^t\). Its radial scalars are therefore
\[
                      (2y,\ -2x+4y,\ 2x-2y).
\]
They span exactly the plane \(l_a-l_c-l_T=0\), annihilated by §1. The initial physical chain has radial scalars \((1,1,-1)\), so \(l_a-l_c-l_T=1\). It follows that the continued weighted cosine period is \((l_a-l_c-l_T)\) times the initial period. The remaining sign in dividing by \(\sqrt{a-c}\) changes at most the sign of this odd integer. This proves (1).

## 3. Why the prescribed plane matters

If \(n_1\ne n_2\) and the two germs share a projected analytic zero curve, subtraction gives \(W=H=0\) there. The actual \(H\) is the prescribed plane plus the entire compact-source sine-layer correction and its conjugate in the sense of NAG-04. The no-common-curve theorem there rules this out. This is a use of the full unit incident plane in both determinations. The linear period reduction alone does not give such a restriction for a general Herglotz change of incidence. If a measured real arc lies at the limiting entrance rather than in the open product, one can also use the nonaccumulation of real simultaneous zeros of \(H\) on it directly whenever the limiting physical determinations in (1) are available there.

The period calculation leaves two obstacles. First, disappearance of purely homological information on the exterior does not show it can be discarded at no cost before reentry. Second, a point at which one or both projections are still inside the signed disk need not admit this exterior decomposition: the ring then encloses additional moving punctures, and the proof of vanishing for the two interior coefficients no longer applies. Neither an exterior multiplier change nor its absence alone rules out two whole physical walls.
