# Complete proof of the feedback statement

Dependencies and domain discipline. The outgoing smoothness, far-field expansion with differentiated remainder, uniqueness and existence for a fixed smooth obstacle are supplied in full Appendix F below. Only these outgoing foundations are used; its frequency-analytic conclusions are not needed. All subsequent estimates are derived here, for the actual outgoing solution, not a matrix or replacement scalar operator. No historical verdict is a premise. The original physical solution is the one for the prescribed coefficient-one plane. The primary Morawetz literature is contextual; no external theorem is used without the proof below.

## 1. The outgoing multiplier, including its infinity term

Write r=|x|, e_r=partial_r e. For a homogeneous Helmholtz field define the real vector

 Q=2 Re[(x dot grad(conjugate e)+conjugate e+ik r conjugate e) grad e]
       -x (|grad e|^2-k^2|e|^2).

Product differentiation and Delta e=-k^2 e give, in dimension three,

 div Q=|grad e|^2+k^2|e|^2-2k Im(conjugate e e_r)
      =|e_r-ik e|^2+|grad_tan^r e|^2 >=0.                         (3)

For clarity, the x dot grad term together with the last vector has divergence -|grad e|^2+3k^2|e|^2; the conjugate e term contributes 2|grad e|^2-2k^2|e|^2; and the ikr term contributes -2k Im(conjugate e e_r). Thus no volume term was dropped. The origin is in D, so r is smooth everywhere integrated.

On a sphere S_L,

 Q dot x/r = L|e_r-ik e|^2-L|grad_tan^r e|^2+2 Re(conjugate e e_r).

The genuine outgoing expansion from Appendix F is e=e^(ikr)F(omega)/r+O_C1(r^-2), with radial differentiated remainder of the corresponding order after removal of e^(ikr). In particular e_r-ik e=O(r^-2), grad_tan^r e=O(r^-2), and Re(conjugate e e_r)=O(r^-3). Integration over S_L is O(L^-1), tending to zero. This is where outgoing radiation is essential: the estimate is not applied to the total plane-plus-outgoing field.

Integrating (3) over B_L minus closure(D), whose inner outward normal is -nu, gives

 0<=integral_(B_L minus D) div Q=integral_S_L Q dot e_r-integral_Gamma Q dot nu.

Taking the limit (or first retaining the nonnegative left side) gives integral_Gamma Q dot nu<=0. No sign is attributed to a total-field plane flux at infinity.

## 2. Full Dirichlet-to-Neumann bound

Put a=x dot nu, x_T=x-a nu, h=partial_nu e, and g=e|Gamma. Decomposing grad e=h nu+grad_Gamma g yields exactly

 Q dot nu=a|h|^2-a|grad_Gamma g|^2+a k^2|g|^2
          +2 Re[(x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g)h].

Set H=(integral_Gamma a|h|^2)^(1/2), and

 B0=||a^(-1/2)[x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g]||_L2.

Since a>=a0, a<=R and |x_T|<=R, Cauchy--Schwarz, the preceding boundary inequality and the NONPOSITIVE term -integral a k^2|g|^2 give

 H^2<=R G1^2+2 B0 H,
 B0<=[R G1+(1+kR)q]/sqrt(a0).

The positive root of the first quadratic bounds H by B0+sqrt(B0^2+R G1^2), hence by 2B0+sqrt(R)G1. Dividing by sqrt(a0) proves (1) with exactly the stated C1,C0. All quantities are full boundary norms. No finite harmonic truncation or small frequency is used.

## 3. Exact feedback on every exterior target

Use Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), with (Delta_x+k^2)Phi_k=-delta_y. Green's second identity on a truncated exterior, followed by the outgoing limit (or the full harmonic expansion supplied in F), gives

 e(x)=integral_Gamma [g(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y)h(y)]dS_y,
 x in G.                                                         (4)

The sign uses nu from the obstacle into its exterior. For example, it is the negative of the outward normal of the truncated exterior at its inner boundary. The outer sphere limit in the outgoing Green identity vanishes. Smooth traces justify all integrals. For |x-y|>=delta,

 |Phi_k|<=1/(4pi delta),
 |partial_nu_y Phi_k|<=(k/delta+1/delta^2)/(4pi).

Cauchy--Schwarz in (4), followed by (1), proves (2). It controls the COMPLETE complex field, not an optical scalar or an eigenfunction moment.

