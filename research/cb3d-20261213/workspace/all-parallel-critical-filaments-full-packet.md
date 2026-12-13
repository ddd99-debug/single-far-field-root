# A finite piecewise critically modulated source on one axis has no real zero wall

## Statement

Fix \(k>0,d\in S^2\) and the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(s\) be the outgoing Helmholtz potential of any compact measure on one real line parallel to \(d\) with density \(e^{ikd\cdot y}a(d\cdot y)\) in arclength, where \(a\) is any compactly supported piecewise constant function with finitely many jumps and arbitrary complex values. The total \(p+s\) has no nonempty smooth real two-dimensional zero patch off its support. In particular no legal original sound-soft CB material, of any topology or placement, has this scattered far field. Together with the appended multiple-line proof, the same conclusions hold on **any finite collection of parallel lines** with independent piecewise constant complex modulations.

## Proof

We give the additional one-line proof. Use the coordinates \((\rho,t)\) about this line, with \(t=d\cdot x\). The field is rotationally invariant. A real zero disk supplies a regular point off the axis, as zero Cauchy data on a disk would force the whole physical total to vanish and contradict infinity. A real part of a constant multiple of its normalized complex value then has regular level zero there. This real analytic level surface is rotationally invariant and locally its meridian is an analytic arc; the original surface disk is relatively open in the level. On complexifying the meridian arc, the field and its reflection both vanish on its smooth complex curve germ \(\gamma\). If \(\rho,t\) are algebraically dependent there, a nonzero polynomial \(P(t,\rho)\) vanishes on the arc. Multiplication by \(P(t,-\rho)\) and substitution of squared transverse distance for \(\rho^2\) give a nonzero polynomial vanishing on the original surface. The algebraic-surface part of the appended proof excludes this case even for one line. The zero source gives \(p\ne0\). We may thus assume a nonzero source and \(\rho,t\) algebraically independent on \(\gamma\).

