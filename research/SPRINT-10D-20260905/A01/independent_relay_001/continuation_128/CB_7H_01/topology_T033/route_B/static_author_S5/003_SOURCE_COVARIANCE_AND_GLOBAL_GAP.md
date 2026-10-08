# 003. Test the remaining global source implication

## The fixed source supplies an exact covariance, not a chirality rule

Let R be an orthogonal reflection through a plane containing d, so R d=d and det R=-1. For any admissible material D, set D'=R D. Direct substitution into the equation, the boundary condition, and the outgoing expansion shows

    U_(D')^p(x)=U_D^p(R x),
    q_(D')^p(R y)=q_D^p(y).

Here p(Rx)=p(x), with the SAME coefficient one and the SAME k,d. The Laplacian and distance from the origin are invariant. Outgoing remains outgoing; there is no complex conjugation. Uniqueness of the exterior Dirichlet problem identifies this transformed solution with the actual physical field.

The same operation maps a hypothetical nested toroidal equal-data pair to a hypothetical pair of that same permitted class: nesting, positive thickness, the product shell, connectedness of materials/boundaries/own exteriors, and equality of full complex far fields are preserved. Knotted tori may become their mirrors, which are allowed. No symmetry of the original pair is assumed.

Orient each boundary by its outward normal and the ambient orientation. If (e1,e2,n) is positive at y, then (R e1,R e2,R n) is negative at Ry. Consequently, at any transverse zero of q, its local index as a complex-valued function on the oriented boundary changes sign under R. This is an exact statement about the actual source, not a freely chosen load.

A proposed source rule assigning one universal sign to all such indices would therefore entail that there are no transverse zeros at all. The covariance does not itself prove or disprove that absence, because no actual physical transverse zero has been constructed here. It does show that an unproved one-sign assertion cannot be justified merely by the propagation direction of a scalar plane wave. The local PDE countermodels in 002 permit both signs; their failure of global realization is explicitly retained.

## Do not replace reflection by conjugation

Complex conjugation changes exp(ikr)/r into exp(-ikr)/r. Therefore conjugating an actual outgoing scattered field normally gives an incoming field. Neither conjugation alone nor conjugation combined with x -> -x supplies a second admissible original-p outgoing solution. A sign argument using that substitution has changed the physical problem. The above reflection uses no conjugation and does preserve the problem, but it compares different geometries unless a symmetry is independently present.

## Zero-free branch: exact extent of the torus reduction

Now add, only for this paragraph, that u has no zeros in Omega and that both actual normals are everywhere nonzero. In the product shell, collar representatives of the two generators can be joined through Omega. Their winding integers therefore agree on the two walls, with the material-normal sign at the inner wall changing only a constant phase. The same integer pair gives the phase class of u on Omega. M8 says this pair cannot be (0,0).

The exterior need not be zero-free. To force the longitude integer to zero using a surface in G_B, one must control zeros on that actual surface. More precisely: if an oriented compact surface S in G_B has boundary the outer collar longitude and U_B has only finitely many transverse zeros on S, none on its boundary, then

    wind(U_B|partial S)=sum_(z in S, U_B(z)=0) index_z(U_B|S).

Proof: remove small disks around those zeros. The form Im(dU_B/U_B) is closed on the remainder. Stokes gives the stated equality, and the local invertible derivative gives the index on each deleted circle. If the zeros are not of this type, that finite sum is not asserted. If S is zero-free, it gives winding zero. The existence of a preferred-longitude spanning surface in a knot exterior is a topological fact; its being zero-free is an additional field constraint.

Even a zero-free WHOLE exterior would not make its fundamental meridian contractible. The exterior of a solid torus (possibly knotted) has a meridional first-homology generator. The far region outside a ball contains no representative of a nontrivial class from this generator: every loop in that far region is null-homotopic there. Thus the original-p lift at infinity does not set the meridional integer to zero.

These are domain checks and standard winding relations, not a claimed new physical obstruction. No unknown field is evaluated in B solid: S is in G_B; the two collar sides use U_A in its own G_A; inner-wall comparisons remain on the fluid side of A.

## General branch: why two integers are insufficient

Without the added zero-free assumptions, u/|u| is defined on each component Y of Omega\{u=0}. Its periods belong to H_1(Y), not automatically H_1(Omega). Section 002 explicitly exhibits how local puncture periods arise if an actual normal has a transverse zero. Interior vortex loops or nongeneric zero sets are also not excluded. Matching two torus integers, or showing they vanish, would therefore leave these periods unpaid.

## Researched mechanism boundary

The exact original-p equation is the full exterior scattering problem together with the entire two-wall Cauchy matching in OBJECT_AND_SOURCE.md. Its first nonautomatic substitution in this route is:

    the actual source and complete two-wall matching
       => every M8 phase period in each nonzero shell component vanishes.

The continuation calculation transports periods instead of removing them. The normal-zero calculation shows how a period can cross a complete wall, conditionally on actual Cauchy data. Reflection does not impose a universal vortex sign. Infinity controls only its own zero-free region. No derivation obtained the displayed implication, and no complete physical realization was obtained to disprove it.

This is a concrete stopped arrow after a static attack on the actual field, not a claim of impossibility and not a new exclusion theorem. The next needed input is a source-sensitive restriction on the actual normal/zero set that closes this arrow for the full shell object, including normal-zero and interior-vortex cases. No alternate radii, finite-mode replacement, free source, or changed incident wave is proposed as a substitute.
