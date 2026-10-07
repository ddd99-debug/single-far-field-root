# Actual nonspherical continuation of the zero-free reference regime

## Proposed claim, physical use and distinction
There is epsilon>0 such that every C-infinity diffeomorphism Phi:R3->R3, equal to the identity outside B6 and with ||Phi-Id||_(C3)<epsilon, gives an actual obstacle D_Phi=Phi(B4) whose SAME coefficient-one plane total field is zero-free throughout its exterior and whose second Dirichlet eigenvalue exceeds1. It is therefore determined among ALL original admissible competitors, not merely competitors in that neighborhood. By scaling and rotation this gives a C3 neighborhood of B_(4/k)(c) for every original fixed k,d,c.

This would close the physical passage from an isolated certified reference to an infinite-dimensional class of actual nonspherical smooth reference obstacles. A finite jet, an injective derivative or a solution on a bounded shell would not suffice. The proof below constructs the actual outgoing field with the prescribed entire coefficient-one plane at infinity, proves whole-boundary C1 continuity in fixed coordinates and tests that continuity against the certified boundary quotient. No canonical two-wall deformation is being asserted.

## Dependencies
The complete P4 radial construction, whole-exterior certificate and general reference criterion are carrying dependencies and must accompany this proof. In particular delta=1/10000 and lambda2(B4)>1 are obtained there, not from a verdict. This proof establishes the needed scattering continuity directly by a transparent outer boundary, then local elliptic estimates and an all-mode exterior bound. It requires no analyticity of Phi or parameter path. Every new physical solution has the SAME incident plane; it is not an auxiliary entire incidence.

# Lemma: exact spherical outgoing operator and fixed-annulus solvability

## Statement
For R8, let T_R be the outgoing Dirichlet-to-Neumann map on the sphere, with the normal pointing toward increasing r. It acts on each normalized spherical harmonic Y_lm by multiplication by h_l'(R)/h_l(R). It is bounded H^(1/2)->H^(-1/2), and the fixed-annulus variational problem with zero inner trace and outer condition partial_r v-T_R v=g has a bounded inverse at k1. For the real coefficient matrices produced by sufficiently small C3 diffeomorphisms, this inverse persists, with a uniform bound.

