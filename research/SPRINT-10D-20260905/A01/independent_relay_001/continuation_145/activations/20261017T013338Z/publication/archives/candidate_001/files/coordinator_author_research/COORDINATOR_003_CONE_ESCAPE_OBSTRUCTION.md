# Coordinator 003: a concrete obstruction to the same-cone second-intersection proposal

AUTHOR_RESEARCH, exact geometric calculation, no independent verification. This is not a T_QN conclusion and does not cover the perturbed apex Y_c without a new calculation.

Take the UNPERTURBED escape apex Y=(z,b,ib), b>0 and z^4+z^2=1+2b^4, in the adapted orthonormal coordinates. Write the real Wick cone

C_Y={ (x,s,iT): 0<=T<=b, (x-z)^2+(s-b)^2 <= (b-T)^2 }.

Then every point of Q intersect C_Y other than Y has x<z. In particular no second intersection in this SAME cone can advance the original escape coordinate z. This is more than the sign of the highest ray coefficient; it controls the entire cone exactly.

Proof. The cone inequality implies s>=T>=0 and s+T<=2b. The identity

(s^4-6s^2 T^2+T^4)/2
 = -(s+T)^4/8
   +(s-T)^2[6(s+T)^2-(s-T)^2]/8

gives

P_M(x,s,T)
 = (x^4+x^2-z^4-z^2)
   +(s^2-T^2)
   +[2b^4-(s+T)^4/8]
   +(s-T)^2[6(s+T)^2-(s-T)^2]/8.

All four terms are nonnegative when x>=z. The bracket in the last term is nonnegative because 0<=s-T<=s+T. Equality of their sum forces x=z (z>0), s=T, and s+T=2b, hence s=T=b: the apex. If s=T=0 the third term is strictly positive, so no division-at-zero issue is hidden. This proves the claim. No field, continuation or root label is used.

Scope and implications:
- It excludes the specific plan of finding a forward-z common zero point inside one canonical closed past cone.
- It does not exclude a path which first decreases x, leaves the cone, changes source charts, or reaches another component with fully paid continuation.
- It does not by itself prohibit a useful same-branch route.
- C144002's actual all-transverse apex may be perturbed off this canonical Wick slice. No uniform extension to those apices is asserted.
- It does not prove that the actual continued field is singular at any point.
- The different old C143/C144 local-cone results remain unchanged.

This is a route test supplied to the running author, not a substitute main theorem or a reason to end all research.

