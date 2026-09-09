# Independent verification result

Run_id: 20260909T023501Z_49cee83d92c0

RH_MODE = AUDIT_RH. Model policy: gpt-6-astra / ultra for the verifier and both bounded mathematical helpers. Allowed history: the submitted statement and proof, isolated verifier instructions, public primary sources, and fresh reasoning. No past verdict or author assertion is a proof premise.

Terminal verdict: PROVED

This verdict is limited to the stated necessary-contact theorem. The native verification verdict is correct. It is not a canonical claim-ledger promotion and does not resolve unrestricted fixed-plane inverse-obstacle uniqueness or construct a distinct exact physical equal-data pair.

## Theorem and frozen hypotheses

At visible mutual boundary points of the two bounded smooth sound-soft obstacles, equal full complex far fields for the same fixed real k>0, real unit d, and coefficient-one incident exp(ik x dot d) imply: tangency forces equal outward orientation and local coincidence, propagating to whole coincident, everywhere-visible connected boundary components; transversality forces a rational normal angle whose reduced denominator does not exceed the common finite field order, and this angle is constant on every connected visible transverse subset.

The obstacles themselves and their boundaries need not be connected. Each original exterior is connected. Visibility refers exclusively to the boundary of the unbounded component of the common exterior. No symmetry, nesting, or analytic-boundary condition is added.

## Verification outcome

Twelve sequential proof-item records and two primary-reference records were checked. Critical errors: none. Gaps: none. All seven lemmas, both exact countertests, the failed strengthening and its scope, and the final theorem were inspected. Every bounded helper deduction was read by the verifier, and the geometry helper's explicit finite-order dependency was discharged by the separate primary-source audit.

The following numbered deductions are the verifier's mathematical reconstruction. Ordinary computations are exact symbolic reasoning, not numerical certificates or assertions based on model agreement.

## Standard analytic inputs

The outgoing Helmholtz difference exists outside a ball and has zero complete complex far field. In the outgoing spherical-harmonic expansion, its far-field coefficients are nonzero constant multiples of the outgoing radial-mode coefficients. Zero far field therefore kills every mode, which is the Rellich statement used here. Equality extends on the connected open set G_infinity by interior continuation.

For a real component v, the function exp(ks)v(x) is harmonic in one additional real variable. Harmonic analyticity gives interior analyticity and continuation; this is an interior statement and makes no claim of analyticity across a smooth boundary. Local smooth Dirichlet elliptic regularity is used only on each original C-infinity boundary: flattening yields a uniformly elliptic equation with smooth coefficients and homogeneous trace; local boundary regularity bootstraps to every derivative on smaller patches. No regularity of the boundary of G_infinity is used.

## Sequential deductions

### Statement and dependencies

Hypotheses checked: k>0 fixed; d is real unit vector and incident coefficient is one; bounded open obstacles with C-infinity one-sided boundary; each exterior G_i connected; physical outgoing scattered fields; full complex far-field equality; visibility means boundary membership for the unbounded common-exterior component.

1. The difference of scattered fields is outgoing and has zero far field, hence is zero outside a ball by the stated Rellich theorem.
2. Unique continuation on connected G_infinity gives U1=U2 there because their prescribed incidents are identical.
3. For real k,d, |exp(ik x·d)|=1, so U_i cannot be identically zero since u_i^s=O(1/r).
4. Each G_i is connected, as required when using nontriviality and unique continuation near an arbitrary boundary point.
5. Smoothness is needed only up to each original boundary; no regularity of boundary G_infinity is asserted.

Finding: no critical error and no gap.

### Lemma 1. Finite order at a smooth homogeneous Dirichlet boundary

Dependencies: Primary reference check: Kenig--Zhao Section 3; interior unique continuation of harmonic functions.

