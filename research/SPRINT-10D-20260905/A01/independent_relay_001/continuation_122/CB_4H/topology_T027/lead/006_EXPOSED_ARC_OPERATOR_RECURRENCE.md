# M006: operator-valued quadrant recurrence on an exposed angular ARC

AUTHOR derivation, 2026-10-07. Separate proposed scope improvement to M004/C2-009, not inherited acceptance. It does not create another physical design or end the batch.

## Exact equation and actual domain
Use precisely the Kelvin/parabolic coordinates and gauge derived in M004/C2-009, but only on (1-delta,1)^2 x J, where J is a nonempty open angular interval, and the whole product lies in the genuine unbounded common exterior. The two exposed half-faces a=1 and b=1 are genuine own zero walls, smooth to their common edge. No global rotational symmetry, full circle, Fourier projection, or angular endpoint condition is assumed.

The exact equation for the common actual field is
W_aa+W_bb+Q(a,b,partial_phi)W=0,
Q=(a^-2+b^-2)partial_phi^2+1/(4a^2)+1/(4b^2)+16 kappa^2/(a^2+b^2)^3.
It is an operator in phi whose transverse coefficients are constant in phi. In x=a-1,y=b-1 coordinates,
Q_0=2partial_phi^2+1/2+2kappa^2,
Q_xy(0)=24kappa^2 Id.
The angular second derivative has identically zero mixed transverse derivative because a^-2+b^-2 is additively separated.

## Complete finite-jet argument; no angular spectral assumption
Take a real nontrivial component of the original total field. Its own-wall finite boundary order is the exact C033 lemma. The smooth coefficient functions of its transverse Taylor jet along J cannot all vanish identically: that would make all full derivatives vanish at each edge point, since their phi derivatives would vanish too. Choose the least transverse degree n with a coefficient function not identically zero on a connected subinterval. Every lower coefficient and every phi derivative of a lower coefficient is identically zero on that interval. Two face zeros and the leading harmonic equation give n>=2 even and
P_n=A(phi) H_n(x,y), H_n=r^n sin(n theta), A not identically zero.
P_(n+1)=0,
P_(n+2)=-[Q_0 A]/[4(n+1)] r^2 H_n+B(phi)H_(n+2).
This retains the full angular derivative of A and the free next even amplitude B. No bound or finite support is imposed on either.

At transverse degree n+2 of the PDE,
Delta_perp P_(n+4)=-Q_0 P_(n+2)-Q_1 P_(n+1)-Q_2 P_n.
Q_1 P_(n+1) is zero for the established reason; Q_1 P_n entered P_(n+3) and is not being set to zero. That odd-degree piece does not enter the displayed degree. Multiply the angular-in-the-NORMAL-PLANE equation by sin((n+4)theta), integrate theta from0 to pi/2, and use the exact zero endpoint traces. All Q_0 P_(n+2) terms have normal angular frequencies n or n+2, even though their coefficients contain up to four phi derivatives. The pure x^2 and y^2 parts of Q_2 P_n have only frequencies n-2,n,n+2. They are orthogonal to sin((n+4)theta). The remaining mixed term gives
24 kappa^2 A(phi) I_n=0,
I_n=-n(n+4)/[12(n+1)(n+3)] !=0.
Consequently A vanishes identically, a contradiction. This is pointwise in phi and involves no integration in phi, no boundary terms at the ends of J, and no continuation through a solid.

## Consequence proposed for the packet
The same physical exclusion may hold for any genuine exposed angular ARC of the two exact inverted-parabolic half-faces, not only a full circle. Actual common-field equality on that product follows from equal far fields and its stated access. The original p and outgoingness ensure a real component is nontrivial; the local C033 finite-order lemma prevents a wholly flat jet. Geometry away from the arc is arbitrary, subject to the original smoothness/exterior assumptions. CB/SC remain unresolved.

This uses the OLD C074/C075 strategy of selecting the first nonidentically zero normal coefficient and retaining all tangential derivatives, and a specific newly computed later compatibility. It is not a new general formal-jet method. Exact nearest-prior scope is being recorded separately. C2-009's warning that its Fourier argument cannot cover a short arc remains true FOR THAT ARGUMENT and is preserved; this is a different direct operator-valued proof, not silent erasure.

