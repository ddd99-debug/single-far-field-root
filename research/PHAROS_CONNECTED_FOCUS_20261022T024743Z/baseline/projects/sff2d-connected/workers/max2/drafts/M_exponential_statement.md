Fix k>0 and alpha in R, and write d=(cos alpha,sin alpha), lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha). An admissible planar obstacle is a nonempty bounded connected open set with a connected complete C-infinity embedded one-sided boundary and connected complete exterior. Let D,D_+ be a hypothetical admissible pair with closure(D) contained in D_+ and identical complete complex far fields for the same coefficient-one incident wave exp(ik d.x). For j=D,D_+, its actual total field U_j=exp(ik d.x)+s_j solves (Delta_x+k^2)U_j=0 in its exterior, vanishes on its complete boundary, and s_j satisfies the outgoing two-dimensional Sommerfeld condition; the far field means lim_(r->infinity) sqrt(r)exp(-ikr)s_j(r theta), theta in S^1. Identify R^2 with C, put Gamma=boundary(D), G=C\closure(D), G^*={conjugate(z):z in G}, and let q=partial_(nu_D)U_D on Gamma, where nu_D points from D into G. In particular q is the fixed actual smooth density, not a freely chosen density. All source integrals below are over the COMPLETE Gamma with arclength ds.

Choose a0 in D and 0<rho<dist(a0,Gamma). For a in Gamma and independent variables (z,w) in G times G^*, set
 t_a=(z-a)(w-conjugate(a)),
 p(z,w)=exp(lambda z+eta w),
 J(t)=sum_(j>=0)(-k^2 t/4)^j/(j!)^2,
 h_j=sum_(l=1)^j 1/l,
 E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
      -(1/(2pi))sum_(j>=1)(-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
 E^c(t)=E(t)-iJ(t)/2,
where gamma_E is Euler's constant. Let l_a(z) be the single-valued holomorphic logarithm of (z-a)/(z-a0) on G normalized to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). These logarithms exist for the exterior of the Jordan curve Gamma.

Define on G times G^*
 H=-int_Gamma J(t_a)q(a) ds,
 H^c=-int_Gamma J(t_a)conjugate(q(a)) ds,
 V=p-int_Gamma E(t_a)q(a) ds
       +(1/(4pi))int_Gamma J(t_a)[l_a(z)+l_a^*(w)]q(a) ds,
 V^c=p^(-1)-int_Gamma E^c(t_a)conjugate(q(a)) ds
       +(1/(4pi))int_Gamma J(t_a)[l_a(z)+l_a^*(w)]conjugate(q(a)) ds.

Assume the following analytic source interface is supplied. C is the reduced irreducible curve component of VH^c-V^cH=0 selected by a physical outer-wall germ on which H is nonzero, and n:S->C is its connected normalization. Write z,w also for the coordinate functions on S. The quotient R=4pi(V composed with n)/(H composed with n) extends holomorphically to S, equals log|z-a0|^2 on the selected physical germ, and satisfies
 exp R=(z-a0)(w-conjugate(a0)),
 p=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
 p^(-1)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]
                       conjugate(q(a)) ds.                         (S)
Thus every logarithm R used below is this canonical logarithm on this same S. In particular Q=1+R-2log rho has Re Q>1. Powers Q^epsilon use the principal logarithm on the right half-plane, without replacing R by a principal logarithm of the coordinate product.

Let Delta={zeta in C:|zeta|<1}, fix a physical basepoint s0 in S, and let pi:Delta->S be the original universal cover with pi(0)=s0. Set Z=z composed with pi, W=w composed with pi, and Rcal=R composed with pi. Assume that the finite angular limits of (Z,W,Rcal) exist outside one set of normalized angular measure zero in S^1. Write m=dtheta/(2pi), define the endpoint map beta_0(xi)=(Z_b(xi),W_b(xi),R_b(xi)) there, and define its probability measure mu=(beta_0)_*m on C^3 (arbitrary definitions on the null set have no effect). Let
 Mixed_z={ (b,c,r) in C^3:b in Gamma,c in G^* },
 Mixed_w={ (b,c,r) in C^3:b in G,c in conjugate(Gamma) },
each restricted to the actual arriving triples.

Then there exists A>=1, depending only on k,alpha,Gamma,q,a0,rho, with the following conclusions. For B>=1 define
 a_B=A sqrt(1+B), b_B=A(1+B),
 tau_B=1/[16(a_B+1)], epsilon_B=8 tau_B^2,
 c_B=tau_B/sqrt(2), c_eta=max(1,|eta|^(-1/2)), gamma_B=c_B/c_eta,
 C_tau(F)=sum_(n>=0) tau^(2n)(-iF)^n/(2n)!
                +sum_(n>=0) tau^(2n)(iF)^n/(2n)!.
Equivalently C_tau(F)=cosh(tau sqrt(-iF))+cosh(tau sqrt(iF)), interpreted by its entire series, so no square-root branch is chosen. Define the real harmonic function on all of S
 H_B(s)=exp(c_B)[4 Re C_(tau_B)(eta w(s))
                   +18 exp(1+epsilon_B b_B) Re Q(s)^(epsilon_B)]
and the positive numerical bound
 M_B(s)=exp(c_B)[8 exp(tau_B sqrt(|eta w(s)|))
                   +18 exp(1+epsilon_B b_B)|Q(s)|^(epsilon_B)].

