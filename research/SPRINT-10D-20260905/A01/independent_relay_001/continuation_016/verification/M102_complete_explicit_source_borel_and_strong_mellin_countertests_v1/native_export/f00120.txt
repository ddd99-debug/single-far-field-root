# A complete spectral endpoint theorem

STATUS: NEW AUTHOR CANDIDATE / NOT FRESH VERIFIED. No actual signed mismatch
or physical obstacle conclusion is proved. All statements concern the exact
spectral semigroup, not a replacement by dilation. Complete good-radius and
angular-interface author proofs accompany this packet unchanged.

Write S_l(w)=i^(-l)P_l(iw), P_l(1)=1, and define

 P_t S_l'=t^(l+1)S_l', l>=1, 0<t<1.

Let gamma>0, 0<p<1/2, and let G be a nonzero entire function with
log max(1,M_G(R))<=C(1+R^p). Put F(w)=exp(gamma w)G(w), and fix p<q<1-p.

T1. The following exact derivative/Beta representation holds for every
entire f, locally uniformly in w, including every low mode:

 P_t f(w)=t^2 f(tw)+t^2(1-t^2) sum_(j>=1)
   (-1)^j/[4^j j!(j-1)!] integral_0^1
   u^(3/2)[(1-u)(1-t^2u)]^(j-1) f^(2j)(tuw)du.          (1)

The infinite derivative sum and the integral are absolutely locally
uniformly convergent. In particular, for an absolute constant C_0,

 |P_t f(w)|<=C_0 t^2
    max_{0<=u<=1, |h|<=2}|f(tuw+h)|.                   (2)

The same definition agrees with the complete discrete spectral/Taylor
operator in the supplied interface proof on finite-exponential-type inputs.

T2. For every sufficiently large R there is a measurable set J_R contained
in [R,2R], of measure at least R/4, such that for every r in J_R,
G(tr)!=0 and

 P_t F(r)/(t^2 exp(gamma tr)G(tr))
   =1-gamma(1-t^2)/(4tr)
       +O(R^(p-2)log R+R^(-2)
                       +exp(-gamma R^q+K R^p log R)).   (3)

Constants and thresholds may depend on fixed G,gamma,p,q,t, never on R or
the chosen r. In particular the full relative error from the leading term
t^2 F(tr) is O(1/r); the remainder after the explicit first correction is
o(1/r). The exponential term in (3) decays faster than every inverse power.

A single J_R works for any fixed finite collection of t in (0,1).
There is also the following useful local uniform version: for fixed
t_0 in (0,1) and B>0 one may choose J_R so that (3), with uniform constants,
holds simultaneously for |t-t_0|<=B R^(q-1), t in (0,1).
This is not a common-good-radius assertion for all t in a fixed interval.

T3. Fix 0<alpha<1 and one finite T>0. Suppose an actual complete sequence
q_l, l>=1, has the exact representation

 q_l=alpha^(l+1)[c+integral_0^T exp(-ls)k(s)ds+epsilon_l],
 |epsilon_l|<=C_T exp(-Tl),                           (4)

where k is integrable on [0,T] and holomorphic near0. Finite initial values
are covered by (4), with an enlarged constant if necessary. Let
Q S_l'=q_l S_l'. On good radii for G(alpha w), if c!=0,

 QF(r)/(alpha^2 exp(gamma alpha r)G(alpha r)) -> c.     (5)

If c=0 and k(s)=kappa s^m+O(s^(m+1)) near0, with m>=0 and kappa!=0, then

 QF(r)/(alpha^2 exp(gamma alpha r)G(alpha r))
   = kappa m!/(gamma alpha r)^(m+1)
                    [1+O(R^(p-1)log R+R^(-1))].       (6)

The whole spectral remainder and the whole integral away from the endpoint
are retained and bounded in the proof. In either nonzero case QF, its even
part QF(w)+QF(-w), and its odd part QF(w)-QF(-w) have exponential type exactly
gamma alpha. In particular an unbounded even coefficient subsequence has
limsup (n! abs([w^n](QF(w)+QF(-w))))^(1/n)=gamma alpha.
There is no such lower assertion when c=0 and the germ k vanishes.

This last theorem acts on one actual F. The complete actual C_b-Q C_a also
has separate radiation factors and a signed sum. Neither its common-F
representation nor a nonzero combined endpoint amplitude follows here.
No pending verifier verdict, numerical fit or finite source truncation is
a premise of any theorem in this packet.
