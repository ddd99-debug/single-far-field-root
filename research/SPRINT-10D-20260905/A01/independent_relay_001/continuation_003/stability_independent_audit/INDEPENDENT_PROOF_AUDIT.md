# Independent audit of the closed-zero-domain stability theorem

RH_MODE: AUDIT_RH. This is an independent mathematical reconstruction of sections 1--7 of the frozen author proof

    phase_attack/closed_surface_compactness/STATEMENT_PROOF.md

whose SHA-256 is

    e1c0fa09be294d63c5370344e50b69752b2fbe100aff4cf651b78a435a983668.

The frozen input was read only. No native verifier was called or duplicated. The native M13 run and any publication decision remain with the controller.

## 1. Audit conclusion and exact scope

No counterexample or mathematical gap was found in sections 1--7 under their stated hypotheses. The abstract stability theorem is supported by a complete compactness proof. The two-kernel application supplies its required no-surface hypothesis by a separate complete local argument.

The theorem fixes k, a nontrivial complex Helmholtz solution F on B_R, and a compact K strictly inside a smaller ball B_rho. It assumes that {F=0} contains no nonempty embedded smooth two-dimensional patch. It then excludes every nonempty open zero-boundary domain with closure in K for all Helmholtz fields in a sufficiently small C^1 neighborhood of F. No regularity or convergence of the candidate domains is needed.

The decisive assumptions are present in the frozen statement: analyticity supplied by Helmholtz; zero values on the ENTIRE topological boundary; fixed frequency; C^1 control on a containing convex ball; and one fixed compact support region strictly inside that ball.

Section 8's separate physical window/thickening convergence is outside this audit. Passing sections 1--7 does not supply a second equal-data obstacle or prove the original unrestricted inverse problem.

## 2. No smooth zero surface implies H^2-nullity

The derivative-hypersurface argument is valid. Here is an independent reconstruction of the two possible concerns: finite-order vanishing and countability.

Choose a nontrivial real component f of F. Real analyticity on the connected ball ensures that its vanishing order at every zero is finite. If all derivatives vanished at one point, its Taylor series would vanish on a neighborhood and the analytic identity theorem would make f identically zero.

At a point x where F=0, let m>=1 be the order of f. Some derivative D^alpha f with |alpha|=m is nonzero. Choose j with alpha_j>0 and put beta=alpha-e_j. Then

    D^beta f(x)=0,          partial_j D^beta f(x)!=0.

Thus x lies on the regular part H_beta of the analytic level set D^beta f=0. The index set of multi-indices beta is countable. Each regular part is a second-countable analytic hypersurface and has a countable atlas of connected coordinate patches.

These auxiliary H_beta need not be contained in {F=0}. This is harmless and essential: they are a countable smooth covering of the zero set, not a purported stratification of it. On any connected chart, the restrictions of Re F and Im F cannot both be identically zero, since that would be the forbidden smooth zero patch. A nontrivial analytic restriction has a two-dimensional null zero set. The joint zeros are a subset of that null set.

The elementary analytic-nullity proof in the author input also checks. A nonzero finite-order derivative tensor has a nonzero directional derivative of that order. In a small rotated box, that derivative stays nonzero. Repeated Rolle's theorem bounds the number of zeros on every line in that direction by the derivative order. Fubini gives nullity in the box; a countable cover gives it on the chart. If the order is zero, the function has no zeros in a small box.

Analytic chart maps are locally Lipschitz on compact subcharts. They transfer two-dimensional null measure to H^2-null measure in R^3. Countable subcharts and multi-indices therefore give H^2({F=0})=0.

No nodal stratification theorem or finite number of components is implicit in this step. Without the analytic hypothesis, absence of a smooth patch alone would not justify this measure conclusion; the frozen proof does use analyticity.

## 3. The complement is path connected

For a in B_R with F(a)!=0, continuity gives dist(a,Z)>0, where Z is the relative zero set in B_R. Radial projection

    pi_a(x)=(x-a)/|x-a|

is Lipschitz on Z: for |x-a|,|y-a|>=s>0, its difference is bounded by 2|x-y|/s. Hence pi_a(Z) is H^2-null on S^2.

