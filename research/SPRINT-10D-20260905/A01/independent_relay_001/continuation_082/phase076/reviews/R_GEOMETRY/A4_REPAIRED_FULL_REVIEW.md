# Independent full review of repaired A4 component preservation

Terminal verdict: CHECKPOINT.

No remaining unsupported implication was found in the exact selected scoped theorem of PROOF_REPAIRED.md. The original fixed-incidence inverse problem remains unresolved. This is a nonauthor audit finding, not a verifier-service or formal-proof verdict.

## Binding and repaired finding

Carrying proof: phase_076/tasks/A4/PROOF_REPAIRED.md, SHA256 5ac013c9e81a40677d04a71fa1976b7805bc83f3df1ff48ffbf66d5d61a58440. A byte-identical copy is preserved under review_snapshot_0455/A4_PROOF_REPAIRED.md.

The initial full proof, SHA256 ded546c678b8cb071c733349a68d2cdca62286da76322459c1f6781f54d5846d, contained the false ancillary statement that nodal-slit regularization could make O differ from G_Dplus under its finite closure-of-open-union construction. REVIEW_INITIAL.md preserves that rejection and the exact first false line. The repair proves equality and explicitly acknowledges the false objection; it leaves the initial proof and misleading historical draft filename untouched. The corrected regular-open lemma was supplied in this reviewer's independent pre-review work. Incorporation and exposure are disclosed. This repair review does not independently certify this reviewer's separate first-round result packet.

## Exact selected statement and hypotheses

D1,D2 are original-admissible bounded one-sided smooth obstacles with connected exteriors. Their actual fields have the SAME original k,d, coefficient-one incident plane, outgoing scattered parts, and equal FULL COMPLEX far fields. E denotes only the unbounded common exterior.

An exposed original component means a COMPLETE connected component Sigma of boundary(D2) meeting boundary(E). Any admissible same-data enlargement A with D2 subset A and E subset G_A must preserve Sigma as a whole oriented boundary component. A finite canonical fill of B4 global components in G2 minus closure(E) therefore cannot be smooth if a selected component contains an actual nonzero exterior collar of a patch of such a Sigma. Every exposed transverse intersection of the original pair supplies at least one such component on each directed side.

The theorem does not assert that all selected components are unfillable, that no alternative smooth second wall exists, or that an actual same-data pair has been constructed.

## Reconstruction of the carrying old dependency

The complete phase_033/P.md was checked in the scope actually needed: the finite boundary-order lemma, no tangent secondary sheet, equal-normal exposed contact, clopen propagation, and smooth separation facts. Its SHA256 is b5f7f3af282308ede31607404922070735ca859e668b5ad234b4d708ad4f433e. A prior acceptance label is not used as a premise.

The finite-order proof has the correct boundary sign. For harmonic v above a smooth graph, its weighted quantities satisfy

    H'=(n+2)H/s+I/(2s),
    sI'=(n+2)I+8J+B,
    B=integral_graph ((x-y).nu)|grad v|^2 w^2.

The outward graph normal and the Rellich flux give the displayed PLUS sign in the second identity. Choosing y=A r^2 e_n makes (x-y).nu nonnegative throughout the needed radii. Cauchy-Schwarz I^2<=16HJ then gives frequency monotonicity. The shifted-center weight comparisons yield a dyadic logarithmic growth bound with factors 1+O(r), whose product is finite. This supplies a fixed power lower bound and excludes infinite-order boundary vanishing. The harmonic lift exp(kt)u has the correct sign: its t-Laplacian cancels Delta_x u=-k^2u.

For the tangent-sheet lemma, the divided difference

    F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau

vanishes on the accumulating OPEN set where g>f and the secondary trace is zero. Every derivative consequently vanishes at the limiting point. The first nonzero boundary jet P_m is harmonic with P_m(s,0)=0; the first possible term of F is partial_z P_m(s,0). Its vanishing, together with zero Dirichlet polynomial, forces P_m=0 by the coefficient recursion in the normal variable, contradicting finite order. No lower gap bound, cone property, analytic physical boundary, or division by a normal derivative is used.

Equal outward normals at an exposed contact put the two exterior graph half-neighborhoods into the same accessible component. Applying the tangent lemma to either sign of their graph difference forces local equality. The set of locally shared oriented exposed patches is both open and closed in each compact connected original boundary component: limits retain exposure and equal normals, so the same local lemma applies. This is exactly the whole-component propagation used by A4.

The optional bounded-solid restatement uses connected exterior correctly. A connected smooth closed boundary surface separates space into bounded and unbounded sides. The connected physical exterior lies on the unbounded side; the bounded side cannot contain another physical boundary point, since its local exterior half-chart would then lie in that bounded side. It is therefore the complete solid component. No connectedness of the total obstacle or total boundary is assumed.

## Reconstruction of visible-component preservation