(1) On {|z|<=B} in S, H_B>=exp(gamma_B sqrt(1+|w|))>0. Positivity outside that region is not asserted. For every holomorphic map j:Delta->S for which |z composed with j|<=B on the WHOLE disk,
 sup_(0<r<1) int_(S^1) exp(gamma_B sqrt(1+|w(j(r xi))|)) dm(xi)
       <=H_B(j(0))<=M_B(j(0)).                                      (L)
If the full finite angular endpoint triple beta_j=(z_b^j,w_b^j,R_b^j) exists m-almost everywhere, its measure nu_j=(beta_j)_*m obeys the corresponding endpoint bound. This measure is not identified with any restriction of mu.

(2) Put z0=Z(0), w0=W(0), Q0=Q(s0), v0=log(|z0-a0|/rho)>0, and define
 c_*=[16 sqrt(2)c_eta(A+1)]^(-1),
 K_*=exp(1/(16sqrt(2)))
           [8 exp(sqrt(|eta w0|)/16)+18 exp(33/32)|Q0|^(1/32)].
For every real B>max(1,|z0|,|a0|+rho) and T>=0, the ORIGINAL measure satisfies
 mu{(b,c,r):|c|>T}
 <=K_*exp[-c_*sqrt((1+T)/(1+B))]
                  +v0/log((B-|a0|)/rho).                            (O)

There is a more precise version with a specified joint-exit remainder. If Z is nonconstant, take such a B outside the countable set of moduli |Z(zeta)| at critical points Z'(zeta)=0. Choose any increasing sequence r_n->1 such that the circle |zeta|=r_n is transverse to the level |Z|=B. For each n, let Omega_(B,r_n) be the component containing 0 of {|zeta|<r_n,|Z(zeta)|<B}, let omega_(B,r_n) be its harmonic probability measure from 0, and let A_(B,r_n) be its artificial boundary portion |Z|=B (corner points can be allocated either way). Let u_(r_n,T) be the Poisson extension to {|zeta|<r_n} of the function 1_{|W(r_n xi)|>T} on its entire circle. Define
 E_(B,r_n)(T)=int_(A_(B,r_n)) u_(r_n,T) d omega_(B,r_n),
 E_B(T)=liminf_(n->infinity) E_(B,r_n)(T).
Then
 0<=E_B(T)<=v0/log((B-|a0|)/rho),
 mu{|c|>T}<=H_B(s0) exp(-gamma_B sqrt(1+T))+E_B(T).                  (J)
If Z is constant, set Omega_(B,r)=r Delta, A_(B,r)=empty, and E_B(T)=0; (J) holds. No limiting equality of artificial measures is claimed. If, for one permissible fixed B, the additional estimate E_B(T)=O(T^(-beta)) as T->infinity holds with beta>1/2, the original half-moment int sqrt(1+|c|)dmu is finite. Such a decay estimate is not a conclusion of this theorem.

(3) Suppose E_1,E_2,... are disjoint measurable subsets covering Mixed_z up to a mu-null set. For each index j with m_j=mu(E_j)>0, let j_j:Delta->S be a whole parameter disk with |z composed with j_j|<=B_j for some B_j>=1, and with a finite angular endpoint triple almost everywhere. Put nu_j=(beta_(j_j))_*m. Suppose that mu restricted to E_j is absolutely continuous with respect to nu_j, on the SAME measurable space C^3 with the SAME endpoint coordinates including the actual R-coordinate. Let
 f_j=d(mu|_(E_j)/m_j)/dnu_j,
 D_j=int f_j log f_j dnu_j in [0,infinity],
with 0 log 0=0. Then the extended nonnegative integrals obey
 int_(Mixed_z) sqrt(1+|c|) dmu(b,c,r)
 <=sum_(j:m_j>0) [m_j/gamma_(B_j)]
              [D_j+log M_(B_j)(j_j(0))].                            (E)
Consequently finiteness of the displayed weighted entropy sum suffices for the original Mixed_z half-moment. The absolute continuity and this summability are additional assumptions. They are not consequences asserted here.

Every conclusion (1)-(3) has a reflected version with z and w exchanged, lambda in place of eta, Gamma replaced in the controlled-coordinate condition by conjugate(Gamma), and log(|W-conjugate(a0)|/rho) in the escape comparison. In particular the reflected (E) controls Mixed_w. The same A can be enlarged once to handle both orientations; |lambda|=|eta|, while the basepoint bounds are evaluated with the exchanged coordinates.

(4) If the ADDITIONAL interior joint-growth condition
 min(1+|z(s)|,1+|w(s)|)<=B0 for all s in S                          (G)
holds for some finite B0>=1, then there are c,C>0, depending only on the fixed source data, B0 and s0, such that
 sup_(0<r<1) int_(S^1)
     exp[c sqrt(1+|Z(r xi)|+|W(r xi)|)] dm(xi)<=C.                    (I)
The same bound holds under the original endpoint law mu. Hence both original Mixed half-moments are finite under (G).

The analytic interface (S) and finite original endpoint map were explicit hypotheses; no new existence theorem for this interface is asserted. The conclusions do not establish (G), the weighted entropy summability in (E), or integrable decay of E_B. In particular they do not establish the unconditional original-measure half-moment or fixed-single-plane-wave uniqueness.