1. A nonzero complex Helmholtz solution has at least one nonzero real component v; real k makes v a solution of the same real equation. By continuation on connected G, v is nonzero in every local interior neighborhood.
2. For W(x,s)=exp(ks)v(x), Delta_(x,s) W=exp(ks)(Delta_x v+k^2 v)=0. Smoothness and zero boundary trace pass to the product domain; infinite-order flatness at a passes to (a,0).
3. Choose F(y,t)=gamma(y)+t nu(y) on the smooth product boundary in R4. The columns partial_y F are orthogonal to partial_t F=nu, since nu·partial_y gamma=nu·partial_y nu=0. Thus g=DF^T DF has g_4j=0; A=|det DF|g^(-1) has A_4j=0. Orthonormal differential yields A(0)=I. Local ellipticity and bounded derivatives follow from smooth invertibility.
4. On the upper half-ball flat boundary the outer normal is -e4, X4=0, and A X·n=0. Bounds |A-I|<=C0|X| and |grad A|<=C0 give the exact Dini modulus needed in the checked source. Local smooth collar extension accommodates the source's ambient coefficient convention.
5. If H(r)=0 then positivity of the weight and continuity give zero on the spherical part; w already vanishes on the disk. Testing the divergence equation against w gives zero Dirichlet energy, hence zero in the half-ball. Undoing F contradicts harmonic continuation of the nonzero W.
6. From exp(Cr)N(r) nondecreasing, 0<=N(r)<=M0=exp(Cr0)N(r0). Integrating H'/H<=(n-1+2M0)/r+C between r and r0 gives H(r)>=H(r0)exp(-Cr0)(r/r0)^(n-1+2M0). A smooth flat w instead has H(r)<=C_L r^(n-1+2L) for every integer L, which contradicts this lower bound for large L.
7. Finite order of a real component excludes flatness of the complex field. If P_N is the first nonzero Euclidean Taylor term, N>=1 and the PDE jet of degree N-2 gives Delta P_N=0 (automatic for N=1).
8. Boundary parametrization x=(y,O(|y|^2)) and the zero trace imply P_N(y,0)=0. Writing P_N=sum t^j p_j gives (j+2)(j+1)p_(j+2)=-Delta_y p_j. If p0=p1=0 every p_j=0; hence partial_t P_N(y,0) is nonzero.

Finding: no critical error and no gap.

### Lemma 2. Equality of every boundary jet at a visible contact

Dependencies: field equality on G_infinity; Lemma 1.

1. Visibility gives points x_l in the open set G_infinity with x_l->a. Differentiating U1=U2 within that set gives equality of each fixed Euclidean derivative there.
2. One-sided smooth regularity on each original boundary makes each derivative continuous along this same sequence. Taking limits equates every jet without requiring any cone, regularity, or density condition for G_infinity.
3. Smooth local extensions across the separate original boundaries have these same one-sided jets; their values outside the physical domains are not treated as Helmholtz solutions.
4. Lemma 1 supplies a first common nonzero finite degree. Applying each boundary parametrization to its own zero trace gives both tangent-plane zeros.

Finding: no critical error and no gap.

### Lemma 3. Finite-order tangential separation is impossible

Dependencies: Lemma 1; Lemma 2.

1. Tangency makes the second smooth boundary a graph t=h(y), h(0)=0 and dh(0)=0, in a common chart.
2. Equal field jets remain equal after composition with the same smooth coordinate map. Hadamard division V1=t a is an exact smooth identity because V1(y,0)=0.
3. Taking the Taylor jet of the exact identity V2(y,h(y))=0 and replacing the field jet by V1 yields h a(y,h)=0 in C[[y1,y2]]. Jet composition is valid since h(0)=0.
4. If h is not formally zero, the formal power-series ring has no zero divisors and forces a(y,h)=0.
5. With orthogonal differential at the base point, the leading homogeneous field polynomial remains harmonic. The leading term of a is P_N/t of degree N-1. Substitution t=h(y)=O(|y|^2) makes every monomial containing t higher order; the surviving degree N-1 term is partial_t P_N(y,0), nonzero by Lemma 1.
6. This contradicts formal vanishing and proves h is flat. The argument requires no Taylor convergence and does not yet claim actual local coincidence.

