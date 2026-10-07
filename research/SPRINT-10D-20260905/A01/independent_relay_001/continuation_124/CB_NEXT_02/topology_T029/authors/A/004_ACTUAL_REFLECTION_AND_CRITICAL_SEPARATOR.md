# A004: actual-source reflection constraint on a whole nonrotational wall

AUTHOR_RESEARCH; no acceptance or novelty assertion. This keeps A001's EXACT torus and actual U, and does not enlarge a radius as its mathematical input. It is a whole-surface topology calculation using two symmetries of this actual response. It supplies no favorable wall or full-phase correction.

## 1. Exact response symmetries, not changed illuminations

Use A001 coordinates (x,y,z)=(x.d,x.b,x.a), with a perpendicular to d. The torus is (sqrt(x^2+y^2)-3/k)^2+z^2<(1/k)^2 and p=exp(ikx). Define sigma_y(x,y,z)=(x,-y,z) and sigma_z(x,y,z)=(x,y,-z). Both transformations preserve A, its entire exterior, and the ORIGINAL p. Pulling U back by either reflection preserves its whole Dirichlet boundary and outgoing scattered field. Actual exterior uniqueness therefore gives U composed with sigma_y=U and U composed with sigma_z=U on G_A. This argument does NOT apply to arbitrary axial rotations or to x -> -x, which change p.

## 2. Statement: symmetry breaking requires a critical separator

Suppose B is a lawful bounded smooth CB material, cl(A) strictly inside B, and its entire connected boundary Sigma lies in true G_A and satisfies U=0. No size, star-shapedness, rotation, shell simplicity or graph assumption is imposed on B. Set

K={x in Sigma: grad U(x)=0}={x in Sigma: partial_nuB U(x)=0}.

If Sigma minus K is connected, then B is invariant under BOTH sigma_y and sigma_z. Equivalently, a B breaking either actual reflection requires that its actual critical normal-zero locus disconnect the WHOLE boundary. In particular, a finite set of critical points is insufficient for a reflection-breaking wall. This is a necessary condition on an already complete complex wall, not its construction and not general CB uniqueness.

The weaker regular-real-wall consequence also holds. If w=Re(eta U), for constant eta, or w=Re(p^(-1)U), has a complete compact connected regular zero surface Sigma enclosing A and bounding a lawful material, that material inherits both reflections. For the demodulated choice this weaker assertion uses regularity directly and does NOT treat w as a homogeneous Helmholtz solution.

## 3. Proof, including critical points

First K has no relatively open subset of Sigma. If U and its normal derivative vanished on a whole wall patch, extending the zero solution on the other side of that patch gives a local distributional Helmholtz solution with zero Cauchy jumps. Unique continuation gives U=0 in the actual connected exterior, contradicting p+s with s=O(1/|x|). Thus Sigma minus K is dense.

At a point of Sigma minus K choose a CONSTANT local phase making one real normal derivative nonzero. The real implicit function theorem describes the corresponding real zero set locally as a unique smooth hypersurface. Sigma is a hypersurface inside it, so coincides locally with an open piece of it; the other real component vanishes there too. Therefore Sigma minus K is open in the regular complex zero set Zreg={U=0, grad U!=0}. It is also closed relative to Zreg because Sigma is compact. If connected, Sigma minus K is one connected component of Zreg.

Fix one reflection sigma. The reflected wall sigma(Sigma) has the same properties; its regular part is another connected component of Zreg. If the regular parts meet, the components coincide and their closures give Sigma=sigma(Sigma), hence B=sigma(B).

If the regular parts do not meet, Sigma minus K is disjoint from sigma(Sigma). Any intersection point of the two walls would otherwise be a regular point of both, because criticality is a property of the same U at that point. Connectedness puts all of Sigma minus K on one side of sigma(Sigma). Density puts the entire Sigma in the closure of that side.

For completeness, the side argument uses the whole CB exterior: if Sigma is in closure(sigma(B)), any point of B outside closure(sigma(B)) could escape to infinity inside the connected open exterior of sigma(B), without crossing Sigma, contradicting that it started inside B. Thus B is contained in closure(sigma(B)). If instead Sigma avoids the interior of sigma(B), the connected open set sigma(B) cannot cross Sigma; it meets B because both contain A, so sigma(B) is contained in B. In either case the bounded smooth domains are nested. A reflection preserves volume. Proper nesting of two open smooth domains would give a positive-volume open difference, so equality of volumes forces B=sigma(B). This proves the statement.

For a regular real zero surface the same local-component and side argument applies to the regular real zero set. Its reflected components are regular, and no critical-locus density argument or second real Helmholtz equation is needed. Since both p and U are reflection invariant, so is the demodulated w.

## 4. Consequence for the SAME actual torus's construction variables

If a complete regular real wall can be constructed outside the rejected thin family, its entire geometry must already have these two reflection symmetries. In toroidal graph coordinates, when those coordinates actually apply, its height obeys h(-alpha,phi)=h(alpha,phi) and h(alpha,-phi)=h(alpha,phi). These conditions still permit infinitely many nonrotational modes. They do not force a rotational surface and do not reactivate the OLD high-m exclusion.

If a proposed complete COMPLEX wall breaks one of those symmetries, it must instead pass through a critical separator of the ACTUAL full U. A single isolated zero of a normal derivative, or a finite collection of them, cannot pay that geometry. This is the precise lost premise in trying to infer full wall symmetry from symmetry of the field: the regular part may disconnect along a critical locus.

## 5. First unsupported carrying step and cost

No characterization of the actual torus field's critical complex zero set in the exterior has been established. Analyticity only constrains its local structure; it does not exclude curves. No bound on the actual normal, no phase size, no high/low-mode truncation, and no C^{m,alpha} geometry correction estimate is supplied. The proof requires no division by the actual normal and no quantitative norm cost; its conclusion is purely a necessary geometric condition.

FIRST OPEN ARROW: obtain actual-source control of a complete nonrotational real wall (necessarily reflection invariant if regular), or of the critical separators required to break that symmetry, sufficient to constrain its entire remaining complex phase. A004 by itself closes neither option.

Dependencies: full original-p exterior uniqueness; ordinary local real implicit function theorem; Helmholtz unique continuation with zero Cauchy data; connectedness of the complete CB exterior; volume preservation of reflection. All fields are evaluated in their own G_A, which both reflections preserve. No external theorem is imported as a verdict and no numerical computation is used. Nearest-prior status remains UNKNOWN pending M/C comparison; this is not proposed as the stage's principal result.
