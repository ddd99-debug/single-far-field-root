# Complex components sharpen the finite-envelope bounds

Contract A_INDEPENDENT_RELAY_V1_20260908; device A; configured Astra/ultra.
Complete author candidate. No native verifier was called by this packet.
The unrestricted original uniqueness problem remains unresolved.

Fix k>0 and d in S2. An admissible obstacle is a bounded open set D in
R3 with compact one-sided C-infinity boundary and connected exterior
G_D=R3 minus closure D. Neither the obstacle nor its boundary is required
to be connected. Let

    U_D(x)=exp(ik d.x)+u_D^s(x)

be its sound-soft total field: (Delta+k^2)U_D=0 in G_D, the entire
boundary has zero Dirichlet trace, and u_D^s is outgoing. All incident
waves have exactly coefficient one. Fix an admissible D0, and let F be
all admissible obstacles with the same full complex far field as D0,
using the same normalization and the same fixed k,d.

There exist R>0 and L>R, depending only on D0 and its physical field,
such that every H in F satisfies closure H subset B_R. Define

    M = #{n in {1,2,...}^3 : pi^2 |n|^2/(4L^2) <= k^2},
    J = floor(M/2).

The following hold throughout the original obstacle class.

1. For each fixed D in F, the open set {x in G_D : U_D(x) != 0}
   has exactly one unbounded connected component and at most J bounded
   connected components. Every bounded component lies in B_R. For each
   bounded component Omega, the two real zero extensions

       1_Omega Re U_D,  1_Omega Im U_D

   belong to H_0^1((-L,L)^3) and are real-linearly independent. Their
   entire real span, over all bounded components, has Dirichlet energy
   equal to k squared times its L2 norm squared.

2. For each fixed D in F, at most 2^J distinct sets occur as

       E(D,H) = the unbounded component of G_D intersect G_H,
       H in F.

   Equivalently, at most 2^J distinct filled unions
   R3 minus closure E(D,H) occur. No connectedness of the whole common
   exterior G_D intersect G_H is assumed.

3. For each fixed D in F, at most 2^J members H of F contain D.
   Every subfamily of F totally ordered by inclusion has at most J+1
   members.

4. There are actual members D0,D1,...,Ds in F, with s<=2^J-1, such
   that, if E* is the unbounded component of the intersection of their
   exteriors and

       K = R3 minus closure E*,

   then every member H of F is contained in K. K is bounded and regular
   open, its exterior is E*, and the common field on E* retains the same
   coefficient-one incident plane wave and outgoing far field. That
   field extends continuously by zero to the entire boundary of K.

No smoothness or Lipschitz regularity of K is asserted. K is not asserted
to be an admissible obstacle. These conclusions do not assert that F
is finite or a singleton in general, and do not give a distinct physical
equal-data pair. Under the additional explicit condition M<=1, the
conclusions do imply that F is a singleton; no such condition is imposed
on the original unrestricted problem.