## Proof
The complete radial identities in P4 give nonvanishing h_l(R) and the positive polynomial identity for |R h_l(R)|². Logarithmic differentiation yields

 -(l+1)/R <= Re(h_l'/h_l)(R) <= -1/R.

Indeed the weighted mean of the polynomial index s lies between0 and l. The Wronskian j_l y_l'-j_l' y_l=1/R² follows from its ODE (its derivative is -2/R times itself) and the leading outgoing/real large-r formulas; it also holds directly at l0 and follows through the radial recurrence. Hence

 Im(h_l'/h_l)(R)=1/[R² |h_l(R)|²],  0<Im(h_l'/h_l)(R)<=1.              (1)

The multiplier is therefore bounded by1+(l+1)/R. Defining the sphere Sobolev norms by the weights (1+l(l+1))^s proves the stated boundedness. Constants depending on the fixed radius only change equivalent norms.

For f=sum f_lm Y_lm in H^(1/2), its outgoing extension is sum f_lm h_l(r)Y_lm/h_l(R). This is a genuine exterior solution. Here are estimates justifying that assertion beyond a formal series. The positive polynomial gives |h_l(r)/h_l(R)|<=R/r for r>=R. For a single radial mode F(r)=f_lm h_l(r)/h_l(R), integration of its real radial energy identity over [R,S] gives

 integral_R^S [r²|F'|²+l(l+1)|F|²]dr
 =integral_R^S r²|F|²dr+[r² Re(F' conjugate(F))]_R^S
 <=[R²(S-R)+R(l+1)]|f_lm|².

The outer boundary term is nonpositive by (1)'s real-part estimate, and the inner term has the stated bound. Summation proves local H^1 convergence up to R. On every sphere r>R the stronger bound

 |h_l(r)/h_l(R)|<=exp(r)(R/r)^(l+1)

follows from the upper and lower radial bounds in P4. It gives convergence of all angular and local radial derivatives away from R. At some R'>R all differentiated mode bounds are summable; the same positive-polynomial monotonicity and differentiated finite outgoing expression used in P4 then give the uniform Sommerfeld condition at infinity. Its trace at R is f, and its weak normal derivative is T_R f. Thus this is the exact outgoing extension, with no mode cutoff.

Put E={4<r<8} and H={v in H^1(E):v|_(r4)=0}, with complex scalars. Let gamma denote outer trace and define

 b0(v,w)=integral_E (grad v dot grad conjugate(w)-v conjugate(w))
          -<T_8 gamma v,gamma w>.

The duality is the extension of the outer surface integral. Its boundedness follows from the trace theorem and the proved T bound. Moreover

 Re[b0(v,v)+2 integral_E |v|²]>=||v||_(H1(E))²,

because Re T_8 is nonpositive. Lax-Milgram therefore makes b0+2 times the mass operator an isomorphism H->H*. Compactness of H^1(E)->L²(E) makes b0 a Fredholm operator of index zero.

Its kernel is zero. If b0(v,w)=0 for all w, take w=v and its imaginary part. Equation (1) and the harmonic expansion give a sum of strictly positive multiples of |(gamma v)_lm|² equal to zero, so gamma v=0. The equation also gives its outer weak normal derivative T_8 gamma v=0. Extend v by zero across the outer sphere. Both zero Cauchy traces show by integration by parts that this extension solves Helmholtz weakly across that smooth sphere. Interior elliptic regularity and analytic unique continuation then give v=0 in E. Fredholm index zero proves invertibility; the bounded inverse theorem supplies a finite inverse norm. This argument works at k1 despite the interior radius-four ball having a Dirichlet eigenvalue below1.

Let J_Phi=det D Phi and A_Phi=J_Phi (D Phi)^(-1)(D Phi)^(-T). For sufficiently small ||Phi-Id||C1, these are real, J positive and A uniformly elliptic; they converge to1,I in C2 when Phi converges in C3. Phi is the identity near r8. Pullback of the physical Helmholtz equation gives div(A_Phi grad v)+J_Phi v=0, and the corresponding form b_Phi is b0 with the volume gradient and mass coefficients replaced by A_Phi,J_Phi. Its outer T term is unchanged. The form difference has operator norm at most C||Phi-Id||C1 from H to H*. Choose this norm smaller than half the reciprocal of ||b0^-1||. The operator Neumann series then supplies b_Phi^-1 with a common bound and

 ||b_Phi^-1-b0^-1|| <= C||Phi-Id||C1.                               (2)

This is an ordinary bounded-operator perturbation on a fixed annulus with its EXACT outgoing boundary condition. It is not a source-space inverse for an arbitrary two-wall residual.

# Lemma: the actual fixed-plane solution and its boundary-weighted continuity

## Statement
Let p(x)=exp(i x dot e_z), let U_Phi be the physical total field of D_Phi and let v_Phi=U_Phi composed with Phi on E. For sufficiently small eta=||Phi-Id||C3,

 ||v_Phi-V4||_(C1({4<=r<=7}))<=C eta,
 ||(v_Phi-V4)|_(r6)||_(H2(S2))<=C eta.                              (3)

The constants are independent of the high C-infinity derivatives of Phi. In the real exterior r>=6,

 |U_Phi(x)-V4(x)|<=(6/r) C eta.                                    (4)

## Proof: actual global incident and outgoing conditions
Take the SAME outer datum g=partial_r p-T_8(p|_(r8)), and solve

 b_Phi(v_Phi,w)=<g,gamma w> for every w in H.

This datum is fixed, smooth and independent of Phi, because Phi is the identity near the outer sphere. At Phi=Id, the unique solution is the actual ball total field V4. Equation (2) yields ||v_Phi-V4||H1(E)<=C eta. On the physical annulus Phi(E)=B8 minus closure(D_Phi), set U_Phi=v_Phi composed with Phi^-1. Outside B8 set

 U_Phi=p+outgoing_extension_8(gamma v_Phi-p|_(r8)).

The traces and weak normal derivatives match, precisely by the imposed outer condition. Thus this is one Helmholtz solution on the entire connected exterior of D_Phi, is zero on its whole inner boundary, and its difference from the globally entire coefficient-one p is outgoing. The radial-extension proof above gives its exact Sommerfeld condition. Standard local elliptic regularity gives smoothness in the exterior and up to its smooth inner boundary. Exterior uniqueness identifies this constructed field with the physical scattering solution. No arbitrary volume or boundary source is left over, and no entire-incidence condition is inferred solely from a bounded-annulus equation.

## Proof: uniform regularity through the moving physical boundary
Let w=v_Phi-V4. In the fixed annulus it has zero Dirichlet trace at r4 and solves

 div(A_Phi grad w)+J_Phi w
 =div[(I-A_Phi)grad V4]+(1-J_Phi)V4=:F_Phi.                           (5)

Since V4 is smooth on a neighborhood of the closed annulus and the coefficients are C2-close, ||F_Phi||H1(E)<=C eta. On E'={4<r<7}, the fixed-boundary elliptic estimate is

 ||w||H3(E')<=C(||w||H1(E)+||F_Phi||H1(E)),                          (6)

uniformly for the present ellipticity and C2 bounds. The relevant proof of (6) is recalled to clarify the boundary and derivative assumptions. Cover the inner sphere by a finite set of fixed smooth boundary charts, flatten it to a half-ball, and use an interior partition elsewhere with cutoffs supported below r8. For a divergence-form uniformly elliptic equation, testing a tangential difference quotient with the negative backward quotient of its cutoff square yields bounds for every tangential derivative of the gradient. Coefficient commutators are bounded by their C1 norms, the cutoff terms by the H1 norm and the datum by its L² norm; coercivity absorbs the top gradient terms. The normal-normal derivative is then recovered from the equation in nondivergence form by division by its normal-normal leading coefficient, uniformly bounded below. This proves the local H2 estimate. Apply the same argument to tangential derivatives, whose boundary traces remain zero, retaining the differentiated coefficient terms. Their divergence data have H1 coefficients controlled by the C2 norm and the established H2 estimate. This bounds every third derivative with at least one tangential index. Differentiate the nondivergence equation in the normal direction to recover the remaining pure third normal derivative, using F in H1, the C2 coefficient bounds and the already obtained derivatives. The fixed charts and finite cutoffs give (6); there is no outer-boundary estimate at r8 and no assumption about boundary regularity of a mismatch region. Smooth approximation of weak solutions and coefficients, or the difference quotients themselves, gives the stated weak estimate.

Sobolev embedding H3 in three dimensions gives a continuous C1 representative with its norm bounded on the closed smaller annulus. This can also be seen after a fixed extension across the smooth boundary by Cauchy-Schwarz in Fourier variables: the integral of |xi|²/(1+|xi|²)^3 over R3 is finite. The usual trace estimate at the interior sphere r6 gives H^(5/2), hence H2, control. Combining with the H1 and F bounds proves (3). All constants use only the fixed charts, coefficient ellipticity and C2 bounds, hence do not require bounds on further smooth derivatives.

## Proof: complete unbounded-domain estimate
For r>=6, Phi is the identity and W=U_Phi-V4 is outgoing, with boundary trace f at r6 given in (3). Expand f in normalized Y_lm. Positive-polynomial monotonicity gives |h_l(r)/h_l(6)|<=6/r. Cauchy-Schwarz and the spherical addition identity imply

 |W(r,omega)| <=(6/r)||f||H2(S2)
  *[sum_(l>=0) (2l+1)/(4pi(1+l(l+1))²)]^(1/2).

The bracketed series converges (its terms are O(l^-3)). The addition identity sum_m |Y_lm(omega)|²=(2l+1)/(4pi) follows because the sum is rotation-invariant and its sphere integral is2l+1. This proves (4) with EVERY outgoing mode retained. The fixed datum p has canceled exactly in W; it was not changed during the construction.

# Lemma: persistence of nonvanishing and the second-eigenvalue condition

## Statement
For every sufficiently small eta, U_Phi has no zero anywhere in the physical exterior of D_Phi and lambda2(D_Phi)>1.

## Proof
Both v_Phi and V4 vanish at r4. Integrating the radial derivative of their difference in fixed coordinates and using (3) yields

 |v_Phi(r,omega)-V4(r,omega)|<=C eta(r-4), 4<=r<=6.

The actual ball certificate gives |V4|>delta(r-4), delta=1/10000, on4<r<=6. Choose C eta<delta/2. This excludes every zero in Phi({4<r<=6}), including arbitrary points arbitrarily close to the deformed wall. It is the division by the proved nonzero boundary quotient, via this weighted difference bound, that makes plain compact-set convergence sufficient here. No division by an unproved nonzero normal derivative occurs.

For all r>=6 the base field has |V4|>2delta: on6<=r<=24 this follows from the certified (r-4)delta bound, and on r>=24 the separate lower bound3/40 is larger. Equation (4), with a further choice C eta<delta, excludes all zeros in that entire unbounded region. Since Phi is a global diffeomorphism equal to the identity for r>=6, these two regions cover the entire physical exterior of Phi(B4). Thus the proof handles the boundary, both poles, every compact region and infinity.

For the eigenvalues, pull a real H_0^1(D_Phi) function back to B4. Its gradient energy is integral_B4 A_Phi grad v dot grad v and its squared L² norm is integral_B4 J_Phi v². There exist numbers alpha_eta,beta_eta tending to1 such that A_Phi>=alpha_eta I and 0<J_Phi<=beta_eta. The min-max principle therefore gives

 lambda2(D_Phi)>=(alpha_eta/beta_eta)lambda2(B4).

The strict spectral lemma lambda2(B4)>1 permits a further uniform small eta choice making this greater than1. No numerical approximation to an eigenvalue or gap is being assumed. The same real diffeomorphism maps the entire form domain, so multiplicities and the two-dimensional variational spaces are retained.

# Main scoped theorem: an infinite-dimensional class of actual nonspherical singleton fibers

## Statement
There exists epsilon>0 for which the proposed claim at the beginning holds, with every same-data competitor quantified over the complete original admissible class. No restriction is placed on such a competitor's geometry or size. The first reference belongs to the explicitly stated open deformation class; this is not full-class uniqueness.

## Proof
Choose epsilon smaller than each positive threshold in the preceding lemmas. D_Phi is a bounded open one-sided C-infinity obstacle; the global diffeomorphism carries the connected exterior of B4 to its connected exterior. The physical solution constructed with the exact plane is zero-free, and lambda2(D_Phi)>1. Apply the complete general reference criterion carried in P4 to conclude that every original same-data competitor is D_Phi.

This is an infinite-dimensional class of nonspherical boundaries, not merely rigid motions. To see it contains a full C3 neighborhood of smooth normal graphs over the sphere, fix a smooth radial cutoff chi supported in(3,5), equal to one near4, and set

 Phi_f(x)=x+chi(|x|) f(x/|x|)x/|x|,

with the displacement set to zero near the origin. Every real C-infinity f on S2 with sufficiently small C3 norm gives a global diffeomorphism: its displacement has Lipschitz norm less than one, so the map is injective, its derivative is invertible, and each equation Phi_f(x)=y has a unique solution by contraction for x=y-(Phi_f-Id)(x). It is the identity outside B5. Its boundary is exactly r=4+f(omega). Smooth functions such as nonzero small combinations of harmonics of degrees2 and3 give nonspheres; arbitrary smooth nonanalytic functions are also allowed. The uniform smallness uses only C3, not an analytic family or a finite-dimensional parameter space.

For arbitrary fixed k,d,c, rotate and scale coordinates as in P4, use the same unit phase exp(ik c dot d), and reverse the map. The physical boundaries are k^-1 rotated images of D_Phi translated by c, the incident field remains exp(ik x dot d) with coefficient one, and the spectral comparison scales by k². Exterior equality and every whole-boundary condition are preserved. This proves the stated actual class.

## Limit and one first open original arrow
No assertion makes all original fields zero-free or all reference second eigenvalues larger than k². The argument proves uniqueness globally with respect to competitors for references in this C3 neighborhood. It neither constructs nor excludes the older canonical two-wall families, and it is not a same-data path transporting an arbitrary pair into this neighborhood. The first unproved original physical arrow is exclusion or exact realization of a distinct admissible same-plane pair outside this proved reference regime. No original completion is asserted.

## Primary-source grounding and proof status
Potthast, Fréchet differentiability of boundary integral operators in inverse acoustic scattering, Inverse Problems10(1994),431-447, DOI10.1088/0266-5611/10/2/016, downloaded as Pot.pdf and extracted as Pot.txt. Its section2 defines C2 boundary vector perturbations, fixed entire incidence and pulled-back layer operators. Theorem4 and its carrying Lemma1 control kernel derivatives by an integrable weak singularity; Theorem5 treats observation sets away from the boundary, and Theorem7 derives the Dirichlet boundary data for the shape derivative. Their proofs were inspected. Those statements alone do not supply the uniform C1 boundary-weighted estimate used here. The transparent-boundary and elliptic proof above supplies that estimate directly, and no theorem from this paper is a black-box premise. Source: https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf . This file is a complete author candidate pending fresh independent verification with its full P4 dependency closure.