Finding: no critical error and no gap.

### Lemma 4. An infinitely flat accessible second zero graph forces infinite-order Cauchy data

Dependencies: Lemma 1; smooth Helmholtz equation in a normal chart.

1. On the given open E, h>0 and V1(y,h(y))=0 imply a(y,h(y))=0 by exact division by h. These evaluations lie in the physical exterior.
2. For each beta, differentiate this identity on E. Every chain-rule term other than partial_y^beta a(y,h(y)) contains at least one positive-order derivative of h.
3. Approach 0 through E. Flatness makes all those derivatives tend to zero; smooth derivatives of a remain bounded. Thus partial_y^beta a(0,0)=0 for every beta. Openness, not thickness or connectedness, is the property that justifies differentiating.
4. The zero trace supplies all tangential jets of V1. The argument just proved all tangential jets of partial_t V1 vanish.
5. In boundary normal coordinates the operator has a nonzero coefficient of partial_t^2 and smooth coefficients. Its other terms use at most one normal derivative. Differentiating by arbitrary tangential multi-indices and successively in t expresses each next normal jet through already zero lower normal jets; derivatives of coefficients multiply those zero jets.
6. All mixed jets therefore vanish. Invertibility of the chart transports flatness back to Euclidean coordinates, contradicting Lemma 1.

Finding: no critical error and no gap.

### Lemma 5. Complete classification of visible tangential contacts

Dependencies: Lemma 3; Lemma 4.

1. Normal fields at a tangency have the same or opposite orientation; these are exhaustive. Lemma 3 gives flat separation in either case.
2. In the same-normal case, shrink to a cylinder in which both exterior sides are t>0 and t>h(y), and choose a height exceeding both graph values. The region t>max(0,h(y)) is connected by vertical and horizontal paths.
3. Visibility gives points of G_infinity in this connected region. A connected subset of G1 intersect G2 that meets its component G_infinity lies entirely in that component.
4. For every h(y)>0 in this cylinder, a vertical limit from that region gives U1=0 at the second boundary, so a positive open graph set accumulating at 0 is forbidden by Lemma 4.
5. If negative values accumulate instead, swap obstacles. The projection from M1 to M2 in a collar is a local diffeomorphism; coincidence to all orders is invariant under such smooth charts, and M1 lies on the exterior side of M2 at the corresponding negative-separation points. The swapped graph therefore has positive flat separation on an open set accumulating at 0 and is also excluded.
6. If h were not identically zero in any neighborhood, a sequence of nonzero values approaching 0 would have an infinite positive or negative subsequence. Both have been excluded; hence h=0 locally.
7. In the opposite-normal case, the local common exterior is exactly 0<t<h(y). Projection of its open portion belonging to G_infinity is an open E with h>0 and 0 in its closure.
8. Once one point of a vertical interval belongs to G_infinity, the connected interval stays in that same component of the common exterior. Its upper limit supplies the second zero graph for V1. Lemma 4 gives a contradiction.
9. If opposite-oriented graphs coincide locally, there is no local common exterior, which independently contradicts visibility. No trapped component is identified with G_infinity.

Finding: no critical error and no gap.

### Lemma 6. Exact angle restriction for a harmonic polynomial

Dependencies: polynomial harmonic Cauchy recurrence in Lemma 1.

1. For reflection R in a zero plane, S=P_N+P_N composed with R is harmonic, has zero trace on that plane, and has zero normal derivative there because reflection reverses that derivative. The polynomial Cauchy recurrence forces S=0.
2. Oddness under both reflections gives invariance under their composition, a rotation of angle 2theta about their intersection axis, up to sign or supplementation that does not affect the argument.
3. In cylindrical coordinates, a degree N polynomial is a finite Fourier sum sum_m c_m(rho,z)exp(im phi), with |m|<=N. Reflection oddness kills the m=0 coefficient. Thus at least one c_m is not identically zero with 1<=|m|<=N.
4. Fourier independence under rotation gives (exp(2im theta)-1)c_m=0. Therefore m theta is an integer multiple of pi and the reduced denominator of theta/pi divides |m|<=N.
5. Changing normal orientation changes theta to pi-theta; this leaves a rational reduced denominator unchanged. Complex coefficients cause no change in the algebra.
6. The FBGJ theorem is accurately contextualized; it is not used as a full-neighborhood continuation premise for either physical field.