Let \(t_i\) be the distinct effective jump coordinates, \(C_i\ne0\) their signed endpoint coefficients divided by \(4\pi\), and \(N\ge2\) their number. Put \(R_i^2=\rho^2+(t-t_i)^2,\ u_i=R_i+t_i-t>0\) on the real branch. The normalized field has the endpoint formula \(H=1+\sum_i C_i E(u_i)\) from the appended proof, with \(E'(u)=e^{iku}/u\). All coordinates, phases and exponentials below are meromorphic germs along \(\gamma\), unless specified as formal variables. Set \(K=\mathbb C(\rho,t)(R_i:1\le i\le N)\) and \(v_i=(\partial_\rho u_i,\partial_tu_i)/u_i=(\rho/(R_i u_i),-1/R_i)\), where these are **ambient meridian** partial derivatives. They act on the algebraic extension \(K\) by characteristic-zero differentiation. All \(\delta_{ij}=\det(v_i,v_j)\) for \(i\ne j\) are nonzero: on the positive real branches, \(u_i\) is strictly increasing in \(t_i\) for \(\rho>0\). The squared distances have independent square classes since each factors into the two linear factors \(t-t_i\pm i\rho\), unique to that center. The multiquadratic sign flips therefore give linear independence modulo constants over \(\mathbb Q\) for the \(N+2\) phases \(iku_i,ik\rho,ikt\). Algebraic independence on \(\gamma\) makes the evaluation of \(K\) injective. The differential rank of these phases on \(\gamma\) is one. The power-series Ax theorem cited in the appendix gives total transcendence degree at least \(N+3\). The two coordinate exponentials can provide at most two, and \(K\) has transcendence degree two over \(\mathbb C\). Hence
\[
       \operatorname{trdeg}_K K(C_i e^{iku_i}:1\le i\le N)\ge N-1.
\]

Introduce the Laurent ring \(S=K[Y_1^{\pm1},\ldots,Y_N^{\pm1}]\); evaluating \(Y_i=C_i e^{iku_i}\) on \(\gamma\) has a prime kernel \(I\) of height at most one. Put \(m_i=|C_i|^2\), \(A=\sum Y_i v_i,\ B=\sum (m_i/Y_i)v_i\). At evaluation these are the meridian gradients of \(H,H^\sharp\), both normal to \(\gamma\). Thus \(I\) contains the nonzero Laurent polynomial
\[
      P=\det(A,B)=\sum_{i\ne j}\delta_{ij}m_j\,Y_i/Y_j.
\]
The ring is a unique factorization domain, so \(I=(h)\) for a nonunit irreducible Laurent factor \(h\) of \(P\). For \(N=2\) the equation \(P=0\) makes \(e^{2ik(u_1-u_2)}\) constant on \(\gamma\), hence \(u_1-u_2\) constant by differentiation, contrary to independent root flips. Assume \(N\ge3\).

Extend each \(D_\ell=\partial_\ell\), \(\ell=\rho,t\), from \(K\) to \(S\) by \(D_\ell Y_i=ik(\partial_\ell u_i)Y_i\); this differentiates every evaluated analytic expression correctly in the ambient meridian. Put
\[
 X=A_tD_\rho-A_\rho D_t,\qquad X'=B_tD_\rho-B_\rho D_t .
\]
Here subscripts on vector fields \(A,B,v_i\) denote components. Both \(XP,X'P\) belong to \(I\). Indeed after evaluation the two directions are tangent to the smooth curve wherever their coefficients do not both vanish, because the corresponding nonzero covector annihilates its tangent; the zero vector contributes zero too. The evaluation of \(P\) vanishes identically on the curve. In particular \(h\) divides both derivatives.

For clarity we show that such a simultaneous factor is impossible. For a real weight vector \(w\), let \({\rm in}_w f\) take the terms of **maximum** \(w\)-weight in the Laurent polynomial \(f\), with coefficients in \(K\) of weight zero. The initial form of a product is the product of initial forms. A nonunit factor \(h\) has a Newton polytope of positive dimension. Choose an edge and a generic weight in the relative interior of its normal cone, using the full weight space \(\mathbb R^N\) modulo no quotients. For a one-dimensional polytope its entire interval can serve as the edge. The edge normal cone has dimension \(N-1\). A weight can be chosen there for which the exposed face of \(P\) is also an edge: the face contains a Minkowski summand equal to the selected edge, and normal cones of faces of dimension at least two form a finite set of cones of dimension at most \(N-2\). Here the polytope of the product is the Minkowski sum, by multiplicativity of initial forms.

Every exponent \(e_i-e_j,\ i\ne j\), occurs in \(P\). At an exposed edge the largest and the smallest coordinates of \(w\) differ (the full polytope has dimension \(N-1\ge2\)). The maximizing exponent set consists of all \(e_i-e_j\) with \(i\) a maximizer of \(w_i\) and \(j\) a minimizer. The two disjoint index sets give two simplices in independent directions, of total dimension the sum of their cardinalities minus two. Hence either one maximal \(i\) and two minimal \(j,l\), or one minimal \(i\) and two maximal \(j,l\). In both cases \({\rm in}_wP\) is a primitive binomial times a Laurent unit: the difference of its two exponents is \(e_j-e_l\) up to sign. A binomial of this form is irreducible over \(K\) up to a unit, by changing integral Laurent coordinates. Therefore \({\rm in}_w h\) must be associated to this binomial, since it is a nonunit factor of \({\rm in}_wP\).

In the first case set \(D_i=(v_i)_tD_\rho-(v_i)_\rho D_t\). The leading part of \(X\) is \(Y_iD_i\). Precisely, each \(D_\rho,D_t\) preserves or lowers maximal weights, so at the sum of the maximal weights of \(X\)'s coefficient monomials and of \(P\) the candidate leading term is
\[
            Y_iD_i({\rm in}_wP),\qquad
            {\rm in}_wP=Y_i\big(\delta_{ij}m_j/Y_j+
                                      \delta_{il}m_l/Y_l\big).
\]
The derivative of a binomial \(L_1+L_2\) consisting of two nonzero Laurent monomials with algebraic coefficients is divisible by the same binomial only if their logarithmic derivatives agree: reduce \((D_i L_1/L_1)L_1+(D_i L_2/L_2)L_2\) modulo \(L_1+L_2\); both logarithmic derivatives are in \(K\). Here agreement would give on \(K\)
\[
          D_i\log(\delta_{ij}m_j/(\delta_{il}m_l))
                          =ik\,D_i(u_j-u_l),
\]
where \(D\log f\) denotes \(Df/f\). This identity is impossible. The derivation on the base is nonzero and tangent to the levels \(u_i=c\), with \((v_i)_t=-1/R_i\) nonzero. On a positive real level \(c>0\) one has \(t=t_i+(\rho^2-c^2)/(2c)\). Along its branch, \(\rho>0\), the functions \(u_j,u_l\) are distinct for every finite \(\rho\) and both tend to \(c\) as \(\rho\to+\infty\) by rationalizing \(u_j=\rho^2/(R_j+t-t_j)\). Thus \(u_j-u_l\) is a nonconstant algebraic function on that complexified level. All the minors in the displayed quotient are nonzero on this branch. The alleged identity would equate \(d\log f\) to \(ik\,d(u_j-u_l)\) for a nonzero algebraic function \(f\) on the level. On the compact normalization of its algebraic function field the first differential has only simple poles, whereas the second has a pole of order at least two at a pole of the nonconstant meromorphic function \(u_j-u_l\). This is a contradiction. Therefore the candidate leading term of \(XP\) is nonzero and is not divisible by \({\rm in}_w h\), contradicting \(h\mid XP\).

In the second case the unique minimal index \(i\) makes the leading part of \(X'\) equal to \((m_i/Y_i)D_i\), and \({\rm in}_wP=(m_i/Y_i)(\delta_{ji}Y_j+\delta_{li}Y_l)\). This time divisibility forces \(D_i\log(\delta_{ji}/\delta_{li})=-ik\,D_i(u_j-u_l)\). The identical level and pole calculation again forbids it, contradicting \(h\mid X'P\). This exhausts the edges. Hence the nonalgebraic meridian case is impossible. The passage from a real physical obstacle equality to a zero disk is the Rellich, continuation and boundary-trace argument in the appended proof.

The argument uses the original plane throughout, and excludes a specified finite family of continuous source representations. The size, topology and boundary smoothness assumptions on candidate materials are those in the original problem.


### Appendix. Multiple lines and the algebraic wall alternative

# Failure of finitely many critically modulated parallel filaments to produce a sound-soft wall

### Statement

Fix any \(k>0\), \(d\in S^2\) and \(p(x)=\exp(ikd\cdot x)\). Use the outgoing kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). Superpose its single-layer potentials over finitely many bounded real segments parallel to \(d\), with density a freely chosen complex constant times \(e^{ikd\cdot y}\) per segment. Overlapping segments on the same line may be added or subdivided. Call a line active if the resulting density is nonzero there as a measure. If at least two distinct lines are active, the resulting total field \(p+s\) has no nonempty smooth real two-dimensional zero patch away from the segments. Its full complex far field cannot be the scattered field data of any original smooth bounded connected sound-soft CB material at this \(k,d\). There is no placement or separation hypothesis on hypothetical materials.

With one or more active lines, the assertion concerning zero patches also holds for any patch lying in a real algebraic surface (it suffices that a nonzero polynomial vanish on the patch). The assertion for arbitrary patches on two or more active lines includes nonanalytic initially specified walls.

### Proof

Choose real orthonormal coordinates \(x=(b,t)\in\mathbb R^2\times\mathbb R\), \(t=d\cdot x\). Shrink any alleged patch away from the finitely many whole supporting lines. On a segment of the line \(b=b_j\), with longitudinal source parameter \(h\), put
\[
 R(h)=\sqrt{|b-b_j|^2+(t-h)^2},\qquad u(h)=R(h)+h-t .
\]
At real \(b\ne b_j\) we have \(u>0,\ u'=u/R>0\). Dividing the potential by \(p\) changes its exponential to \(e^{iku(h)}\). Thus the segment integral is an endpoint difference of \(E(u)=\int_1^u e^{ikv}\,dv/v\), times its constant coefficient divided by \(4\pi\). Combine equal endpoints and delete zero weights. Write \(a_j=(b_j,t_j)\) for the remaining distinct endpoints, \(R_j=|x-a_j|\), \(u_j=R_j+t_j-t\), and \(C_j\) for the signed endpoint weights. The normalized total is exactly
\[
             H=1+\sum_{j=1}^N C_j E(u_j).
\]
The endpoint weights sum to zero on each line, and each active line has at least two distinct remaining endpoints. These formulas are holomorphic locally at every real point off the lines on the positive-root branches. Complex conjugation on the real slice gives the reflected holomorphic germ \(H^\sharp\) by conjugating coefficients and replacing \(i\) by \(-i\) in \(E\).

There is a patch point where the gradient of \(p+s\) does not vanish. Otherwise both Dirichlet and Neumann data vanish along a relatively open smooth patch. Zero extension across a one-sided piece there is a weak Helmholtz solution and analytic continuation forces the field to vanish on the connected real complement of the segments, contradicting \(s=O(1/|x|)\). At a regular point a suitable real part of a constant multiple of \(H\) has nonzero gradient and its real analytic zero surface contains the given patch, which is relatively open in it. Complexify this surface locally to a smooth complex hypersurface \(V\) of dimension two. It is a uniqueness set extension of the real patch, so both \(H,H^\sharp\) vanish identically on it. We work with germs at a generic nearby point of this surface. The field \(K=\mathbb C(x_1,x_2,x_3,R_1,\ldots,R_N)|_V\) means the field generated by the restricted coordinate and root functions. Its transcendence degree is two or three; indeed two coordinates furnish local coordinates on \(V\) and the roots are algebraic.

We use the power-series version of the differential Ax theorem. For holomorphic phases \(f_1,\ldots,f_n\) independent over \(\mathbb Q\) modulo constants on a germ in two variables, the field generated by the phases and their exponentials has transcendence degree at least \(n+\operatorname{rank}(\partial_i f_j)\) over \(\mathbb C\). The derivations are the two local coordinate derivatives; the common constant field of the ambient meromorphic germs is \(\mathbb C\). [James Ax, On Schanuel's conjectures, Ann. of Math. 93 (1971), 252–268](https://annals.math.princeton.edu/1971/93-2/p03).

First suppose \(\operatorname{trdeg}K=3\). The \(N+3\) phases \(ikx_1,ikx_2,ikx_3,ik u_1,\ldots,ik u_N\) are linearly independent modulo constants over \(\mathbb Q\). In \(\mathbb C(x_1,x_2,x_3)\) the squared distances \(Q_j=(x-a_j)\cdot(x-a_j)\) are distinct nonassociate irreducible quadrics (their translated homogeneous quadratic forms have rank three). Their valuations at the distinct prime quadrics prove independent square classes. Consequently the multiquadratic extension admits each individual root sign flip over the coordinate field. Algebraic independence of the three restricted coordinate functions identifies the abstract coordinate field with our restriction, and adjoining the actual root germs gives the same multiquadratic field. Flipping the \(j\)-th root in an alleged phase relation eliminates its coefficient, and independence of the coordinates handles the rest. Since the \(x\)'s parameterize an immersed surface of complex dimension two, the differential rank of this list is two.

Put \(v_j=\nabla u_j/u_j=((b-b_j)/(R_ju_j),-1/R_j)\) and \(M=[v_1,\ldots,v_N]\). For at least two active lines \(M\) has rank three over \(K\). In the algebraic function field it suffices to exhibit one real evaluation of one minor using positive roots. Choose \(b\) off the affine line joining the transverse points of two active lines. Two distinct endpoints on the first line give distinct slopes \((b-b_1)/u_j\) on the same radial line in the slope plane, by strict monotonicity in \(t_j\); one endpoint on the second line furnishes a slope outside that radial line. These three slopes are affinely independent. Scaling the corresponding columns by \(R_j\) appends the common last coordinate \(-1\), proving the rank assertion. A nonzero algebraic function stays nonzero in the restricted field in this case, irrespective of local branch.

Use \(Y_j=C_j e^{iku_j}\) and \(m_j=C_j\overline{C_j}\ne0\). The ambient conormals \(dH,dH^\sharp\) at \(V\) have coefficient vectors \(A=MY\) and \(B=M(m/Y)\), with componentwise division. Both annihilate the two-dimensional tangent space, so they are dependent as meromorphic vectors. If \(A=0\), the rank-three linear system bounds \(\operatorname{trdeg}_K K(Y)\) by \(N-3\). Otherwise \(B=\tau A\) for some meromorphic \(\tau\) on \(V\). Set \(Z_j=m_j/Y_j-\tau Y_j\). The equation \(MZ=0\) bounds \(\operatorname{trdeg}_K K(\tau,Z)\le1+N-3\). Every \(Y_j\) is algebraic over that field because it satisfies \(\tau Y_j^2+Z_jY_j-m_j=0\), which is nonzero even if \(\tau=0\). Therefore \(\operatorname{trdeg}_K K(Y)\le N-2\). On adding the three exponentials of the coordinate phases the total transcendence degree of the phase/exponential field is at most \(3+(N-2)+3=N+4\); Ax gives at least \((N+3)+2=N+5\). This rules out the transcendence-degree-three case on two or more lines.

Now suppose \(\operatorname{trdeg}K=2\), allowing any number of active lines. Then \(V\) is locally open, at generic points, in its irreducible algebraic surface closure. Select two of the coordinate functions as local coordinates there. The algebraic field \(K\) is finite over their rational function field and is stable under their two local derivations by implicit differentiation in characteristic zero. Take a basis of the rational span, modulo constants, of the original phase list and replace each basis member by a common integer-denominator fraction, so every original phase is an integral combination plus a constant. These generators belong to \(K\); their differential rank is two since they span the coordinate phases modulo constants. Ax and \(\operatorname{trdeg}K=2\) imply that their exponentials are algebraically independent over \(K\). In particular distinct Laurent monomials in them are linearly independent over \(K\).

Differentiate \(H|_V=0\) using the two local coordinates. In the resulting one-form identity
\[
               \sum_j C_j e^{iku_j}\,(d_Vu_j)/u_j=0
\]
the coefficients after removing the exponentials are algebraic over those coordinates. Separate the distinct Laurent monomials. Indices in the same group differ in \(u_j\) only by additive constants. For each group with nonconstant representative \(L\), put \(u_j=L+c_j\). Since \(d_VL\ne0\) as a meromorphic one-form, separation gives the rational identity
\[
                    \sum_j C_j e^{ikc_j}/(L+c_j)=0 .
\]
A nonconstant \(L\) is transcendental over \(\mathbb C\), so the residues give \(\sum_{j:c_j=c}C_j=0\) for every distinct \(c\). On the real patch equal \(u_j\)'s have identical primitive values as the same positive-real branch of \(E\) was used for all of them. Consequently every nonconstant group makes zero contribution to \(H\). Unless some \(u_j\) is constant on \(V\), the identity \(H|_V=0\) would now assert \(1=0\).

A constant \(u_j=c\) on the real patch is strictly positive. Squaring gives the paraboloid
\[
        t=t_j+(|b-b_j|^2-c^2)/(2c).
\]
The patch is relatively open in this graph. Each of the finitely many whole supporting lines meets the graph in one point, and deleting these points leaves a connected real analytic surface reaching infinity. The physical total field is real analytic there. Its vanishing continues to infinity on the graph, contradicting \( |p|=1,\ s=O(1/|x|)\). This rules out all surface germs of algebraic closure dimension two, as required.

Finally, if a legal body's far field equalled these source data, Rellich and continuation identify its exterior total field with \(p+s\) throughout its own exterior minus the lines. Removing finitely many affine lines leaves any connected open subset of \(\mathbb R^3\) path connected: polygonal paths can be perturbed transversely inside the open set to miss these codimension-two sets. A wall disk avoiding the lines then has zero trace for \(p+s\), and \(p+s\) is analytic across it. This produces the prohibited zero patch in the stated two-line case. The argument is independent of any relative configuration of the segments and the wall.


