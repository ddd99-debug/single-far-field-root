We prove one diagnostic for the exact complete source. The original-surface application uses only the source interface (S) with its unchanged normalizations in predecessor fact_id 0e9e4b0317bb0e20. Neither its conditional endpoint estimates nor any other native fact is used. All asymptotic estimates below hold with k, the complete Gamma, q and a0 fixed.

1. The special-function identities and estimates used.

The power-series identity for the order-zero Bessel function of the second kind is

  Y_0(v)=(2/pi)(Log(v/2)+gamma_E)J_0(v)
          +(2/pi)sum_(m>=1)(-1)^(m+1)h_m(v^2/4)^m/(m!)^2.

Here J_0(v)=sum_(m>=0)(-1)^m(v^2/4)^m/(m!)^2, and Log v is a specified continuous logarithm on the punctured plane's logarithmic cover. This is NIST DLMF, section 10.8, equation 10.8.E2; the continuation is also consistent with DLMF 10.11, equation 10.11.E4, and H_0^(1)=J_0+iY_0, H_0^(2)=J_0-iY_0. In particular, the formula specifies the logarithmic coefficient, rather than suppressing it by a branch convention.

We also use the following uniform relative estimates: for every fixed real order nu and 0<epsilon<pi/2,

  H_nu^(1)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1))),
  H_nu^(2)(ku)=sqrt(2/(pi k))u^(-1/2)
       exp(-i(ku-pi nu/2-pi/4))(1+O_(nu,epsilon)(|u|^(-1)))

as |u| tends to infinity in |arg u|<=pi/2-epsilon. The powers use the same sectorial logarithm. Each error is relative to its own displayed exponential, also where that exponential is small.

For precise provenance and applicability, the external result used to obtain this assertion is Gergő Nemes, Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions, paper_id/arXiv 1606.07961v2, Theorem 1.5 (equation (1.26)), Appendix A (A.1)--(A.2), and Proposition B.1. The exact part of Theorem 1.5 we use says that for an integer N>=0 and real nu with |nu|<N+1/2, the remainder in

  K_nu(v)=sqrt(pi/(2v))exp(-v)
       [sum_(ell=0)^(N-1)a_ell(nu)v^(-ell)+R_N^K(v,nu)]

satisfies

  |R_N^K(v,nu)|<=|a_N(nu)||v|^(-N)
       sup_(s>=1)|Lambda_(N+max(0,1/2-|nu|))(2vs)|,
       |arg v|<3pi/2.

Here K_nu is the modified Bessel function, a_0(nu)=1, a_ell(nu)=product_(j=1)^ell[4nu^2-(2j-1)^2]/(ell!8^ell), and Lambda_p(v)=v^p exp(v)Gamma(1-p,v), with compatible continuation of the incomplete gamma function and the power. The part of Proposition B.1 used is, for real p>0,

  |Lambda_p(v)|<=1                    if |arg v|<=pi/2,
  |Lambda_p(v)|<=|csc(arg v)|          if pi/2<|arg v|<pi.

The integral Lambda_p(v)=Gamma(p)^(-1) int_0^infinity t^(p-1)exp(-t)/(1+t/v) dt, valid when |arg v|<pi, explains the sector bound: for t>=0, the denominator has modulus at least 1 in the first sector and at least |sin(arg v)| in the second. Theorem 1.5 bounds the K remainder by the supremum of precisely this terminant; it is a relative remainder inside the bracket, not an absolute error on K.

Appendix A gives the connections H_nu^(1)(ku)=(2/(pi i))exp(-pi i nu/2)K_nu(-iku) and H_nu^(2)(ku)=-(2/(pi i))exp(pi i nu/2)K_nu(iku) on sectors containing ours, with consistent powers. Both arguments +/-iku remain at least epsilon away from the negative real axis when |arg u|<=pi/2-epsilon. For nu=0, choose N=1, so a_1(0)=-1/8 and the terminant order is 3/2. The estimates just stated give the required relative O(1/|u|) errors and the phase factors. For any fixed integer order needed later, take a fixed larger integer N>|nu|; the finite sum differs from 1 by O(1/|u|), and the remainder has the stated smaller bound. Thus no large-order uniformity is being asserted or used.