Finding: no critical error and no gap.

### Lemma 7. A visible shared tangent point fixes a whole boundary component

Dependencies: Lemma 5; compactness of bounded obstacle boundary.

1. Define S inside a connected component M of boundary D1 using membership in boundary D2 and boundary G_infinity together with equal outward normals.
2. Closedness of both boundary sets and continuity of the normal fields imply S is closed in M. The initial visible tangency belongs to S by Lemma 5.
3. Every point of S has local coincident boundaries by Lemma 5. Its local same-side exterior is connected and, by that point's visibility, belongs to G_infinity. Nearby common boundary points are therefore visible, with the same orientation; S is open.
4. Nonempty clopen S in connected M equals M. Thus every point of M has the desired visibility and orientation.
5. Local coincidence makes M open in boundary D2. A component of the compact boundary D1 is compact, and hence M is closed in boundary D2. Since M is connected and nonempty, it is exactly one connected component of boundary D2.

Finding: no critical error and no gap.

### Exact countertest 1. Rational-angle W_m

Dependencies: explicit entire series and elementary differentiation.

1. The series for F_m has infinite radius by the coefficient ratio; F_m(0)=1/m!. Its coefficients satisfy 4(q+1)(q+m+1)c_(q+1)=-kappa^2 c_q.
2. H_m=Im(x+iy)^m is a real homogeneous harmonic polynomial. Euler's identity and the product rule give Delta_xy(H_m F(t))=4H_m[t F''+(m+1)F'], t=x^2+y^2.
3. The coefficient recurrence yields the transverse equation; partial_z^2 exp(i eta z)=-eta^2 exp(i eta z) and eta^2+kappa^2=k^2 give the full Helmholtz equation exactly.
4. H_m=rho^m sin(m phi), so its stated meridional planes are zero sets. At every axis point the first Taylor term is exp(i eta z0)H_m/m!, of total degree m.
5. For distinct planes (m>=2 and an appropriate coprime q), the reduced rational angle denominator is m, so the N bound is sharp in this auxiliary class. The m=1 member simply has one zero plane; it does not purport to provide a transverse pair.
6. On every nonzero neighborhood the real transverse factor has locally fixed sign, while eta=k/2>0 supplies phase variation with z.
7. The field vanishes on the whole axis. A prescribed coefficient-one plane-wave-plus-outgoing total field must have modulus approaching 1 on every unbounded ray, so this model cannot have that physical decomposition. It is a valid auxiliary countertest only.

Finding: no critical error and no gap.

### Exact countertest 2. Strictly separated spherical zero surfaces

Dependencies: elementary trigonometric calculus; explicit j1 formula.

1. On (pi,3pi/2) and (2pi,5pi/2), tan t-t is continuous, starts negative, tends to positive infinity, and has derivative tan^2 t>0 in each open interval. Each specified root therefore exists uniquely and alpha<beta.
2. Expanding sin and cos shows j1(kr)/r=k/3-k^3 r^2/30+..., a power series in r^2 with infinite radius. Multiplication by x1+i x2 yields an entire real analytic field.
3. If f(r)=j1(kr)/r, the explicit formula gives f''+4f'/r+k^2f=0 away from 0. The identity Delta(f(r)(x1+i x2))=(f''+4f'/r)(x1+i x2) verifies Helmholtz there, and smooth analyticity extends it through 0.
4. The equations tan alpha=alpha and tan beta=beta imply j1(alpha)=j1(beta)=0 since cos is nonzero at those roots. Both full spheres are zero surfaces; the corresponding distinct balls are bounded smooth geometries with connected exteriors.
5. A nonempty open spatial set contains a point off the axis and the zero spheres. Near it the radial factor is nonzero real, and the azimuthal angle of x1+i x2 varies, proving nonconstant phase in the stated sense.
6. Writing W(r omega)=j1(kr)(omega1+i omega2) gives W=O(1/r) and (partial_r-ik)W=O(1/r) uniformly.
7. On x=-r d, p=exp(-ikr), so (partial_r-ik)(W-p)=2ik exp(-ikr)+O(1/r), which fails the Sommerfeld condition. Consequently these are not physical equal-data obstacles for W.
8. The surfaces have no mutual contact, so all contact restrictions hold vacuously. They refute the proposed global inference in the auxiliary common-zero Helmholtz class, not in the original physical class.

