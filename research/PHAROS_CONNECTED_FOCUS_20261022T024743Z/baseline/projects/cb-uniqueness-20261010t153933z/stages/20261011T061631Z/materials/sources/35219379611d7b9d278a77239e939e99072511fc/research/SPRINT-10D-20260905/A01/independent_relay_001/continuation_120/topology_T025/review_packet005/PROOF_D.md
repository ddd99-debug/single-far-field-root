# Complete axial-space sign obstruction on the SAME actual shell family

Read PROOF_B.md and PROOF_C.md with their complete definitions and exact seed. All symbols below refer to that exact analytic family, not a trial geometry. Use real basis fields u_epsilon,z_epsilon, and the same fixed tau>0 from B. This proof strengthens C's selected-line test to the COMPLETE axial eigenspace and then to the actual nested original-plane pair. It does not claim a new geometric neighborhood beyond old continuity.

## 1. Even part of the actual intensity derivative and a real differential test

Let m be the real finite polynomial (C5), constructed from the exact seed and complete Eulerian v1. Define its polynomial extension symmetrically by
m_e(omega)=[m(omega)+m(-omega)]/2.
Then m_e is real and antipodal-even, integral m_e=0, and
integral omega_1^2 m_e=integral omega_1^2 m=tau K>0.               (D1)
The last equality is the actual first transverse flux from B; the even symmetrization deletes no part contributing to that moment. Thus m_e is not zero.

Put M_e=max_S2 |m_e|>0. Choose a compact negative subpatch P of positive area avoiding BOTH poles +/-e3, with
m_e<=-eta, 1-omega_3^2>=kappa>0 on P.
This is possible because a nonzero zero-mean continuous function has a negative open set, which cannot consist of two points. Fix an integer N>=1 with
eta kappa^2 area(P)(1+eta/M_e)^(2N)>4pi M_e.
Define the finite real antipodal-even polynomial
R(omega)=(1-omega_3^2)(1-m_e(omega)/M_e)^N.                     (D2)
The contribution to integral R^2 m_e on its nonnegative set is at most 4pi M_e: there 0<=1-m_e/M_e<=1 and (1-omega_3^2)^2<=1. The negative patch contributes at most the negative quantity on the left of the strict inequality, while all other negative contributions are nonpositive. Hence
integral R^2 m_e<0.
Since R^2 is even, change omega to -omega in half the integral to obtain
integral R^2 m=integral R^2 m_e<0.                              (D3)

This chooses one polynomial of finite degree BEFORE epsilon. It is not an increasing-order estimate or a numerical sweep. By C's complete finite-order physical Taylor argument, with the same actual v_epsilon=u_epsilon-i tau z_epsilon,
G_R(v_epsilon)<0 for all sufficiently small positive epsilon.  (D4)
The family also still satisfies M_xx(v_epsilon)>0 as in B.

Antipodal evenness is essential, rather than merely real polynomial coefficients. Every nonzero monomial of the polynomial extension R has even total degree. Therefore (-i)^|alpha| is real for each derivative monomial in D_R=R(-i grad)-R(e3), and D_R has REAL constant coefficients. Moreover R(e3)=0, so it annihilates the SAME plane exp(iz). None of these facts would follow from an arbitrary real polynomial chosen in C alone.

## 2. Two exact real bilinear forms on all axial coefficients

Fix a sufficiently small positive epsilon for (D4) and B's strict signs. Let
f=D_R u_epsilon, g=D_R z_epsilon.
They and their actual shell-side normal derivatives are real. Expanding the conjugate product for arbitrary complex A,B gives the EXACT identity
G_R(A u_epsilon+B z_epsilon)=Im(conjugate(A)B) L_R(epsilon),      (D5)
where
L_R=integral_B [f partial_nu g-g partial_nu f]dS.
There are no Taylor remainders in A or B. The diagonal terms are real; the two cross terms have opposite imaginary signs. Substituting the same selected coefficients A=1,B=-i tau into (D5) and using (D4) yields
L_R(epsilon)>0.                                                (D6)

Write q_u=partial_nu u_epsilon and q_z=partial_nu z_epsilon, real functions on the actual outer wall. Direct expansion gives
J(A q_u+B q_z)=Im(conjugate(A)B)(q_u grad_Gamma q_z-q_z grad_Gamma q_u).
The xx entry of -Sym(F tensor e3) is identically zero for all data, so
M_xx(A q_u+B q_z)=Im(conjugate(A)B) S(epsilon),                  (D7)
where S=C_xx(q_u+i q_z). The complete actual computation in B gives
S(epsilon)=-K epsilon+O(epsilon^2)<0                            (D8)
for small positive epsilon, K>0. Equations (D5) and (D7) retain the actual normal, area and all field modes and are exactly bilinear for every coefficient, regardless of its magnitude or epsilon dependence.

