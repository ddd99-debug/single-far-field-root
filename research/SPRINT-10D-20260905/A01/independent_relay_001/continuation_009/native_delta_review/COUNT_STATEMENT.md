# Exact scoped statement: the three-dimensional component count

Fix k>0 and d in S^2. Let F be the family of all bounded open obstacles
D in R^3 with compact one-sided C-infinity boundary and connected
exterior G_D=R^3 minus closure(D), having the same full complex far
field as a fixed admissible D_0 for the SAME coefficient-one plane
wave exp(ikx.d). For each D let U_D be its physical sound-soft total
field with zero trace on its whole boundary and outgoing scattered
part. Neither D nor its boundary is required connected.

By the complete retained complex-envelope proof, there are common
R>0 and L>R such that every closure(D) is contained in B_R and every
U_D is nonzero for |x|>=R. Fix any such R,L and define

    M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2},
    J_3=floor(M/3).

Then:

1. For every D in F, there are at most J_3 bounded connected
   components of {x in G_D:U_D(x)!=0}.
2. For every fixed D in F, there are at most 2^J_3 different
   unbounded common exteriors E(D,H), H in F; equivalently at
   most that many filled unions R^3 minus closure(E(D,H)).
3. At most 2^J_3 members H of F contain a given D in F.
   Every inclusion chain in F has at most J_3+1 members.
4. There exist D_1,...,D_s in F, with s<=2^J_3-1, such that
   the filled union of D_0,D_1,...,D_s contains every member
   of F. This envelope is bounded regular open, has connected
   exterior, and the common exterior physical field has continuous
   zero trace on its whole boundary. The envelope is not asserted
   smooth or admissible.

For each bounded complex nonzero component Omega, the proof gives
lambda_1(Omega)<k^2 and lambda_3(Omega)<=k^2 for the variational
H10 spectrum on the possibly irregular Omega. The strict first
inequality uses independence of Re U_D and Im U_D. Adjoining the
positive first eigenfunction gives three independent zero-extended
directions with all Rayleigh quotients <=k^2; the cube sine spectrum
then proves the improved count.

The complete proof is THREE_DIMENSION_COUNT.md. Its complete
retained dependency is
continuation_005/complex_envelope_refinement/PROOF.md,
which supplies the physical localization, amplitude cutoffs,
cross-energy identity, and exact exterior encoding, not a verdict.
The new first-eigenfunction argument is supplied in full.

This strengthens the previous count floor(M/2). It does not prove
unrestricted singleton uniqueness or finiteness of the entire F,
and introduces no boundary-component, symmetry or pairwise
common-exterior-connectivity restriction. The formal zero-index
condition M<=2 has no new small interval for the symmetric cube,
whose low counts jump 0,1,4,... . No original-target completion
or numerical certificate is claimed.