Finding: no critical error and no gap.

### First failed strengthening, remaining arrow, and provenance

Dependencies: two exact countertests.

1. The separated-sphere example directly refutes the auxiliary inference from common-zero geometry plus contact restrictions to identical boundaries.
2. The geometric statement about intersecting spheres is realizable: two equal-radius R spheres whose centers are sqrt(2)R apart meet transversely in a circle with perpendicular outward normals. The exterior of their union is connected and that intersection is visible geometrically.
3. Neither example supplies a physical coefficient-one fixed-plane equal-data pair. The packet explicitly leaves exclusion or construction of remaining permitted physical pairs open.
4. Claims about an author's prior download and tooling actions are provenance, not mathematical premises. This verifier used freshly retrieved primary PDFs and fresh deductions; no prior verdict was used.

Finding: no critical error and no gap.

### Theorem. Visible-contact restrictions for the original physical equal-data problem

Dependencies: field equality and nontriviality; Lemmas 1--7.

1. All hypotheses remain those of the submitted statement. At each visible point, Lemmas 1--2 supply equal nonzero finite-order jets using the original physical fields.
2. Tangential contacts have equal outward orientation and actual local coincidence by Lemma 5, and the full coincident visible boundary components follow by Lemma 7.
3. At a transverse contact the two tangent planes are distinct and the common harmonic P_N vanishes on both. Lemma 6 yields the normal-angle rationality and reduced denominator at most that point's N.
4. The angle arccos(nu1·nu2) is continuous on the visible transverse set. Dividing by pi maps any connected subset continuously into Q; a subset of Q with two distinct points is disconnected by an intervening irrational cut. The image is therefore a singleton.
5. No path connectedness of the subset, uniform N on that subset, boundary connectedness, nesting, symmetry, or analyticity is needed.
6. The fixed values of k,d and incident coefficient are preserved. Their special numerical values are not used; their role is a common real-wavenumber PDE and a nonvanishing fixed common incident. Connectedness of the separate exteriors is used for nontrivial continuation, and boundedness supplies the far-field setting and component compactness.
7. The conclusion is exactly the scoped necessary-contact theorem. The original unrestricted uniqueness/existence alternative remains unresolved.

Finding: no critical error and no gap.

## Primary-reference verification

The required theorem searches were attempted before web fallback. Both searches returned unrelated results. This was recorded as a retrieval outcome, not a mathematical negative finding. Version-pinned primary PDFs were then obtained and read.

### Lemma 1: Kenig--Zhao boundary frequency