Take q in Sigma intersect boundary(E). D2 subset A puts q in closure(A), while E subset G_A supplies exterior points approaching q. Hence q is in boundary(A). Inclusion of smooth tangent interior halfspaces forces equal outward normals: a different orientation would leave a first-order inward cone for D2 outside A.

The common exterior of D2 and A is exactly G_A, which is connected and unbounded. Thus the old contact theorem applies to an ACTUAL admissible same-data nested pair at an exposed contact, not to arbitrary surfaces. It gives a shared patch and then all of Sigma. The orientation and bounded solid agree. No equality in any trapped old common-fluid pocket is needed.

## Reconstruction of the repaired fill and collar obstruction

For the finite selected union A0=D2 union V1 union ... union Vm, K=closure(A0). Its open complement is regular open. A component O of a regular-open set B is regular open because int(closure(O)) subset B and every small connected ball there meeting O lies in O. Therefore the new exterior is EXACTLY O, and the complementary filled obstacle is regular open as well.

Each selected component lies outside closure(E), and openness of E also excludes its intersection with every closure(Vi). Thus E is contained in O. The new boundary lies in boundary(D2) union all boundary(Vi), on which the continuous physical zero extension vanishes. Every swallowed residual pocket is retained. If the whole boundary is smooth, regular openness ensures exactly one local obstacle side; both sides occupied by either open region would contradict that region's regular openness. The restriction of U2 then solves the genuine smooth exterior problem with unchanged plane coefficient and outgoing field. Exterior uniqueness supplies the actual same-data enlargement.

If one selected V contains a tubular exterior collar of P subset Sigma, then the old interior collar, the common wall, and the new exterior collar form an open subset of K. Thus P is swallowed into the interior of the fill. If that fill were smooth, visible-component preservation would instead put all of Sigma on its boundary. This is a contradiction. The proof requires the explicit nonzero collar and does not replace it by mere contact of closure(V).

## Why a transverse exposed comparison supplies the collar

Transversality gives local coordinates with G1={a>0}, G2={b>0}. The positive quadrant is connected and meets E, hence is in E. Consequently the original D2 wall component through q is exposed. Its neighboring patch {b=0,a<0} lies strictly inside D1.

The normal derivative of the actual U2 cannot vanish on that entire open patch: zero Dirichlet and Neumann data permit a zero extension with no surface source; interior regularity and analytic continuation would force U2=0 in its connected physical exterior, contradicting its incident plane. Select a point where the derivative is nonzero and a compact smaller patch with a uniform positive modulus bound. The uniform expansion U2(s+t nu)=t h2(s)+O(t^2) supplies a connected zero-free collar strictly inside D1 intersect G2. This lies in Omega2 and in one B4 bounded GLOBAL component. The previous obstruction applies. Interchange indices for the other side.

This proof never asserts that h2 is nonzero at the transverse seam itself; indeed simultaneous seam criticality is compatible with the proof. The nonzero derivative is found on a nearby OPEN original-wall patch.

## Exact hostile geometry and code replay

The quartic geometry was checked separately. Its boundary criticality reduces to the stated polynomials q(s)=3s^2-8s-15 and r(s)=s^3-8s^2+16s-5. The identity 9r=(3s-16)q+61s-285 and q(285/61)=48780/3721>0 excludes any common root. The copied standard-library script reproduced these exact rational calculations and exited zero.

For each radial ray, the derivative of its defining quartic first decreases then increases. Starting at positive value 15, its negative interval is empty or single; each strict-positive point connects inward to the origin or outward to infinity. The specified negative axis stays strict positive and joins the origin to infinity. This proves connected individual exteriors, including possible double roots along exceptional rays. The entire r=2 sphere lies in the union but the origin lies in both exteriors, proving a trapped common-fluid pocket. Outer and inner intersection normal cosines are exactly 0 and -1/4. The outer seam is exposed and orthogonal; the inner seam lies in the bounded pocket and is not subject to an exposed-angle conclusion.

This example has no same-data assertion. It tests topology and critical geometry, not the physical inverse problem.

## Sources and scope

The compact difference of zero-extended actual fields includes all filled regions, not merely the selected V's. Its source is exactly h2 delta_boundaryD2 minus hA delta_boundaryA. Retained shared pieces cancel only with their own equal oriented traces. The full on-shell moment identity follows automatically by moving Helmholtz onto an entire test with a compact cutoff; no old-wall source is deleted.

First open arrow: exclude or exactly realize a complete actual original pair surviving these constraints, including the nested case and transverse configurations whose canonical fill is nonsmooth. The unfillable component is a conditional consequence of a hypothetical pair and is not itself a contradiction to that pair.

## Reproduction

Read the bound proof, B4 proof/foundations and phase033 carrying text. Re-run reviewer-owned A4_geometry_test.py in review_snapshot_0455 with the authorized installed interpreter; its stdout and generated geometry_output.json are preserved. No author artifact was modified by the reviewer, no verifier was called, and no installation or nested model session was used.
