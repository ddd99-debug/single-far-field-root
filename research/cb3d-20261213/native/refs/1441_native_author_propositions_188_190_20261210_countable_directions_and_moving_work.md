# Proposition 188. A fixed zero room admits at most countably many incident directions

## statement

Let \(W\) be the bounded connected open set of Proposition 186. Fix \(k\) and let \(m\) be its real Dirichlet multiplicity at \(k^2\). Range over smooth admissible bodies and directions for which \(W\) lies in the own fluid and both real quadratures of the total field belong to \(H^1_0(W)\). The set of possible incident directions is countable. For \(m\le3\) and fixed \(d\), the set of realizing bodies is countable and each member is isolated in the Hausdorff topology on the closed materials. For \(m=2\), bodies sharing a path from \(W\) to infinity have the same oriented direction and the same calibrated far field. Varying the direction here describes possible realizations of the room. Each realization uses one unit plane.

## proof

Fix \(o\in W\). There is a countable menu of polygonal paths from \(o\) with a final ray to infinity such that each possible material misses a member with positive clearance. In the connected own exterior choose a path to a positive coordinate-axis point beyond a ball containing the material, continue along the axis, and approximate its compact part by a polygonal path with rational intermediate vertices. Its clearance persists for materials sufficiently close in Hausdorff distance.

On one such path pick one realizer per unoriented axis. Every real linear relation on \(W\) between their pairs of quadratures continues to the free end for any finite selection. There its plane-wave part decays as \(O(r^{-1})\). The mean square on large spheres tends to the sum of squared plane coefficients since the spherical mean of \(\exp(ik r(d_i-d_j)\cdot\theta)\) tends to zero for distinct directions. Thus the quadratures for distinct unoriented axes are independent. At most \(\lfloor m/2\rfloor\) axes can occur on each path.

At fixed \(d\), Proposition 186 gives at most one full column per path if \(m\le3\). Each exact column has finitely many bodies by C023. Every sufficiently close realizer shares the chosen positive-clearance path and hence belongs to this same finite fiber. For \(m=2\), any second field on the path is a complex linear combination of the first and its conjugate by restriction to \(W\) and continuation. Opposite incidence forces the second field to be the conjugate of the first by comparing the two plane coefficients at the end. Its scattered part would be both incoming and outgoing and consequently zero, incompatible with the unit plane Dirichlet trace. Equal orientation forces equality of the two fields there. Native record 72-QP5.

# Proposition 189. Countability in a complex affine plane of far fields under a spatial rank condition

## statement

Fix the original \(k,d\) and a complex affine plane \(L\) containing three affinely independent physical far fields. Write \(U_0=p+s_0\), \(v_i=s_i-s_0\) for \(i=1,2\) from their true exterior solutions. If \(Z=(v_1/U_0,v_2/U_0)\) has real differential of rank three somewhere in the unbounded joint exterior where \(U_0\ne0\), at most countably many admissible original bodies have far field in \(L\). A sufficient angular test is real rank two of \((F_2-F_0)/(F_1-F_0)\) at a direction where the denominator is nonzero.

## proof

Changing affine basis changes \([U_0:v_1:v_2]\) by an invertible complex projective transformation. Clearing powers of \(U_0,\bar U_0\) in the minors and continuing real analytically shows that arbitrarily distant points have rank three, for any basis. In the unbounded common fluid of a chosen triple put \(z=Z\), \(V=(F_1-F_0,F_2-F_0)\). Physical coordinates \(c\in\mathbb C^2\) in \(F=F_0+c\cdot V\) are uniformly bounded by the optical identity \(\Im F(d)=\kappa\|F\|_2^2\), \(\kappa=k/(16\pi^2)\), since the Gram matrix of \(V\) is positive definite.

Where the rank is three, choose a real normal to the image three-plane \(T\subset\mathbb C^2\) using the signed three-row minors of the derivative. Take its complex conjugate as covector \(w\) for the complex bilinear pairing. The complex line \(\ker w=T\cap iT\) is the unique complex line in \(T\). If a candidate wall has equation \(1+c\cdot z=0\) locally in the triple's fluid, its two tangents map into a complex line in \(T\). Thus \(c=-w/a\), \(a=w\cdot z\). Substitution into the optical equation gives the analytic obstruction
\[
 P_0=\Im\!\left(F_0(d)|a|^2-(w\cdot V(d))\bar a\right)
        -\kappa\|aF_0-w\cdot V\|_2^2 .
\]
At points of rank defect \(w=0\) and this expression also vanishes. Multiplying by a sufficiently large power of \(|U_0|^2\) gives a real analytic \(P\) on the triple's unbounded joint exterior. At arbitrarily distant rank-three points \(z\to0\). If \(a=0\), then \(P_0<0\) by the positive Gram matrix. Otherwise \(|w/a|\ge1/|z|\) exceeds the optical bound there. Hence \(P\) is nontrivial.