Every point q whose segment from a meets Z lies in the bounded cone over pi_a(Z). This cone has three-dimensional outer measure zero. One may use the stated polar-coordinate argument. Alternatively, cover the spherical null set by small patches of radii r_j with sum r_j^2 arbitrarily small; split the bounded radial interval into O(1/r_j) pieces for each patch. The resulting three-dimensional cover has total volume bounded by a fixed constant times sum r_j^2. This directly proves the outer-measure assertion without a measurability concern about projected sets.

For a,b outside Z, choose q outside both exceptional cones. The two line segments lie in the convex ball and avoid Z. Therefore B_R\Z is path connected. Exactly the same argument works in B_rho.

The proof needs neither a tubular neighborhood of Z nor a global list of its analytic strata. The relative nature of Z near boundary(B_R) causes no difficulty because each endpoint a has its own positive distance from Z.

## 4. Arbitrary-domain zero extension: Lipschitz and H^1_0

Let Omega have closure in K and let G be smooth on the containing ball, with G=0 on every point of boundary(Omega). Put v=1_Omega G.

The claimed global Lipschitz estimate is correct. If two endpoints belong to Omega, their v-values are G-values, and the straight segment joining them lies in the containing convex ball. It need not remain in Omega; G is defined on the whole ball, which is precisely why the derivative estimate still applies. For mixed membership, the first exit point along the joining segment lies on boundary(Omega), and the segment before that exit lies in closure(Omega). The zero boundary value then gives

    |v(x)-v(y)|<=L |x-y|,
    L=sup_(B_rho)||D G||.

For two points outside Omega both values vanish. This proves global continuity and the Lipschitz constant even if the domain has infinitely many components or a highly irregular boundary.

The H^1_0 assertion is not being inferred from a rough-boundary trace theorem. Write s(x)=dist(x,Omega^c). A nearest complement point is on the boundary, so the same estimate gives

    |G(x)|<=L s(x),       x in Omega.

Let chi_h(s) vanish for s<=h and equal one for s>=2h, with slope at most 1/h. The support of chi_h(s)G is compactly contained in Omega: it is bounded and at distance at least h from the complement. Interior mollification therefore approximates it by C_c^infinity(Omega) functions.

The gradient error is

    (1-chi_h) grad G - G chi_h'(s) grad s.

The first term is bounded by L on the shrinking inner strip. Since |grad s|<=1 almost everywhere, the second is bounded by 2L on h<s<2h. The strips decrease to the empty set inside Omega and have finite measure. Their gradient error tends to zero in L^2, and the value error does too. Thus G|Omega is indeed in H^1_0(Omega).

Zero-extension isometry for H^1_0, obtained by C_c^infinity approximation, gives the exact almost-everywhere gradient

    grad v=1_Omega grad G.

This remains valid even if boundary(Omega) has positive measure. No boundary-area or boundary-capacity assumption has entered.

For a nontrivial Helmholtz G, analytic continuation prevents G from being identically zero on the nonempty open Omega. Testing its weak equation using the now-established H^1_0 function G|Omega gives

    ||grad v||_2^2=k^2||v||_2^2>0.

The conjugated test handles the complex field exactly; no reality or constant-phase assumption is used.

## 5. The volume and nonvanishing-mass bounds

The ordinary homogeneous Sobolev inequality in R^3 applies to the compactly supported zero extension. For complex v, apply it to |v| and use |grad|v||<=|grad v| almost everywhere. Hölder and the energy identity give

    ||v||_2^2
       <= |Omega|^(2/3)||v||_6^2
       <= C_S^2 k^2 |Omega|^(2/3)||v||_2^2.

The last norm is nonzero, so

    |Omega| >= (C_S k)^(-3)=m_0>0.

The exponent and constant dependence in the frozen proof are correct. No connectedness or smoothness of Omega is needed.

Now suppose G_n->F uniformly on K. Since F is nontrivial analytic, its volume-zero set in K has measure zero. Continuity of measure for the decreasing sublevel sets gives an a>0 for which

    |{x in K:|F(x)|<=2a}|<m_0/2.

For all large n, uniform error less than a makes |G_n|>=a on the complementary high-value set. As Omega_n has volume at least m_0, at least m_0/2 of its volume is in that high-value set. Therefore

    ||1_(Omega_n) G_n||_2^2 >= a^2 m_0/2.

This is a genuine lower bound for the unnormalized cut-off fields themselves. It does not require normalization of their eigenfunctions, a convergent domain sequence, or a lower bound on boundary size. If |K|<m_0, existence of the domains is already impossible; this trivial case causes no issue.