Now V=p_d+s has exactly the same incoming part as U_D. Therefore e=U_D-V is a genuine outgoing homogeneous solution in the entire actual exterior G, with trace -V on the WHOLE Gamma. The assumptions of (A) apply directly. There is no need to identify an approximate source coefficient with a physical normal derivative. The target identity and lower/upper consequences in (B) are the triangle inequalities applied to this exact e.

For the source statements, test against a smooth compactly supported function phi. Integration by parts on G gives

 <(Delta+k^2)(1_G V),phi>
 =integral_Gamma [(partial_nu V)phi-(V|Gamma)partial_nu phi].

This is precisely (partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma). The same calculation for e has boundary trace -V, giving the second displayed source formula. Addition cancels the double-layer terms, not the actual normal layer. No sources at any interior ring belong to the exterior zero extension; those rings are inside D. The physical original solution retains its nonzero normal source. Formula (4) also makes explicit that an old-wall correction necessarily contributes at the target.

## 4. Uniform geometry for the selected moving construction family

The Legendre bounds used here can be checked without a black box. For mu=cos theta the identity

 P_l(mu)=(1/pi)integral_0^pi (cos theta+i sin theta cos phi)^l dphi

follows by expanding the integrand and its generating function (1-2mu t+t^2)^(-1/2). Its integrand has modulus at most one, so |P_l(mu)|<=1. The polynomial identity P'_(j+1)-P'_(j-1)=(2j+1)P_j, also obtained by differentiating that generating function, telescopes to |P'_l|<=l(l+1)/2. Consequently

 rmin<=r_a<=Rmax,
 |partial_theta log r_a|<=sum_(l=1)^4 (7/25)l(l+1)/2=28/5=M.

Let rho(omega)=r_a(omega dot e3). Its radial surface has

 x dot nu=rho/sqrt(1+|grad_S2 log rho|^2)>=astar,
 dS=rho^2 sqrt(1+|grad_S2 log rho|^2)domega.

Thus its radius and area are bounded by Rmax,Astar. At poles the same identities follow by smooth Cartesian surface charts, or by taking limits; there is no deleted axis. The exponential of a polynomial in omega dot e3 is real analytic on the WHOLE sphere. A positive smooth radial graph is an embedded smooth sphere bounding a one-sided open radial solid. Every exterior point connects radially to a containing sphere, giving connected exterior. The same applies to r_b. The pointwise gap is at least gamma>0; continuity on the compact sphere then gives strict compact containment of the inner solid. No assertion that the solid closures are disjoint is made.

To bound actual Euclidean distance rather than just radial gap, let x=r_b(theta)theta be on Sigma_b, y=r_a(omega)omega on Gamma_a, and s=|x-y|. For positive-radius vectors with lengths at least rmin,

 |theta-omega|<=2s/rmin,
 dist_S2(theta,omega)<= (pi/2)|theta-omega|.

The first follows by adding/subtracting y/|x| and using the reverse triangle inequality (or using the smaller radius); the second follows from geodesic distance=2arcsin(chord/2)<=pi chord/2. Moreover |grad_S2 rho|<=Rmax M. Therefore

 gamma<=r_b(theta)-r_a(theta)
 <=||x|-|y||+|r_a(omega)-r_a(theta)|
 <=s+(pi Rmax M/rmin)s.

Taking the infimum proves distance(Sigma_b,Gamma_a)>=deltastar. Replacing the true geometric constants in (1)--(2) by these upper/lower bounds can only enlarge their right sides. This proves (C), with no implicit moving-domain resolvent assumption.

## 5. Downstream use and precise stopping boundary

This proof supplies an explicit actual-response correction estimate for the chosen construction family. It is a priori and does not require the MFS to converge; it can be applied to ANY exact outgoing trial field for which the whole trace norms are bounded rigorously. It does not estimate the inverse of the coupled real-wall map R(a,b), and it cannot turn a small residual into an attained zero.

The executed searches in this phase are not carrying mathematical premises. They found positive order-one target defects, and independent source refits reduced old-wall sample errors without producing a near-root. Their finite norms are not the complete q,G1 required here; their ring quadrature and floating arithmetic also require certification before theorem application. Accordingly the theorem does NOT label any displayed numerical trial as a verified actual zero wall or even certify its actual Dirichlet target trace. The first unproved physical implication remains a useful controlled near-root of the exact full trace map, followed by a justified whole-wall correction. No general uniqueness reduction or original counterpair has been supplied.

Reproduction: the proof above is an all-mode analytic argument; the full fixed-domain foundation is appended deterministically from the read F source. The numerical scripts/outputs are explicitly outside its hypotheses and conclusions. There is no executable mathematical certificate, formalization, hidden bridge axiom or final original-problem audit in this candidate.
