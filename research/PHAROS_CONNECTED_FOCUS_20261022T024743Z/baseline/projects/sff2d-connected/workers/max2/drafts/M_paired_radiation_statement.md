Let k>0 and alpha be real, and put d=(cos alpha,sin alpha). Identify R^2 with C. Let D be a nonempty bounded connected open subset of R^2 with connected complete C-infinity embedded one-sided boundary Gamma and connected exterior G=R^2\closure(D). Let U(x)=exp(ik d.x)+s(x) be its actual sound-soft total field: (Delta+k^2)U=0 in G, U=0 on the complete Gamma, and s satisfies the outgoing two-dimensional Sommerfeld condition. Set q=partial_nu U on Gamma, where nu points from D into G. The smooth complex density q is fixed throughout, and every integral below is over the COMPLETE Gamma with positive arclength ds. No density or incident coefficient is varied. Fix a0 in D. Write G^*={conjugate(z):z in G}, lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and p(z,w)=exp(lambda z+eta w) for independent variables z,w.

Write H_0^(1) and H_0^(2) for the outgoing and incoming Hankel functions. Let K be any nonempty compact subset of C\{0} and 0<delta<pi/2. For h in K and r satisfying |arg r|<=pi/2-delta and sufficiently large |r|, use the principal Log r and put

  z=a0+r h,  w=conjugate(a0)+r/h,
  b=a-a0,  b_h(a)=(b/h+conjugate(b)h)/2,
  xi_a(r,h)=r exp{[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2}.

The two logarithms tending to zero are given by their convergent power series. Thus xi_a^2=(z-a)(w-conjugate(a)), xi_a/r tends uniformly to 1, and the Hankel branches and xi_a^(-1/2) are determined by continuation from the positive r axis with Log xi_a=Log r+[Log(1-b/(rh))+Log(1-conjugate(b)h/r)]/2. Define, for every integer n,

  P_n(r,h)=(i/4) int_Gamma [(1-n)H_0^(1)(k xi_a)-n H_0^(2)(k xi_a)]q(a) ds,
  M_n(r,h)=(-i/4) int_Gamma [n H_0^(1)(k xi_a)+(n+1)H_0^(2)(k xi_a)]conjugate(q(a)) ds.

Define holomorphic functions on C\{0} by

  A(h)=int_Gamma exp(-ik b_h(a))q(a) ds,
  B(h)=int_Gamma exp(+ik b_h(a))q(a) ds,
  C(h)=int_Gamma exp(-ik b_h(a))conjugate(q(a)) ds,
  Dhat(h)=int_Gamma exp(+ik b_h(a))conjugate(q(a)) ds,

and put tau=kr-pi/4.

The following paired-source diagnostic holds.

(1) There are constants R0,C0>0, depending on the fixed physical data, K and delta but NOT on n, such that for all h in K, all r in the stated sector with |r|>=R0, and all n in Z,

  P_n M_n = [n(1-n)exp(2i tau)A C+(1-n^2)A Dhat-n^2 B C
               -n(n+1)exp(-2i tau)B Dhat]/(8pi k r)+E_n(r,h),

  |E_n(r,h)|<=C0(1+|n|)^2 exp(2k|Im r|)/|r|^2.

At n=0 there is the stronger uniform estimate

  P_0(r,h)M_0(r,h)=A(h)Dhat(h)/(8pi k r)+O_(K,delta)(|r|^(-2)).

In particular P_0 M_0 cannot equal 1 once |r| exceeds a constant depending only on the indicated fixed data. At any point in the stated region satisfying P_n M_n=1 one has

  sqrt(|r|)<=C1(1+|n|)exp(k|Im r|),

with C1 independent of n.

(2) There exists a single real unit vector theta=(cos beta,sin beta), represented by h_theta=exp(i beta), such that d.theta!=0 and A_theta:=A(h_theta), B_theta:=B(h_theta) are both nonzero. Fix such a theta. For every fixed positive integer n put

  c_n=-i n(n+1)B_theta conjugate(A_theta)/(8pi k),
  t_j=pi j/k  (j a positive integer),

and choose any real phi_n with c_n=|c_n|exp(i phi_n). For all sufficiently large integers j the exact scalar equation

  P_n(r,h_theta)M_n(r,h_theta)=1

has distinct simple roots r_j^(n) with

  r_j^(n)=t_j+phi_n/(2k)+(i/(2k))log(t_j/|c_n|)+O_n(log j/j).

Here the constants may depend on the fixed physical data, theta, n and the chosen phi_n. The roots eventually lie in every fixed sector |arg r|<=pi/2-delta with 0<delta<pi/2. They satisfy

  |P_n(r_j^(n),h_theta)|^2 --> n|B_theta|/[(n+1)|A_theta|] in (0,infinity).

For z_j=a0+r_j^(n)h_theta and w_j=conjugate(a0)+r_j^(n)/h_theta, the modulus of p(z_j,w_j) tends to 0 if d.theta>0 and to infinity if d.theta<0. Consequently, for every sufficiently large j, BOTH equalities

  p(z_j,w_j)=P_n(r_j^(n),h_theta),
  p(z_j,w_j)^(-1)=M_n(r_j^(n),h_theta)

fail. For every negative integer sheet -n, with n>0, the conjugate radii conjugate(r_j^(n)) are distinct simple product roots, and both individual equalities with P_(-n),M_(-n) fail there as well. Thus every fixed nonzero integer sheet has infinitely many exact product roots for the SAME actual q that fail the two individual source equations on that prescribed sheet.

(3) The exact interpretation of the integer in the original source interface is as follows. For a in Gamma let l_a(z) be the holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity, and let l_a^*(w)=conjugate(l_a(conjugate(w))). Define h_m=sum_(ell=1)^m 1/ell for m>=1, Euler's constant gamma_E, and the entire functions

  J(t)=sum_(m>=0)(-k^2 t/4)^m/(m!)^2,
  E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
       -(1/(2pi))sum_(m>=1)(-1)^(m+1)h_m(k^2t/4)^m/(m!)^2,
  E^c(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)) and any R with exp R=(z-a0)(w-conjugate(a0)), define the complete source factors

  Q^+(z,w,R)=int_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]q(a) ds,
  Q^-(z,w,R)=int_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a^*(w))/(4pi)]conjugate(q(a)) ds.

