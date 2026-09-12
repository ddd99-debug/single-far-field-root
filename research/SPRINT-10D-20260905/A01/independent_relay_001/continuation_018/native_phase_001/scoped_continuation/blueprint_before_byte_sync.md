# Scope and dependencies

This is a complete standalone obstruction to a specified joint-wall continuation, not a proof of the original inverse problem. The only ingredients are spherical-harmonic decomposition, integration by parts for a scalar ODE, uniqueness for that ODE, and explicit radial Helmholtz solutions. No result from a research paper is imported as a black box.

# lemma lem:spherical-harmonic-tools

## statement
On S² there is a complete orthonormal basis of real smooth spherical harmonics Y_lm, l≥0 and -l≤m≤l, satisfying -Delta_S² Y_lm=l(l+1)Y_lm. If a C² Helmholtz function V is defined on a radial annulus, then its coefficients f_lm(r)=integral_S² V(r theta)Y_lm(theta)dtheta solve
\[
(r^2 f'_{lm})'+[k^2r^2-l(l+1)]f_{lm}=0.
\]
Each solution of this radial ODE on r>0 is a linear combination of j_l(kr) and y_l(kr). For fixed l, both functions are O(1/r) as r tends to infinity.

## proof
Restrictions to the sphere of real homogeneous harmonic polynomials of degree l have spherical Laplacian eigenvalue -l(l+1), by the polar-coordinate Laplacian. Orthogonalizing within each degree gives real orthonormal bases. Harmonic polynomial decomposition expresses every polynomial restriction as a finite sum of these harmonic restrictions. Polynomial restrictions are uniformly dense in C(S²), by the real Stone-Weierstrass theorem (they contain constants and separate points), and C(S²) is dense in L²(S²); hence the basis is complete. This use of the standard real Stone-Weierstrass theorem has precisely its usual assumptions: a real subalgebra of continuous functions on a compact Hausdorff space containing constants and separating points is uniformly dense.

Differentiation under the sphere integral, the polar-coordinate formula Delta=partial_r²+(2/r)partial_r+r^{-2}Delta_S², and integration by parts on S² give the radial ODE.

For completeness the needed radial functions can be constructed from
j_0(z)=sin(z)/z, y_0(z)=-cos(z)/z,
j_1(z)=sin(z)/z²-cos(z)/z,
y_1(z)=-cos(z)/z²-sin(z)/z,
and the recurrences
f_{l+1}(z)=(2l+1)f_l(z)/z-f_{l-1}(z).
Substitution, or differentiating these finite sine/cosine expressions, verifies the radial equations and the Wronskian j_l y_l'-j_l' y_l=z^{-2}. Thus the two functions span the solution space. The same recurrence proves by induction, for each fixed l, that both are O(z^{-1}). This completes the proof.

# lemma lem:two-sphere-decay

## statement
Let V be a real C² solution of (Delta+k²)V=0 on |x|>a, C² up to |x|=a, with V=0 on |x|=a and |x|=b, where 0<a<b. Then V(x)=O(1/|x|) uniformly at infinity. No radiation condition or eigenvalue simplicity assumption is required.

## proof
Take any real harmonic coefficient f=f_lm. Both endpoint values at a,b are zero. Multiply its radial ODE by f and integrate by parts:
\[
\int_a^b r^2|f'|^2\,dr+
\int_a^b [l(l+1)-k^2r^2]|f|^2\,dr=0.
\]
If l(l+1)>k²b², both integrands are nonnegative and the second coefficient is strictly positive; therefore f=0 throughout [a,b]. Uniqueness for the second-order ODE, whose coefficients are smooth for r>0, then gives f=0 for every r>a. This uniqueness is the ordinary initial-value fact that a linear second-order ODE with continuous coefficients has at most one solution with prescribed f(r0),f'(r0), applied at an interior r0 in (a,b).

There are only finitely many l with l(l+1)≤k²b². At each fixed r, completeness of the harmonic basis says V(r theta) equals the finite sum of these remaining coefficients in L²(S²). Both this finite sum and V(r theta) are continuous in theta, so the equality is pointwise. Every remaining coefficient is O(1/r) by the preceding lemma, and the finitely many spherical harmonics are bounded on S². The claimed uniform bound follows.

# theorem thm:no-plane-insertion-through-two-real-spherical-traces

## statement
Fix k>0 and d in S². Let 0<a<b. There is no complex field W in C²({x in R³: |x|>a}) ∩ C({x:|x|≥a}), with C² regularity up to the inner sphere, which satisfies (Delta+k²)W=0, has real-valued traces on both spheres |x|=a and |x|=b, and obeys Im(W(x)-exp(ik x dot d))=O(1/|x|) uniformly as |x| tends to infinity.

Consequently, let q0 be any real-valued entire Helmholtz solution vanishing on these two spheres. There is no differentiable family, in the explicit sense below, of common exterior fields U_t=q0+t(exp(ik x dot d)-q0)+s_t, with s_t outgoing, carrying two complete zero boundaries that start at these spheres. The explicit differentiability assumptions are: the moving boundaries are real normal graphs r=a+t v_a(theta)+o(t) and r=b+t v_b(theta)+o(t), with smooth real v_a,v_b; U_0=q0; the Eulerian derivative W exists, is Helmholtz and C² up to the fixed inner sphere; differentiation of each zero trace gives W|r_j=-v_j partial_r q0|r_j; and W=exp(ik x dot d)-q0+S with S=O(1/r) uniformly. These assumptions, rather than a claim about all continuous paths, define the scope. Normal derivatives of q0 may vanish and no shell-eigenvalue multiplicity restriction is imposed. This theorem does not resolve uniqueness or nonuniqueness for the original arbitrary-obstacle plane-wave problem.

## proof
Suppose W in the first assertion exists and put V=Im W. The equation has real coefficients, so V is a real Helmholtz solution. Its traces on both spheres vanish because the traces of W are real. The two-sphere-decay lemma gives V=O(1/r) uniformly at infinity. The assumed asymptotic condition also gives
\[
V(r\theta)=\sin(kr\,\theta\cdot d)+O(1/r)
\]
uniformly in theta. Set theta=d and r_n=(pi/2+2pi n)/k. Then r_n tends to infinity and sin(kr_n)=1, whereas both error terms tend to zero, a contradiction.

For the continuation assertion suppose such a family exists with its explicitly stated differentiated field W. On each base sphere the derivative identity is W=-v_j partial_r q0. Both v_j and partial_r q0 are real. Thus W has real traces on both entire spheres. This conclusion also holds at every zero of partial_r q0, where the identity forces W=0; no division is performed.

Finally W-p=-q0+S. Since q0 is real and S=O(1/r) uniformly, Im(W-p)=O(1/r). The other assumptions on W are stated in the continuation hypothesis. The first assertion applies and gives the contradiction. This proves the complete scoped statement. It makes no conclusion about a general pair with nonconcentric walls or a variable complex normal-derivative phase, and no conclusion about paths outside the specified differentiability class.