DLMF 10.17.E5--E7 corroborate the Hankel phases and sectors. The historically corrected equation 10.17.E14 is not being used as an unqualified bound or outside its corrected scope. Every relative error bound used here follows from the explicit Nemes theorem above in the closed sector |arg u|<=pi/2-epsilon; no estimate is extended to a Stokes boundary by this citation. The locally retained 1606.07961v2 paper and its surrounding definitions/proofs were read in the preceding round and its stated parts checked again for this submission; the earlier Matlas search grounded Theorem 1.5. No new version or correction claim is required for this argument.

2. Identification of the exact sheet and full source factors.

For h in K the positive numbers min_K|h| and max_K|h| bound h and 1/h. Compactness of Gamma bounds b. For sufficiently large |r|, independently of n, both |b/(rh)| and |conjugate(b)h/r| are less than 1/2 for every a in Gamma. Also z and w lie in the corresponding exteriors. The normalized source logarithms are then exactly

  l_a(z)=Log(1-b/(rh)),  l_a^*(w)=Log(1-conjugate(b)h/r).

They agree with the normalized logarithms on the exterior because they agree near infinity. By the definition of xi_a,

  xi_a^2=r^2-2r b_h(a)+|b|^2,
  2Log xi_a=2Log r+l_a(z)+l_a^*(w).

The condition exp R=r^2 forces R-2Log r to be 2pi i times a unique integer n at each point. Therefore

  R+l_a+l_a^*=2Log xi_a+2pi i n.