Source: [primary PDF](https://arxiv.org/pdf/2102.07281v1), printed 10--18; Proposition 3.10 and Corollary 3.28; key equations visually checked on pp.12 and 17.

Section 3 assumes a Lipschitz domain, symmetric elliptic A, A(0)=I, A(X)X·n>=0, |A-I|<=theta(|X|), |grad A|<=theta(|X|)/|X| and Dini integrability. The submitted Euclidean weight mu is the source's eta-tilde, not its intrinsic metric weight called mu. Equation (3.14) makes D,H identical to the submitted definitions; (3.12) and (3.31) give the claimed specialization for theta(r)=C0 r.

Use a collar map F(y,t)=gamma(y)+t nu(y) for the product boundary in dimension four. Its metric has zero mixed normal-tangent entries; A=|det DF|(DF^T DF)^(-1), so A_4j=0 and the flat outward normal is -e4, giving A X·n=0. Smoothness gives the coefficient estimates. F and A extend locally to both sides; all source identities are local. No boundary analyticity, global convexity, positive solution, or connected obstacle boundary is required.

H>0 follows from an energy test if a spherical trace were zero and from continuation of the nonzero harmonic lift. Almost-monotonicity bounds N above at smaller radii. Integrating the logarithmic-height upper derivative from r to r0 gives a lower polynomial bound, incompatible with a smooth flat function.

Finding: matched and applicable within the stated scope; no critical error and no gap.

### Lemma 6: contextual Fernandez-Bertolin--Grochenig--Jaming reference

Source: [primary PDF](https://arxiv.org/pdf/1711.05520v2), printed 15--17, Theorem 4.1 and proof.

The theorem concerns hypersurfaces meeting at an interior point of the domain on which the Helmholtz solution exists. Its normal-angle condition is arccos(nu1·nu2) outside pi Q. The proof uses local spherical harmonics and the nonzero sine determinant.

The submitted packet correctly labels this as contextual only and does not apply it across a merely smooth obstacle boundary. Its Lemma 6 is proved directly for the finite homogeneous harmonic jet, supplied by Lemmas 1--2. Thus no unavailable full-neighborhood hypothesis is imported.



Finding: matched and applicable within the stated scope; no critical error and no gap.

## First unsupported or false line and scope boundary

There is no unsupported or false line in the claimed scoped theorem or its supporting mathematical packet. The first attempted strengthening is explicitly identified by the author as false in the auxiliary Helmholtz class; the two separated spheres verify that claim. It is not used to prove the theorem.

Exactly one physical arrow remains outside this completed audit: coefficient-one fixed-plane incidence and outgoing scattering, together with two distinct admissible equal-data obstacles, must exclude unequal boundary components that stay separated or meet only at permitted rational-angle curves. This packet does not prove that exclusion or construct a physical counterpair. Its explicit acknowledgement of that open arrow is a correct scope limitation, not a gap in the necessary-contact theorem.

No numerical certificate or formal proof-assistant result is asserted. No Lean build or axiom audit was requested or used. No canonical state, frozen source, Git branch, B-device workspace, Goal status, publication, package, or runtime was changed.

## Reproduction and artifact index

1. Read the submitted proof in its displayed order, then compare the numbered deductions above with the corresponding lemma or countertest.
2. Inspect sources/kenig_zhao_2102.07281v1.pdf, printed pp.10--18, and sources/fbgj_1711.05520v2.pdf, printed pp.15--17. Full extracted text is preserved beside each PDF. Key Kenig--Zhao formulas were also checked visually on local renders of printed pp.12 and 17.
3. Inspect sources/arxiv_search_1.json and sources/arxiv_search_2.json for the exact initial theorem queries and raw returned matches. Retrieval and rendering commands are preserved in sources/REPRODUCE.ps1.
4. See local_geometry_audit.md and angle_countertests_audit.md for the independent bounded deductions, with their dependency boundaries clearly marked.
5. Persistent native records are in ../../memory/20260909T023501Z_49cee83d92c0/: statement_checks.jsonl, reference_checks.jsonl, failed_checks.jsonl, events.jsonl, and verification_reports.jsonl. The final native output is verification.json.
6. CHECKSUMS.sha256 hashes all delivered files except the manifest itself and the controller-owned, actively locked log.md, and also records the run's persistent memory files. The controller archived prompt.md in this result directory when the native output was written; that input packet is included in the manifest. Verify those hashes before reusing this audit.

The declared done_when conditions are: complete sequential audit, primary-source checking, all findings persisted, strict verdict synthesis and validation, successful native output write, and artifact-integrity verification. The native-output and integrity checks are recorded in the run's completion events.