## 6. The compactness contradiction

C^1 convergence on closure(B_rho) gives a common Lipschitz constant for v_n=1_(Omega_n)G_n. Their values are uniformly bounded and their supports lie in the same compact K. Arzela--Ascoli on a ball containing K yields a uniformly convergent subsequence; extension by zero outside that ball makes convergence uniform on all of R^3.

The limit v is continuous, is supported in K, and has positive L^2 norm by section 5 and dominated convergence. At every point of B_rho, passing to the limit in v_n(x) in {0,G_n(x)} gives

    v(x) in {0,F(x)}.

On B_rho\Z the quotient v/F is a continuous {0,1}-valued function. The complement is connected, so the quotient is constant. Compact containment K subset B_rho leaves a nonempty open annulus outside K. Analytic nontriviality of F supplies a point in that annulus where F!=0, and v is zero there. The constant quotient is therefore zero.

At points of Z the two limiting alternatives both give v=0. Outside B_rho the support condition also gives v=0. This contradicts the positive norm.

The contradiction proves existence of the stated C^1 stability tolerance. There is no hidden limiting domain or assertion of boundary convergence.

## 7. The two-Poisson-kernel hypothesis

For fixed nonresonant R and nonparallel omega_1,omega_2, the displayed interior Poisson kernels are real analytic and individually axially symmetric. Their value at the origin is

    1/[4pi R^2 j_0(kR)] != 0.

The real-linear independence of c_1,c_2 means that the real 2 by 2 coefficient matrix has nonzero determinant. Hence F=0 is precisely the joint zero condition K_1=K_2=0.

Suppose the two kernels share an embedded smooth surface patch M. For each kernel, its nonzero-gradient points are dense in M. If an open subpatch had zero gradient, its value and normal derivative would both vanish there. Flatten a small portion of the smooth patch, extend the kernel from one side by zero on the other, and integrate by parts. Both interface terms vanish. The extension is a weak Helmholtz solution across the interface and hence analytic. It vanishes on one side and therefore on the other; analytic continuation makes the original nontrivial kernel zero, a contradiction. This argument does not assume the patch is analytic.

The rotation field X_j=omega_j cross x is tangent to M on the dense noncritical set because it annihilates K_j and the nonzero gradient is normal to M. Continuity of the tangent bundle makes X_j tangent everywhere. Lie brackets of smooth fields tangent along a smooth embedded submanifold remain tangent, so the bracket contributes the rotation field about omega_1 cross omega_2, up to sign.

The three axes are linearly independent. At a nonzero point x their rotation vectors span x-perpendicular. Since M has dimension two, its tangent plane equals x-perpendicular; the radius is therefore constant on a connected subpatch. The origin cannot belong to M because the kernels are nonzero there.

This subpatch is relatively open in a centered sphere S_b. Analyticity of K_1 on that connected sphere makes it zero on the entire sphere. Its degree-zero and degree-one harmonic projections yield j_0(kb)=j_1(kb)=0, since the corresponding denominators at R are nonzero. The explicit formulas

    j_0(z)=sin z/z,
    j_1(z)=sin z/z^2-cos z/z

have no common positive zero. The contradiction establishes the required no-surface hypothesis.

Nonparallel axes, rather than merely different directions, are essential to this argument and are explicitly assumed in the frozen statement. Nonresonance is also retained. No closedness or compactness of the hypothetical surface patch is used.

## 8. Independent child check and verification boundary

The child agent /root/finite_span_attack/green_geometry_check separately read sections 2--3 and 7 of the frozen input, verified its SHA-256, and independently reconstructed the derivative cover, outer-measure cone argument, and two-axis surface rigidity. It reported no counterexample or logical gap. Sections 4--6 and the full integration of the argument were reconstructed directly in this audit.

This is an independent author-level mathematical audit, not a replacement or label for M13's native verification. The standard homogeneous Sobolev inequality, compactness, and Helmholtz analyticity are accepted in their usual exact forms; no numerical or bibliographic-page claim is used to fill a mathematical gap.

No first unsupported line was identified in sections 1--7. The first external arrow outside this audit remains the separately supplied exact window/thickening convergence when applying the abstract result to the physical family. Its actual verification status must remain explicit.