Whenever z,w are as in (1), the integer n=(R-2Log r)/(2pi i) belongs to Z and one has EXACTLY

  Q^+(z,w,R)=P_n(r,h),   Q^-(z,w,R)=M_n(r,h).

In particular this applies conditionally in the original setting and source interface (S) of fact_id 0e9e4b0317bb0e20. For clarity, that setting starts with a hypothetical strictly nested admissible pair having identical complete complex far fields for the fixed coefficient-one plane wave. Its fixed selected surface S is the connected normalization of the reduced irreducible determinant component selected by a physical outer-wall common-zero germ. Its holomorphic coordinates z,w take values in G x G^*, and its canonical holomorphic logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), agrees with log|z-a0|^2 on that physical germ, and satisfies p=Q^+, p^(-1)=Q^- everywhere on S. These source-interface conditions are explicit hypotheses here, as they are in that predecessor; existence of the interface is not proved here. This surface, its canonical R, and any given original universal covering are retained, without reselection. At an actual point in the region of (1), its ACTUAL R fixes n, and its individual equations are exactly p=P_n and p^(-1)=M_n. Thus reference-sheet exclusion from (1) applies to such original points only when this actual n is zero.

The product roots of (2), with the prescribed value R_j=2Log r_j+2pi i n (and the corresponding negative-sheet value), fail both equations p=Q^+, p^(-1)=Q^-; they therefore cannot represent points of that canonical lift with those prescribed R-values. They are ambient tests of the scalar product weakening. They are NOT asserted to lie on the selected S or to carry its canonical R. No assertion is made that a coordinate pair cannot occur on another sheet. No new obstacle, source, incidence or equal-data physical pair is constructed. The estimates do not establish compactness of h, boundedness of n, or any original-cover endpoint moment or harmonic-arrival bound. In particular exclusion on the reference sheet does not imply global exclusion on the original cover, and this diagnostic is not a physical common-zero counterexample or a proof of fixed-plane-wave uniqueness.
