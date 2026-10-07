# M006: uniform phase-weight test for the same full source family

This is a lead AUTHOR derivation, not an independent review. It develops A013 on the same actual sphere response and adds a compact-parameter check which was absent from its fixed-c statement. No pair or geometric range gain is asserted.

Fix k,R>0, unit d, and nonzero real a perpendicular to d. Write U for the complete actual original-plane field of the sphere R, continued only as the explicit auxiliary analytic field on x!=0. Define
W_(eps,w)=(1+w)U(x+eps a)/2+(1-w)U(x-eps a)/2.
All coefficients of the complete outgoing fields remain. The incident is exactly p for every complex w. For eps!=0 its full farfield satisfies
f_(eps,w)(omega)=[cos tau+i w sin tau]f(omega), tau=k eps a.omega.
Axial symmetry of the actual sphere gives |f| invariant under reflection reversing a.omega. Thus
||f_(eps,w)||^2-||f||^2=(|w|^2-1)J_eps,
J_eps=int sin^2(tau)|f|^2>0.
The forward amplitude is unchanged. The optical identity therefore forces |w|=1 for any same-plane sound-soft realization. This optical part is OLD/reuse, not the new missing mechanism. The positivity uses the full nonzero smooth farfield on an open patch, never a finite-mode norm.

The remaining compact circle includes weights approaching translations arbitrarily fast. Put w=e^(i phi). Choose a fixed nu with a_n=a.nu!=0 and q=partial_r U(R nu)!=0. Such a point exists because the complete normal is not identically zero, is analytic on the sphere, and the great circle a.nu=0 has empty interior. Let alpha=arg q and
F(eps,phi,r)=Re(e^(-i alpha) W_(eps,e^(i phi))(r nu)).
At eps=0 it is independent of phi, vanishes at r=R, and F_r=|q|. A small fixed radial interval and parameter interval make F_r>=|q|/2 and opposite endpoint signs, uniformly on the compact phi-circle. Hence there is a unique smooth real root r(eps,phi), periodic in phi; differentiation of F=0 gives its derivatives, without an infinite-dimensional analytic-section assumption.

Define g(eps,phi)=Im(e^(-i alpha)W_(eps,e^(i phi))(r(eps,phi)nu)). Then
r_eps(0,phi)=-a_n cos phi,
g_eps(0,phi)=|q| a_n sin phi.
At phi=0,pi the field is one of the two translations. Their exact ray roots are
r_+(eps)=-eps a_n+sqrt(R^2-eps^2(|a|^2-a_n^2)),
r_-(eps)=+eps a_n+sqrt(R^2-eps^2(|a|^2-a_n^2)).
They are in the uniform rectangle after shrinking eps. Uniqueness makes them r(eps,0),r(eps,pi), so g(eps,0)=g(eps,pi)=0 EXACTLY, for both signs of eps.

Uniform factorization is lawful, not a fixed-phi asymptotic. First g=eps g1 with
g1(eps,phi)=int_0^1 g_eps(s eps,phi)ds.
This is smooth and vanishes at phi=0,pi for every eps. Divide g1 by sin phi away from those points. The quotient has removable smooth singularities at them: locally divide by phi (or phi-pi) using the integral of the phi derivative, and divide by the smooth nonzero quotient sin phi/phi. The periodic charts agree. Therefore
g(eps,phi)=eps sin phi H(eps,phi), H(0,phi)=|q| a_n
on the whole compact circle. In particular H is uniformly bounded away from zero for all sufficiently small |eps|. Equivalently this follows from uniform C2 parameter bounds and the mean value estimate near the two zeros. No inverse sin phi estimate is used without its matching numerator zero.

Every complex zero on the ray must be the unique real root. Consequently for 0<|eps|<eps0 and ANY w on the unit circle except +/-1 there is no complex zero on that ray in the fixed annulus. This includes w=w(eps) tending to +/-1 at any rate. A bounded open E containing0 with its whole boundary in the annulus must have a first exit on this ray, contradiction. This is a failure of that full correlated source generator to produce even a nearby complete first wall, not a theorem about arbitrary actual obstacle pairs or distant walls.

For w=+/-1 the translated sphere gives a lawful one-wall material; no new second return is created. Combining optical and uniform ray tests classifies ALL complex coefficients of this specified two-translate family for sufficiently small nonzero separation and a fixed thin annulus: only pure translations can have an enclosing whole zero wall there. Candidate source locations +/-eps a lie in the ball R-delta after shrinking eps; the first-exit geometry encloses that ball. If desired a smooth exact cutoff source can be supported strictly inside it. Only the explicit auxiliary U is evaluated inside the original sphere, not an unproved physical continuation.

First constructive arrow still open: a nontranslation full source/real-wall correction outside this generator, producing a lawful first wall and then a distinct complete return. Source conservation is necessary and was paid here, but it does not supply that arrow. Nearest comparison is A013 plus OLD C089 AppendixA2/A3 optical averaging/derivatives; worldwide or whole-corpus novelty remains UNKNOWN.