Substitute v=k xi_a into the Y_0 series. Since J(xi_a^2)=J_0(k xi_a), it gives exactly

  E(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(i/4)H_0^(1)(k xi_a),
  E^c(xi_a^2)-J(xi_a^2)(2Log xi_a)/(4pi)=(-i/4)H_0^(2)(k xi_a).

Adding 2pi i n to the logarithm subtracts (in/2)J_0(k xi_a) in BOTH kernels. Using 2J_0=H_0^(1)+H_0^(2), the first becomes (i/4)[(1-n)H_0^(1)-nH_0^(2)] and the second becomes (-i/4)[nH_0^(1)+(n+1)H_0^(2)]. Integration against q and conjugate(q) proves the exact identities Q^+=P_n, Q^-=M_n. These steps keep every complete-wall term and do not divide by a source amplitude that might vanish.

On the original S of predecessor fact_id 0e9e4b0317bb0e20, the stipulated source interface (S) uses precisely these Q^+,Q^-,q and canonical R. Its equations consequently become p=P_n, p^(-1)=M_n with the actual integer just obtained. The integer is locally constant on a connected patch with these fixed reference logarithms; nothing here makes it constant throughout arbitrary continuation paths or permits resetting it to zero.

3. Uniformity of the product expansion, including all integers.

Taylor expansion of the square root at 1, on a fixed disk inside its domain of analyticity, gives uniformly in a in Gamma and h in K

  xi_a=r-b_h(a)+O_K(1/r).

Thus xi_a has argument in |arg xi_a|<=pi/2-delta/2 for all sufficiently large r in the stated sector, and xi_a^(-1/2)=r^(-1/2)(1+O_K(1/r)). The preceding relative Hankel estimates imply

  int_Gamma H_0^(1)(k xi_a)q ds
     =c r^(-1/2)exp(i tau)[A(h)+epsilon_A(r,h)],
  int_Gamma H_0^(2)(k xi_a)q ds
     =c r^(-1/2)exp(-i tau)[B(h)+epsilon_B(r,h)],
  int_Gamma H_0^(1)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(i tau)[C(h)+epsilon_C(r,h)],
  int_Gamma H_0^(2)(k xi_a)conjugate(q) ds
     =c r^(-1/2)exp(-i tau)[Dhat(h)+epsilon_D(r,h)],

where c=sqrt(2/(pi k)) and each |epsilon_*|<=C/|r|, with C independent of n. Indeed exp(+/-ik xi_a)=exp(+/-ikr)exp(-/+ik b_h(a))(1+O(1/|r|)); all remaining finite-source factors are uniformly bounded. Integrating the absolute error against |q| proves the bounds even if one of A,B,C,Dhat vanishes. Differentiation under these compact integrals shows that the amplitudes are holomorphic in h and that the source factors are holomorphic in r on neighborhoods of the closed regions being used.

Substituting these four formulas into the definitions of P_n,M_n gives the coefficients in (1): the four products have coefficients (1-n)n, (1-n)(n+1), -n^2, and -n(n+1), respectively. Their common prefactor is c^2/(16r)=1/(8pi k r). Any term with at least one epsilon has modulus at most a constant times

  (1+|n|)^2 |r|^(-2) max(1,|exp(2i tau)|,|exp(-2i tau)|)
   =(1+|n|)^2 |r|^(-2) exp(2k|Im r|).

All constants, including the threshold radius, can be chosen independently of n because n appears only in these linear factors. At n=0 the exact product has only the outgoing/incoming factor; its exponentials cancel before errors are estimated. Its remainder is therefore O(|r|^(-2)), with no exponential loss.

The amplitudes are bounded on K, so |P_0M_0|<=C/|r| and eventual exclusion follows. The general expansion, after enlarging the constant for |r|>=R0, gives

  |P_nM_n|<=C(1+|n|)^2 exp(2k|Im r|)/|r|.

At a product root the left side is one, yielding the stated square-root inequality. This proves (1).

4. Nonvanishing directions for the unchanged physical source.

We justify this part with the actual exterior field, not an arbitrary nonzero trial density. Green's second identity gives its complete-wall representation

  s(x)=-int_Gamma Phi_k(x-a)q(a) ds,
  Phi_k(x-a)=(i/4)H_0^(1)(k|x-a|),  x in G.

For the sign and completeness, apply that identity to s and Phi_k(x-.) between Gamma and a large enclosing circle, deleting a small disk about x. Phi_k satisfies (Delta+k^2)Phi_k=-delta_x. The inner boundary of the exterior has normal -nu, and the resulting exterior representation is int_Gamma [s(a)partial_nu Phi_k(x-a)-Phi_k(x-a)partial_nu s(a)]ds. The outer-circle term tends to zero: the outgoing radial asymptotics give fields O(R^(-1/2)) and the Sommerfeld remainders o(R^(-1/2)), so the antisymmetric flux integral is o(1). This also follows by Fourier separation on that circle. Substituting s=-p and partial_nu s=q-partial_nu p leaves -int_Gamma Phi_k q plus int_Gamma [Phi_k partial_nu p-p partial_nu Phi_k]. The last integral is zero by Green's identity inside D, where both p and Phi_k(x-.) solve the homogeneous Helmholtz equation and x is outside. This derives the displayed sign and retains the entire Gamma.

The order-zero asymptotic, uniformly for real unit theta, then gives in the stated physical normalization

  F(theta)=lim_(R->infinity)sqrt(R)exp(-ikR)s(R theta)
          =-c_k exp(-ik theta.a0)A(h_theta),
  c_k=exp(i pi/4)/sqrt(8pi k),  h_theta=theta_1+i theta_2.

The convergence is uniform in theta by compactness of the source. If A(h_theta) vanished for every real direction, this far field would vanish identically. Here is the radiation uniqueness argument needed for that implication. Outside an enclosing circle, let s_m(R) be the mth angular Fourier coefficient of s, for each fixed integer m. The Helmholtz equation gives

  s_m''+R^(-1)s_m'+(k^2-m^2/R^2)s_m=0.

Its two independent Hankel solutions have order |m|. The outgoing Sommerfeld condition eliminates the H_|m|^(2) coefficient: its derivative minus ik times itself has a nonzero leading incoming term of size R^(-1/2), whereas the H_|m|^(1) term has remainder O(R^(-3/2)). These derivative estimates follow from the recurrence 2(H_l^(j))'=H_(l-1)^(j)-H_(l+1)^(j) and the fixed-order estimates in step 1, so no differentiation of an uncontrolled remainder is used. Thus s_m(R)=a_m H_|m|^(1)(kR). Taking the mth Fourier coefficient of the uniform far-field limit gives

  F_m=a_m sqrt(2/(pi k))exp(-i(pi|m|/2+pi/4)).

This nonzero multiplier implies a_m=0 for every m when F=0. Fourier completeness gives s=0 outside that circle. The integral representation shows that s is real analytic on G, since its kernel is real analytic off the compact source and admits uniformly convergent local expansions there. Connectedness of G and analytic continuation then give s=0 throughout G. Its continuous boundary trace would imply p=0 on Gamma, contradicting |p|=1 there. Thus A(h_theta) is not identically zero.

On the real unit circle b_(h_theta)(a)=theta.(a-a0) is real. Direct conjugation and reversal of theta give

  C(h_theta)=conjugate(B(h_theta)),
  Dhat(h_theta)=conjugate(A(h_theta)),
  B(h_theta)=A(h_(-theta)).

The function beta -> A(exp(i beta)) extends holomorphically to a neighborhood of the real axis (indeed to all complex beta) by its compact source integral. Since it is nonzero identically, it has only finitely many zeros on one compact real period: otherwise an accumulation point would give the holomorphic identity theorem. The same holds for B. Excluding their two finite zero sets and the two directions perpendicular to d produces the single theta required in (2). This argument uses only observations of the fixed original field, not any additional scattering datum or modified incident field.

5. Exact scalar product roots and their simplicity.

Fix that theta and a positive integer n. We suppress h_theta. Consider a logarithmic corridor

  Re r -> +infinity,  |Im r-log(Re r)/(2k)|<=T,

where the fixed width T is chosen large enough for the centers below and fixed small neighborhoods of them. This corridor eventually lies in any of our fixed sectors. Along it exp(2k Im r)=O(|r|). With C=conjugate(B_theta), Dhat=conjugate(A_theta) and exp(-2i tau)=i exp(-2ikr), the expansion in (1) gives the exact decomposition

  P_n(r)M_n(r)-1=c_n exp(-2ikr)/r-1+E(r),
  |E(r)|<=C_n/|r|.

The incoming/incoming term is the displayed leading term. Each mixed term is O(1/|r|), the outgoing/outgoing term is O(1/|r|^2), and the full error is O(1/|r|) because exp(2k Im r)=O(|r|). The function E is holomorphic on the relevant open neighborhoods.

Choose log c_n=log|c_n|+i phi_n, and define

  u_j=t_j+(i/(2k))(log t_j-log c_n),
  T_j(r)=t_j+(i/(2k))(Log r-log c_n).

For a fixed sufficiently large L_n, T_j maps the closed disk |r-u_j|<=L_n log(t_j)/t_j into itself when j is large. To see this quantitatively, |u_j-t_j|=O_n(log t_j), and throughout that disk |r-t_j|<=C_n' log t_j. The convergent logarithm expansion at t_j gives |Log r-log t_j|<=2C_n' log(t_j)/t_j for large j. Since T_j(r)-u_j=(i/(2k))(Log r-log t_j), choosing L_n larger than the resulting fixed bound proves the mapping assertion. Also |T_j'(r)|=1/(2k|r|)<1/2 there. Integration of the derivative along a segment in the convex disk makes T_j a contraction. Its iterates converge geometrically within the closed disk, proving a unique fixed point rho_j. It satisfies

  rho_j=u_j+O_n(log j/j),
  c_n exp(-2ik rho_j)/rho_j=1.

The last identity follows by multiplying its fixed-point equation by -2ik and using -2ik t_j=-2pi i j before exponentiating. No approximate root is substituted for an exact one.

Let f(r)=c_n exp(-2ikr)/r-1. Then f(rho_j)=0 and f'(rho_j)=-2ik-1/rho_j. On a fixed small disk about rho_j, f'' is bounded uniformly in j: indeed f(r)+1=(rho_j/r)exp(-2ik(r-rho_j)) there. Taylor's formula on a disk of radius L/|rho_j|, for any fixed L, implies for all sufficiently large j

  |f(r)|>=k L/|rho_j|  when |r-rho_j|=L/|rho_j|.

It also shows by comparison with the nonzero linear term f'(rho_j)(r-rho_j) that f has exactly one zero in that disk, counting multiplicity. The disk and its boundary lie in the chosen corridor for large j. There |E(r)|<=2C_n/|rho_j|. Fix L>2C_n/k. Rouche's theorem applied on that boundary gives exactly one zero r_j^(n) of P_nM_n-1 in the disk, counting multiplicity. It is therefore simple and

  r_j^(n)=rho_j+O_n(1/j)=u_j+O_n(log j/j).

This is the asserted expansion. The centers have real spacings tending to pi/k while the radii tend to zero, so the disks, hence the roots, are distinct for all large j.

6. Failure of the individual original plane equations.

The preceding expansion implies

  exp(2k Im r_j^(n))/|r_j^(n)| --> 1/|c_n|,
  Im r_j^(n) --> +infinity.

At these roots the incoming part of P_n dominates. In detail, the four integral expansions in step 3 give

  P_n(r_j)=(-in/4)c r_j^(-1/2)exp(-i tau_j)
                [B_theta+O_n(1/|r_j|)],
  tau_j=kr_j-pi/4.

The outgoing term divided by the incoming prefactor has modulus O_n(exp(-2k Im r_j))=O_n(1/|r_j|); division by B_theta is legitimate since this chosen amplitude is nonzero. Taking squared moduli yields

  |P_n(r_j)|^2 --> [n^2/(8pi k)]|B_theta|^2/|c_n|
                 =n|B_theta|/[(n+1)|A_theta|],

a finite positive limit. On this ray the ORIGINAL plane is exactly

  p(z_j,w_j)=exp(ik d.a0)exp(ik(d.theta)r_j),

so its modulus is exp(-k(d.theta)Im r_j). It tends to zero or infinity because d.theta!=0. It cannot equal P_n for large j. Since P_nM_n=1 exactly and neither source factor is zero, equality p^(-1)=M_n would imply p=P_n; hence the second equality fails as well.

For real theta the polynomial xi_a(r,h_theta)^2=r^2-2r theta.(a-a0)+|a-a0|^2 has real coefficients, and its branch xi_a~r commutes with conjugation. The Hankel identity conjugate(H_0^(1)(v))=H_0^(2)(conjugate(v)) on our branches follows from the real coefficients of J_0 and the specified Y_0 series. Substituting into the complete integrals proves

  P_(-n)(conjugate(r),h_theta)=conjugate(M_n(r,h_theta)),
  M_(-n)(conjugate(r),h_theta)=conjugate(P_n(r,h_theta)).

Thus the conjugate positive-sheet roots are negative-sheet product roots and remain simple. Their first source factor has modulus tending to the reciprocal of the positive finite limit for |P_n|, while the original plane modulus tends to zero or infinity with the reversed sign of Im r. The same product-one implication proves failure of both individual equations. This completes (2).

7. Scope of the conditional application.

Step 2 proves (3) at every admissible ambient triple (z,w,R), hence at actual points of the original canonical lift when the stipulated source interface holds. At the explicit product roots, the triples with the prescribed R_j fail that interface's two individual equations by step 6. A scalar product root therefore cannot be substituted for an original common-zero point with that R. The argument supplies no identification of such a triple with the selected S, no replacement of its canonical R, and no transport of harmonic arrival measure.

The mechanism obstructing the proposed scalar-product exclusion is exact: on a nonzero sheet, the correction -in J_0/2 enters BOTH full source kernels and retains matching Hankel phases. The estimates at n=0 cancel opposite phases, whereas the exact nonzero-sheet product roots show that the same exclusion is false for the scalar weakening. Keeping both individual equations could impose additional restrictions; none is proved here beyond those explicitly stated. In particular the conditional original-cover moment results of predecessor 0e9e4b0317bb0e20 acquire no new hypothesis verification from this diagnostic. No physical counterexample or uniqueness theorem follows.