For a physical original-plane normal, the original full radiation identity requires M_xx>0: its farfield is not zero and omega_1 cannot vanish on a nonempty open patch where that farfield is nonzero. Thus (D7)-(D8) force Im(conjugate(A)B)<0. But (D5)-(D6) then give G_R<0, contrary to (C1). If Im(conjugate(A)B)=0, M_xx=0 already contradicts the strict requirement. No division by a phase ratio or positive lower bound on it is used. Arbitrarily small or discontinuously chosen epsilon-dependent phase ratios are therefore included.

It follows that NO complex linear combination in span_C{u_epsilon,z_epsilon} can have the full physical original-plane Cauchy normal on B. Nonzero scalar rescaling is already included among these coefficients.

## 3. Completeness of the axial space after actual spectral correction and scaling

At the round seed the ENTIRE spatial spectrum at eigenvalue1 has dimension eight, and the entire invariant axial subspace has dimension two, as proved for all degrees in EXACT_SEED_B.md. Compact resolvent isolates 1 from every other AXIAL eigenvalue. Choose a circle about 1 lying in this axial resolvent gap.

The actual mass-and-energy pullback in B varies analytically as a uniformly elliptic form on the same form domain. Its resolvent on that fixed contour varies continuously in operator norm (one may use the resolvent identity after the actual mass conjugation), so the Riesz projection has the constant rank two for all sufficiently small parameters. Its full complementary spectrum stays outside that contour. This is a statement about the whole axial operator, not a finite angular Galerkin problem.

The two real analytic constraints in B make its restriction K=lambda(epsilon) I, with lambda(epsilon) near1. These two eigenfields account for ALL axial eigenfunctions at that eigenvalue before scaling, because any additional eigenfunction at lambda(epsilon) would belong to the same rank-two projection. Scaling both domains by sqrt(lambda(epsilon)) divides every eigenvalue by lambda(epsilon). Thus an eigenfunction at frequency1 on the scaled actual shell corresponds to an eigenfunction at lambda(epsilon) before scaling. Consequently
E_1^axial(B_epsilon\cl A_epsilon)
   =span_C{u_epsilon,z_epsilon}                                (D9)
exactly. The argument does not assert that the full nonaxisymmetric eigenspace has dimension two; additional spatial modes remain allowed. Real fields form a real basis because the operator and all domain maps are real.

## 4. Passage from same full farfield to the actual axial shell contradiction

Suppose the two actual sound-soft materials A_epsilon and B_epsilon in B had equal complete complex farfields for the SAME original unit plane. Each is invariant under rotations about e3 and has connected own exterior; uniqueness of its physical exterior problem therefore makes U_A[p] and U_B[p] axisymmetric. This is an actual source-and-geometry symmetry argument, not an assumption that every field in the full spatial eigenspace is axial.

Strict nesting makes U_A a genuine fluid field on the whole shell. Rellich uniqueness gives U_A=U_B on the complete exterior of B. The smooth U_A field is defined across B in its own fluid. Its trace on B is therefore zero, and its material-outward normal there equals q_B[p]. On A its complete trace is also zero. Its shell restriction belongs to the full axial Dirichlet eigenspace in (D9). It is not identically zero: otherwise unique continuation on the connected exterior of A would contradict its nonzero plane incidence at infinity.

Represent that restriction by constants A,B in (D9). The exterior equality already identifies every finite jet at B from the actual outside; equivalently the value/normal gluing in C cancels the whole interface source and yields the same smooth jets. No unknown field is evaluated in its opponent's solid. Hence the shell normal must satisfy BOTH exact necessities M_xx>0 and G_R>=0 of the actual U_B[p]. Section2 proves these cannot coexist. This contradicts the alleged equality of full farfields.

Thus every sufficiently small positive epsilon in this SAME constructed family gives unequal original-plane farfields, despite the existence on its full actual shell of the B field whose first M matrix is positive. The proof includes all its actual axial modes and all whole walls; it does not impose equatorial reflection.

## 5. Geometry, original data, and precise contribution limit

The positive analytic radial graphs, common positive scaling, strict gap and ball-like topology are those already proved in B. Both materials have connected whole boundaries and connected whole exteriors, are simply connected, and are different. This establishes their admissibility in both selected CB/SC classes, not a reduction of arbitrary CB/SC to them. The fixed original k,d and coefficient-one source are restored by x=Oy/k; all flux signs are unchanged by their positive scale factors and the corresponding operator R(-i k^-1 O^T grad_x)-R(e3).

The conclusion is an exclusion for this one small axisymmetric analytic family. It does not exclude oblique/nonaxisymmetric incidents, an added common external component, general complete spatial eigenspace directions without physical symmetry, arbitrary radial pairs or full CB/SC. No quantitative epsilon radius, stability estimate, matched pair or protected new construction range is supplied.

Its geometric neighborhood is not claimed new: the round limiting pair already has unequal original-plane responses, so ordinary forward continuity excludes sufficiently small deformations. The additional mechanism proved here is the opposing signs of TWO exact real forms on the complete physically relevant axial eigenspace, obtained from the actual higher-flux calculation. The universal polynomial-flux interface and the spectral machinery remain OLD/REUSE. Worldwide/full-corpus novelty remains UNKNOWN.