Use the normal-graph and complex-line result of native 42-F1. An uncountable set of candidate bodies would have an uncountable condensation set \(M\) in one small smooth normal-graph chart, in which every neighborhood of a member meets \(M\) uncountably. Take \(g,h\in M\) and a patch where \(h>g\). Arbitrarily close to \(g\) select two more candidates so that the low triple including \(g\) spans \(L\). This is possible because each complex affine line accounts for at most countably many bodies. Reduce the patch so that every upper graph near \(h\) lies above the triple there and an outer collar gives continuation from infinity. Use \(U_0=U_g\) for the triple. If \(U_g\) is nonzero at a point of the \(h\) patch, take a small box where it stays nonzero. Some transverse chart line through that patch has \(P\) nonzero as a function on the line, since the lines fill an open set. Its root at the \(h\) graph is isolated. All sufficiently close members of \(M\) must use this same point on the line. Its equation \(U_g+c\cdot v=0\) restricts their patterns to a proper affine complex line. This contradicts condensation. Hence \(U_g\) vanishes on the \(h\) graph wherever \(h>g\). Interchange the two graphs. Both fields vanish on their maximum graph and outgoing exterior Dirichlet uniqueness on this Lipschitz surface gives \(F_g=F_h\). C023 excludes an uncountable such set.

For the angular test set \(t=1/r\). The outgoing phase cancels in \(v_2/v_1\), which extends smoothly to the given angular ratio at \(t=0\). Where the ratio has real rank two, keep the complex ratio fixed by solving for the two angular coordinates as \(t\) varies. Along that curve \(|v_1/U_0|\sim c_0t\) with \(c_0>0\), so its derivative is nonzero at points arbitrarily near zero. These variations give the required rank. Two linearly independent translations of any true body furnish examples. The angular ratio then equals \((e^{iv}-1)/(e^{iu}-1)\) with \(u=k(d-\theta)\cdot a_1\), \(v=k(d-\theta)\cdot a_2\). On an open set \((u,v)\) are local angular coordinates. Away from zeros and poles the log-modulus and argument have Jacobian \((\cot(v/2)-\cot(u/2))/4\), nonzero somewhere on that set. An isolated original equality supplies only one measured column. Native record 72-QP6.

# Proposition 190. Work along two independent moving physical walls at fixed frequency

## statement

Let the true walls vary smoothly with real material-outward normal velocities \(v_A,v_B\). The original \(k,d,p\) are fixed. Put \(f_D=F_D(d)\), \(\Phi_D=F_D/f_D\) and \(q_D=\partial_{\nu_D}U_D\). On a path on which \(\Phi_A=\Phi_B\), including a varying common angular pattern, the real difference \(\delta=1/f_A-1/f_B\) obeys
\[
 \delta'=\int_{\Gamma_A}v_A|q_A/f_A|^2\,dS
            -\int_{\Gamma_B}v_B|q_B/f_B|^2\,dS .
\]
Consequently a path with \(A\) monotonically shrinking and \(B\) monotonically expanding reaches an equal full column at most once after constant segments are identified. A strictly widening path starting with \(\delta\le0\) never reaches one at positive time. Proposition 179 gives such a negative initial value for nested projectively equal walls with \(\lambda_1(B\setminus\bar A)>5k^2\).

## proof

For one wall differentiate the normalized total \(V=U/f=p/f+S\) at fixed spatial coordinates. Its derivative has boundary value \(-v\,\partial_\nu V\) and radiating part with far field \(\Phi'\), where \(\Phi'(d)=0\). Green's identity against \(\bar V\) identifies the large-sphere integral of \(\bar V\partial_r V'-V'\partial_r\bar V\) with \(\int_\Gamma v|q/f|^2\). The radiating parts contribute \(ik\int\bar\Phi\Phi'/(8\pi^2)\). The plane paired with a radiating field of pattern \(H\) contributes \(-H(d)\) in the ordering \(\bar p\partial_r s-s\partial_r\bar p\), by the outgoing Green representation on an enclosing sphere. Since \(\Phi(d)=1\), the two mixed terms give \((1/f)'\). The plane-plane term vanishes. Subtract the two formulas. The angular terms cancel and the optical identity ensures \(\delta\) is real. On any nonconstant widening interval at least one velocity has strict sign on an open patch at some time. Its pressure cannot vanish throughout that patch by boundary Cauchy uniqueness. Integration gives the strict decrease. The identity requires coincidence of the normalized angular profiles along the path; endpoint equality alone supplies no such path. Native record 72-QAR1.

