# The full Hermitian conormal test and its two-wall comparison

Stage11r2 A02. AUTHOR_UNVERIFIED. No fact_submit is authorized.
This is one whole author calculation, not a new accepted predecessor.
The original fixed plane, both complete own exteriors, and all physical
source densities are unchanged. General N/X/CB/SC remain OPEN.

## 1. Setting and the exact object

Fix k>0, d in S² and p(x)=exp(ik d.x), with coefficient one. The two
original CB obstacles D_i have complete smooth one-sided embedded walls
Gamma_i and connected own exteriors G_i. Their sound-soft total fields
U_i=p+s_i have equal complete complex FF4 far fields. Only the unbounded
common-fluid component E is identified. Normals nu_i point from material
into its own fluid, and q_i=partial_nu_i U_i on the entire original wall.

Use the exact exposed orthogonal closed-curve D0/P-zero entrance of
accepted ca96da6a801f83a9. In particular s is arclength modulo L,
T=nu_1 cross nu_2, e_1=nu_2, e_2=nu_1, and

 T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

The real smooth periodic tau never vanishes. In the original tube
Phi(s,X,Y)=gamma(s)+Xe_1(s)+Ye_2(s), the walls are
(X,Y)=(t,f_1(s,t)) and (-f_2(s,t),t), with f_i=O(t²).
Write a=[t²]f_1, e=[t²]f_2, u=([t³]f_1+[t³]f_2)/tau,
psi(s)=integral_0^s u, and

 h_j(s)=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi(s)).

The accepted actual-phase entrance permits a single constant unit
rotation exp(-i phi) of U_i such that the real and imaginary phases
have distinct first orders n<m, both positive even integers. Their
leading amplitudes are alpha h_n and beta h_m, with alpha>0 and real
beta nonzero. Put N=n+m, Delta=m-n, sigma_j=(-1)^(j/2),
lambda=-sigma_n sigma_m, omega=(1,lambda), and

 a_i=Re(exp(-i phi)q_i), b_i=Im(exp(-i phi)q_i),
 delta_i=d.nu_i, f_i=delta_i q_i,
 D_T=d.T, D_1=d.e_1, D_2=d.e_2.

Choose the fixed even, nonnegative smooth compact cutoff chi from A01,
equal to one near zero. Its ambient version is chi_epsilon=chi(r/epsilon),
r=sqrt(X²+Y²). Let A,B be fixed real smooth periodic functions and set
a_epsilon=chi_epsilon A(s), b_epsilon=chi_epsilon B(s).
The assigned weights are A=c I_R, B=c J_nm,
c=(h_n h_m |tau|)^(-1/2), with the SAME based geometric primitives
I_R,J_nm of A01. Their definitions and all lower source extractions are
reproduced in SOURCE_INTERFACE.md from the unchanged A01 whole manuscript,
Sections 2 and Appendix A. That file's derivations retain author status;
the present calculation uses its defined test functions, not its unaccepted
third-period collapse, as explained below.
No rational-collapse assertion from old A07 is assumed here.

Let Lambda_i be the complete outgoing Dirichlet-to-material-normal map
on G_i. Define H_i=(Lambda_i+Lambda_i*)/2 with
<g,h>=integral_Gamma_i conjugate(g)h. The test to be evaluated is

 A_epsilon(A,B)=-2 sum_i omega_i Im<a_epsilon f_i,
                                           H_i(b_epsilon f_i)>.       (1.1)

All these maps are maps of the actual whole exteriors; no interior
single-layer inverse occurs. Their existence and full source conventions
are supplied by the ONE-OBSTACLE scope of edce6d1507222d53.

## 2. Exact reciprocity, reality, and full forcing

Outgoing-outgoing bilinear Green identity gives Lambda_i^t=Lambda_i.
Indeed its infinity term vanishes, and its complete inner fluid normal
is -nu_i. Consequently H_i has a real symmetric distribution kernel:
it is the real part of the outgoing Lambda_i kernel. If
r_i=delta_i a_i and t_i=delta_i b_i, then (1.1) is exactly

 -2 sum_i omega_i {<a_epsilon r_i,H_i(b_epsilon t_i)>
                         -<b_epsilon r_i,H_i(a_epsilon t_i)>}.        (2.1)

The brackets in (2.1) are now real bilinear dualities. In particular a
local real multiplication part of H_i contributes zero. This is an
exact cancellation, not a deletion of a nonlocal response.

For any real compact ambient h let Z_i[h] be outgoing homogeneous with
trace -h f_i, let v_i^out=(partial_d-ik)U_i, and set
Y_i[h]=Z_i[h]+h v_i^out. The superscript distinguishes the actual
outgoing field from the incidence coefficient v_i used below.
Exactly,

 L Y_i[h]=C_h v_i^out, Y_i[h]|Gamma_i=0,
 C_h z=2 grad h.grad z+(Delta h)z, L=Delta+k².                         (2.2)

Let V_i[h] be outgoing homogeneous with trace h conjugate(f_i).
The full identity for the scalar is

 A_epsilon=-sum_i omega_i Im integral_G_i
       [V_i[a_epsilon] C_(b_epsilon) v_i^out
                       -V_i[b_epsilon] C_(a_epsilon) v_i^out].      (2.3)

Here v_i^out=-(partial_d-ik)S_i q_i and U_i=p-S_iq_i in G_i,
with S_i built from exp(ik|x-y|)/(4pi|x-y|) on ALL Gamma_i.
The same accepted source formula gives S_iq_i=p throughout D_i; this
is an identity of layer potentials, not an extension of U_i as a
physical Helmholtz field through material.
Equation (2.3) follows by bilinear Green on each whole G_i; its outer
outgoing-outgoing term is zero. The terms -a_epsilon b_epsilon partial_nu
v_i^out cancel, and the remaining normal-multiplier term is real.
The forcing includes every annular derivative of chi_epsilon and every
longitudinal derivative of A,B. Explicitly, with Htube=1-xX-yY,
D_s^tube=partial_s-tau(-Y partial_X+X partial_Y), and
bgeom=D_s^tube(xX+yY),

 C_(chi A) z=2chi A' Htube^-2 D_s^tube z
  +chi[A'' Htube^-2+A' bgeom/Htube³]z
  +2A chi'/epsilon partial_r z
  +A[chi''/epsilon²+(chi'/epsilon)(1/r-(xX+yY)/(r Htube))]z.          (2.4)

All expressions are smooth at r=0 because chi is constant there.
For the assigned A,B, put t0=(N+2)/2, r0=I_R', q0=J_nm'. Then
A'=c(r0+t0u I_R),
A''=c(r0'+2t0u r0+(t0u'+t0²u²)I_R), and the identical formulas
with q0,J_nm give B',B''. Here r0=rho_1 R and
q0=rho_2[(D9/2)Q5+12D1 Q7], with ALL original sources as in A01.
No equality of Y_1 and Y_2 on E is asserted. Their forced own-fluid
problems in (2.2) are different.

## 3. Actual source moments and cutoff constants

Use the original signed graph coordinates (s,t) on each wall and write
dS_i=mu_i(s,t) ds dt. Conjugating a boundary operator by mu_i^(1/2)
puts it on ds dt. The accepted conormals and measures give, for origin j,

 chi_epsilon delta_1 q_1[j] mu_1^(1/2)
  =H j h_j chi(t/epsilon)
        [D_2 t^(j-1)+d_(1,j)t^j+O(t^(j+1))],
 chi_epsilon delta_2 q_2[j] mu_2^(1/2)
  =-H j sigma_j h_j chi(t/epsilon)
        [D_1 t^(j-1)+d_(2,j)t^j+O(t^(j+1))],                    (3.1)

where H is alpha or beta, and

 d_(1,j)=-2aD_1-tau D_T-(j+1)eD_2,
 d_(2,j)= 2eD_2+tau D_T+(j+1)aD_1.                            (3.2)

The O(t^(j+1)) in (3.1) includes the cutoff correction in the following
precise sense: r_wall=|t|(1+O(t²)), so replacing the actual radial cutoff
by chi(t/epsilon) first changes the rescaled profile by O(epsilon²),
with bounded smooth profiles supported in a fixed compact interval.
It does not change the coefficients displayed in (3.1).

The factors x/2,y/2 in the original q expansions cancel the first
half-density factors -x/2,-y/2. Thus curvature has been accounted for,
not set to zero. The following moment uses the actual radial cutoff:

 chi_epsilon delta_i q_i[j] mu_i^(1/2)
  =H j s_(i,j) h_j M_j epsilon^(j+1)
       [d_(i,j)delta(t)-v_i delta'(t)]+O_D'(epsilon^(j+3)),      (3.3)

where s_(1,j)=1, s_(2,j)=-sigma_j, v_1=D_2, v_2=D_1,
and M_j=integral chi(t)t^j dt. The error is bounded on smooth tests by
their first three transverse derivatives. Both missing powers follow
from parity. Formula (3.3) is used only for moments, never as a physical
replacement of the fields or walls.

Define phi_j(t)=chi(t)t^(j-1), psi_j(t)=chi(t)t^j. Fourier transform is
hat f(eta)=integral exp(-it eta)f(t)dt. The finite constants are

 K_nm=(1/(2pi)) integral conjugate(hat phi_n)hat phi_m/|eta|,
 T_nm=(1/(2pi)) integral conjugate(hat phi_n)hat phi_m/eta²,
 L_nm=(1/2) integral integral phi_n(t) sign(t-v) psi_m(v)dt dv.   (3.4)

The first two integrals are finite at zero because both phi_j are odd.
D_t=-i partial_t has inverse kernel (i/2)sign(t-v) on these pairings;
D_t^-2 has kernel -|t-v|/2. In particular T_nm=L_nm+L_mn.
Also K_nm equals the positive logarithmic integral in FIRST_FORMULA.md,
so K_nm>0. No sign of a physical expression follows just from this.

## 4. Complete local symbols with the outgoing remainder retained

Here is the analytic input and its adaptation. Polterovich--Sher,
*Heat invariants of the Steklov problem*, arXiv:1304.7233v2 (2013),
Section 2.2, equations (2.2.1)--(2.2.3), constructs the full symbol of
the harmonic Dirichlet-to-Neumann operator on a smooth compact
Riemannian manifold by its boundary-normal Riccati recursion, modulo a
smoothing operator. Their normal for the final DtN map is outward from
the bounded fluid and its leading symbol is positive. We use the
opposite derivative, increasing distance into the original exterior,
and include k². Their bounded harmonic inverse is NOT imported.

To reconstruct the local calculation, extend an original wall by
r_nu distance along nu. If g is its two-dimensional metric and II its
second fundamental form II_ab=<partial_a nu,partial_b X>, then exactly
g(r_nu)=g(0)+2r_nu II+r_nu² II g(0)^(-1)II. Put mu=sqrt(det g),
ell=log mu, Hcurv=partial_r_nu ell, p2=g^(ab)xi_a xi_b,
Rxi=sqrt(p2), and

 Vg=-1/2 partial_a(g^(ab)partial_b ell)
     -1/4 g^(ab)(partial_a ell)(partial_b ell)
     -1/4 partial_a partial_b g^(ab).                         (4.1)

Conjugation by mu^(1/2) changes the differential equation to

 w_r_nu r_nu=[Op^w(p2)-Vg-k²+Hcurv'/2+Hcurv²/4]w.

If Qw=w_r_nu on the decaying high-frequency branch, then
Q_r_nu+Q#Q is the operator on the right. The actual half-density DtN
is Q-Hcurv/2. Degree-by-degree Weyl multiplication gives

 h_1=-Rxi,
 h_0=II^(ab)xi_a xi_b/(2p2)-Hcurv/2,
 q_0=II^(ab)xi_a xi_b/(2p2),
 h_(-1)=[q_0'+q_0²+C(Rxi)+Vg+k²-Hcurv'/2-Hcurv²/4]/(2Rxi),
 C(Rxi)=-(1/4)sum_(a,b)
   [(Rxi)_(z_a z_b)(Rxi)_(xi_a xi_b)
                  -(Rxi)_(z_a xi_b)(Rxi)_(xi_a z_b)].          (4.2)

Here z=(s,t), prime in (4.2) is the normal derivative, and every tensor
and derivative in these formulas is fixed by the original wall.
The cross terms of first Weyl order cancel in Q#Q; its second order
is precisely C(Rxi). This proves the signs and the k² coefficient.

The local construction applies to the smooth exterior collar: terminate
at any fixed inner fluid distance, use symbol cutoffs, and correct its
smooth residual by the unique full outgoing Dirichlet problem. On a
smaller boundary patch the correction has a smooth boundary kernel by
elliptic boundary regularity. Continuing the recursion makes the
remainder arbitrarily regular; the Borel symbol sum gives a smoothing
remainder. This uses the actual exterior problem from edce, not an
inverse on the material. Global geometry, outgoing radiation and all
resonant possibilities are in this fixed smooth kernel. A kernel smooth
in both boundary variables pairs with (3.3) at O(epsilon^(N+2)).
Thus it is below, but not removed from, the logarithmic scale below.

For explicit evaluation on the curve set
 kappa_1=x, S_1=-y, B_1=-tau, C_1=-2a;
 kappa_2=y, S_2=-x, B_2=tau, C_2=2e.                         (4.3)

In this section S_i,B_i,C_i are the three entries II_ss,II_st,II_tt;
they are not the old periodic coefficients C0,C1,C9. The induced inverse
metric has g^ss=1+2kappa_i t+(3kappa_i²+K_i)t²+O(t³),
g^st=-(B_i C_i/2)t²+O(t³), g^tt=1-C_i²t²+O(t³), where
K_i=S_i C_i-B_i². These follow by differentiating the original graphs.

Put z=xi/eta at eta>0. At t=0 write
h_(-1)(s,0,z,1)=b0_i+b1_i z+b2_i z²+O(z³).
The complete results of (4.2) are

 b0_i=[k²+(kappa_i²+S_i²)/4-B_i²]/2,
 b1_i=B_i(C_i-3S_i/2),
 b2_i=-k²/4-kappa_i²/16-13S_i²/16-3C_i²/8
                               +5S_i C_i/4+11B_i²/4.         (4.4)

For checking this expansion, put p=1+z², tII=C_i+2B_i z+S_i z²,
vII=B_i²+C_i²+2B_i(S_i+C_i)z+(S_i²+B_i²)z². Its numerator is

 k²+kappa_i²/4+K_i/2+(S_i-C_i)²/4+B_i²
    -3vII/(2p)+5tII²/(4p²)
    +[C_i² z²+(B_i C_i+2kappa_i')z³
                          -(2kappa_i²+K_i)z⁴]/(4p²),         (4.5)

and the denominator is 2sqrt(p). To check the metric sign independently,
the covariant coefficients are E=1-2kappa_i t+(kappa_i²-K_i)t²,
F=(B_i C_i/2)t², G=1+C_i²t² to this order. Hence
(log mu)_tt=-kappa_i²-K_i+C_i² and Vg=kappa_i²/4+K_i/2.
Expanding (4.5) through z² proves
(4.4) by finite arithmetic. The named default-tier exact computation
stage11r2a_a02_riccati_check.py also checked these three identities;
the written formula, not that computation, is the proposed proof.

## 5. The first two actual coefficients

Put Omega=A B'-B A'. Define

 L0=alpha beta n m Delta K_nm
       integral h_n h_m u (D_2²-D_1²) Omega ds.                (5.1)

For the curvature coefficient set

 beta1_1=-tau, beta1_2=tau,
 beta1t_1=-3x tau-2a', beta1t_2=3y tau+2e',
 c2_1=2a-y, c2_2=-x-2e,

 W_i=-2 beta1_i v_i[d_(i,m)L_nm-d_(i,n)L_mn]
       -beta1t_i v_i²(L_nm-L_mn)
       -Delta u c2_i v_i² T_nm,

 L1=alpha beta n m integral h_n h_m Omega(W_1-W_2)ds.          (5.2)

These formulas do not divide by v_i, u, Omega or a periodic coefficient.
They retain incidence zeros and zero coefficients.

To verify (5.1), the principal symbol in a longitudinal/transverse cone
at the curve is -|eta|-xi²/(2|eta|)+.... The first term commutes with
A,B. The second is (1/2)|D_t|^-1 partial_s². Its skew pairing is
-epsilon^N K_nm integral Omega(U V'-V U') for the two leading real
amplitudes U,V. The actual ratio derivative is
(log h_m-log h_n)'=-Delta u. The wall2 source signs multiplied by
omega_2 give -1. This gives (5.1), including its factor and sign.

For (5.2), the relevant symbol derivatives of h_0 are

 partial_xi h_0=beta1_i(t)/eta+c2_i xi/eta²+...,
 beta1_i(t)=beta1_i+beta1t_i t+O(t²).                           (5.3)

The skew test has, to this order, the self-adjoint expectation of
Omega partial_xi h_0. Pairing D_t^-1 with one even next profile in
(3.1) gives the first term of W_i. Pairing its Weyl product
(tD_t^-1+D_t^-1t)/2 gives the second. Pairing D_s D_t^-2 with both
odd leading profiles gives the last, using their amplitude Wronskian.
The derivatives of the coefficient multiplying D_s cancel into that
Wronskian by integration by parts on the complete periodic curve.

For completeness, differentiating II_st with the original graph gives
(II_st)_t=-tau x-2a' on wall1 and tau y+2e' on wall2. Raising its
indices adds 2kappa_i II_st; this proves beta1t_i in (5.2).
First transverse corrections to h_1 and the source profiles have odd
total t parity and contribute zero at epsilon^(N+1). The potential
g^st term starts at t²; its symbol sign(eta) has the opposite parity,
so its possible term of that order is zero as well. The order -1
symbol has the same zero leading transverse parity at this order.
Thus no curvature term at the displayed order has been omitted.

## 6. Explicit logarithmic coefficient after the two power terms

Let D_s=-i partial_s. Weyl quantization in s is used for the following
polynomials, so Op^w(c(s)xi)=-i(c partial_s+c'/2); this specifies every
coefficient derivative, including those from curvature and the weights.
Define

 eta1_1=tau(2a-3y/2), eta1_2=tau(2e+3x/2),
 E_1=-k²/4-13(x²+y²)/16-2a²+2ay+3tau²,
 E_2=-k²/4-13(x²+y²)/16-2e²-2ex+3tau²,

 R_i=Op_s^w [[-xi²/2, -i eta1_i xi-kappa_i xi²/2],
             [ i eta1_i xi-kappa_i xi²/2, xi⁴/8+E_i xi²]].     (6.1)

This matrix is a real formally symmetric differential operator on
two-component real periodic functions. Set
F_(i,j)=h_j(d_(i,j),v_i)^t, and define the fully local scalar

 Llog=-(2 alpha beta n m M_n M_m/pi) sum_(i=1)^2 (-1)^(i-1)
   {integral (A F_(i,n))^t R_i(B F_(i,m))ds
                 -integral (B F_(i,n))^t R_i(A F_(i,m))ds}.    (6.2)

There is no unknown DtN coefficient in (6.1)--(6.2).

Here is the residue calculation. In the Weyl kernel, the two transverse
moments act as d_x+v_x partial_t and d_y+v_y partial_t'. Their action
on exp(i(t-t')eta)h((t+t')/2) produces the four entries

 h,  -i eta h+h_t/2,  i eta h+h_t/2,
                                      eta²h+h_tt/4.          (6.3)

Integrating their even |eta|^-1 coefficients between 1 and 1/epsilon
gives log(1/epsilon)/pi. For h_1=-sqrt(xi²+eta²) the residues are
-xi²/2 in the first entry, -kappa_i xi²/2 in the middle entries,
and xi⁴/8+(rho_i/4)xi² in the last, where
rho_i=-3kappa_i²-K_i-C_i²/2. The order -1 symbol contributes
opposite i b1_i xi to the middle entries and b2_i xi² to the last.
Thus b2_i+rho_i/4 is exactly E_i in (6.1).

The residue terms constant in xi are pointwise matrix multiplication
and cancel from the skew in (6.2). In particular the leading order -3
symbol can only contribute such a constant and is not silently set
to zero. The order 0 and -2 symbols have no even |eta|^-1 term here:
their rational eta parity is odd at that degree. Lower symbols have
integrable tails after the same skew. This accounts for the curvature,
Helmholtz potential, both first source moments and all test derivatives.

## 7. Remainder and zero-coefficient cases

The proposed complete asymptotic, with fixed actual geometry and fields,
is

 A_epsilon=epsilon^N L0+epsilon^(N+1)L1
                +epsilon^(N+2)log(epsilon_0/epsilon)Llog
                +O(epsilon^(N+2)).                           (7.1)

The O constant is allowed to depend on the whole original exteriors and
all actual higher source jets. No uniform class estimate is asserted.

For clarity the mechanism controlling the remainder is given here.
Localize the full Weyl kernel near the circle diagonal, using an even
frequency cutoff. The separated kernel is smooth and (3.3) bounds it
by O(epsilon^(N+2)). Tangential Fourier coefficients of the fixed smooth
coefficients and amplitudes decay faster than any prescribed power;
their fixed finite derivatives bound all frequency tails. In the cone
|eta|>=2(1+|xi|), expand h_1,h_0,h_(-1) in xi/eta and the midpoint
transverse coordinate through the degrees used above. Outside that
cone the two moment factors are O(epsilon^(n+1)(1+|eta|)) and
O(epsilon^(m+1)(1+|eta|)); the fixed tangential decay makes the
contribution O(epsilon^(N+2)).

The remaining cone integrals reduce to profiles in (3.4), their Fourier
derivatives (for midpoint t factors), and homogeneous powers of eta.
For an odd profile hat phi_j(z)=-i M_j z+O(z³); for an even next
profile hat psi_j(z)=M_j+O(z²). After z=epsilon eta:

 * the |eta|^-1 odd/odd integral has a finite limit, giving L0;
 * the eta^-2 odd/odd and eta^-1 odd/even integrals have finite limits,
   giving L1 and its midpoint derivative term;
 * the |eta|^-3 odd/odd, signed eta^-2 odd/even, and |eta|^-1 even/even
   integrals have exactly the logarithms extracted by (6.3);
 * subtracting those leading small-z monomials leaves integrable
   remainders, bounded by fixed seminorms of chi and the amplitudes.

Higher profile Taylor terms first change the finite epsilon^(N+2)
coefficient: their lower transverse moments have two extra epsilon
powers. Higher symbol terms, after the skew and the two leading moments,
have an integrable longitudinal kernel. For example the order -2
kernel has at worst logarithmic transverse singularity; its two moment
derivatives have size O(|s-s'|^-2), and the antisymmetric weight together
with its symmetric kernel leaves an integrable expression. These bounds
also hold for finitely many coefficient derivatives, so Taylor integral
remainders, rather than infinite wall/source series, suffice.
This proves the asserted order of the retained full response in (7.1)
within this author argument. The analytic point requiring targeted
independent review is this two-scale passage with symbol cutoffs.

In particular (7.1) is valid without L0 nonzero. If L0=0 the next
normalization is epsilon^(N+1); if also L1=0 it is the logarithmic
scale. If all three displayed coefficients vanish, the full scalar is
only O(epsilon^(N+2)); its finite coefficient still contains the full
nonlocal response and the actual higher phase constants. No sign, zero,
or independent equality for that coefficient is asserted. If A or B
vanishes identically, or A,B are proportional, the exact test is zero
before any asymptotic division. All these cases remain in scope.

## 8. Each original single-layer block, including the extra sum source

This section rederives the comparison needed here from the actual source
moments; it does not use the unverified A01 result as a predecessor.
Let G_R=cos(k|x-y|)/(4pi|x-y|). The original B_epsilon is the real
two-wall form with source signs (1,-1) and (1,-lambda), the cutoff on
both variables, and weight A(s_x)B(s_y)-B(s_x)A(s_y).
Put Cnm=alpha beta n m M_n M_m and
W=h_n h_m'-h_n' h_m=-Delta u h_n h_m.

For two normal dipole vectors v(s),z(s) carried by the leading source
moments, the logarithmic coefficient is

 Cnm/(4pi) integral Omega
       [W v.z+h_n h_m(v.z'-v'.z)]ds.                        (8.1)

To check it, the singular mixed Hessian is
Id/(4pi|h|³)-3 chord tensor chord/(4pi|h|⁵), h=s'-s.
The chord's normal contractions are O(h²), so only the first term can
contribute an odd |h|^-2 coefficient. Antisymmetrization gives one half
the bracket in (8.1) times h/(4pi|h|³); the test weight contributes
h Omega, and both signs of h give 2log. Scalar first moments contribute
only O(|h|^-1) before the test weight and have no logarithm.
The region |h|=O(epsilon) gives O(epsilon^(N+2)) by rescaling and odd
longitudinal cancellation. In the separated tube, the next transverse
moments have two extra epsilon powers. Their odd remainder gains a
factor |h| by midpoint freezing, yielding an integrable bound
epsilon^(N+4) integral_epsilon^h0 h^-3 dh=O(epsilon^(N+2)).
This supplies the same remainder control for every individual block.

The signed diagonal sum in the original B_epsilon has ZERO logarithmic
coefficient. Wall1 has v=z=e_1 and coefficient Cnm/(4pi) integral W Omega.
Wall2, including omega_2 and both actual phase signs, is its negative.
The two cross-wall blocks each have coefficient
Cnm sigma_n/(2pi) integral h_n h_m tau Omega. Thus

 B_epsilon/[epsilon^(N+2)log(epsilon_0/epsilon)]
       -> Cnm sigma_n/pi integral h_n h_m tau Omega.           (8.2)

For A=c I_R,B=c J_nm this equals
-2 Cnm sigma_n sign(tau) p_nm/pi, where
p_nm=integral I_R' J_nm. Its logarithm is entirely cross-wall.

The lambda=-1 extra source can also be paid separately. Let
sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2,
sigma_I=b_1 delta_Gamma1-b_2 delta_Gamma2,
nu_I=b_2 delta_Gamma2. The relative/relative form B_rel uses
(sigma_R,sigma_I), while E_epsilon uses (sigma_R,nu_I).
Explicitly E_epsilon=<a_epsilon sigma_R,S_R(b_epsilon nu_I)>
-<b_epsilon sigma_R,S_R(a_epsilon nu_I)>; B_rel has sigma_I in
place of nu_I. These are complete source dualities on R³, with
S_R=G_R* and both whole original surface measures retained.
Their logarithmic coefficients are, respectively,

 B_rel: Cnm/(4pi) integral h_n h_m Omega
       [-Delta u(1+sigma_n sigma_m)+2tau(sigma_n-sigma_m)],
 E: Cnm/(4pi) integral h_n h_m Omega[-lambda Delta u+2sigma_m tau]. (8.3)

Exactly B_epsilon=B_rel+(1-lambda)E_epsilon. When lambda=-1,
sigma_m=sigma_n: B_rel's u term cancels the u term of 2E, leaving
precisely (8.2). Neither summand may be deleted. When lambda=1 the
extra source is absent and the relative/relative form itself has (8.2).

The full unweighted Fourier sphere column of nu_I is
-(exp(-i phi)F(theta)-exp(i phi)conjugate(F(-theta)))/(2i).
The column of sigma_I is zero because its compact relative field has
that source. Therefore the full lambda=-1 source has twice the printed
nu_I column; it is not silently assumed nonradiating. Weighted sources
are retained exactly as (8.3),(9.1), rather than assigned this unweighted
column or any new measured data.

## 9. Complete original-source and Calderon comparison

The full source calculation can be kept without inverting any layer.
Let W=exp(-i phi)(U_1^0-U_2^0), using the actual zero extensions, and
w_R=Re W,w_I=Im W. They are compactly supported H^1 fields with
Lw_R=sigma_R,Lw_I=sigma_I. The local signed wall collars have zero W
trace, by their actual exposed common sector and the other material's
zero extension. With S_R=G_R*, distributional integration by parts gives

 B_rel=integral (a_epsilon grad b_epsilon-b_epsilon grad a_epsilon)
                       .(w_R grad w_I-w_I grad w_R)
    +<C_a w_R,S_R C_b w_I>-<C_b w_R,S_R C_a w_I>.              (9.1)

The local integral is O(epsilon^(N+2)). Formula (8.3) therefore gives
the actual logarithmic coefficient of the COMPLETE nonlocal term in
(9.1), as well as that of the extra original source. No hidden common
fluid has been identified. The formula is a consequence of L G_R=-delta
and compact support; real-frequency layer kernels are not discarded.

Here is the corresponding exact own-wall Calderon cost for (1.1).
Use V_i for the single-layer boundary trace, K_i' for the adjoint double
layer, and W_i^hyp for the hypersingular operator of Phi_k, with all
normals material-outward. For every full outgoing trace g,

 (K_i'+1/2)Lambda_i g=W_i^hyp g.                             (9.2)

This follows by differentiating the full exterior representation
u=D_i g-S_i Lambda_i g and taking its exterior normal trace; the
single-layer derivative is K_i'-1/2. Thus Lambda_i=2W_i^hyp-2K_i'Lambda_i,
as a relation, without an inverse. Inserting it into the original skew
form gives the COMPLETE equality

 A_epsilon=-2 sum_i omega_i Im
   [<a f_i,W_i^hyp(b f_i)>-<b f_i,W_i^hyp(a f_i)>]
  +2 sum_i omega_i Im
   [<a f_i,K_i'Lambda_i(b f_i)>-<b f_i,K_i'Lambda_i(a f_i)>].   (9.3)

Here a,b mean a_epsilon,b_epsilon. All maps act on their complete own
wall. The first term is explicitly a differentiated free-kernel form:
for real smooth g,h,

 <g,Re W_i^hyp h>=integral integral G_R(x-y)
  [k²(nu_x.nu_y)g(x)h(y)
       -(nu_x cross grad_Gamma g(x)).(nu_y cross grad_Gamma h(y))]. (9.4)

For the proof, apply the vector identity
curl_x^Gamma.curl_y^Gamma G_R=k²(nu_x.nu_y)G_R-W_R^hyp
and integrate each surface curl by parts on the closed original wall.
The surface divergence of each constant-vector-cross-normal field
vanishes because its second fundamental form is symmetric. This also
justifies (9.4) in weak hypersingular duality.

The remaining normal input in (9.3) is fixed completely by

 Lambda_i f_i=d_Ti.grad_Gamma q_i-Hcurv_i delta_i q_i-ik q_i,
 Lambda_i(b f_i)=b Lambda_i f_i+[Lambda_i,b]f_i.                (9.5)

The commutator in (9.5) is exactly the response to (2.2), including its
normal extension term; it is not zero. Equations (2.3)--(2.4),
(7.1), and (9.2)--(9.5) pay its full original-source meaning and its
size at the normalizations used here. In particular a principal-symbol
substitution for Lambda in (9.3) would miss (5.2) and (6.2).

The cross-wall single-layer blocks in (8.2) are not blocks of either
own Lambda_i. Equations (8.3),(9.1),(9.3) are the complete comparison:
they retain the two different full own-fluid responses, the free-kernel
cross blocks and the sum source. There is no consequence of original
far-field equality setting (9.3), or its auxiliary-response difference,
to zero. Thus the evaluated test has not supplied a new restriction
R_nm+p_nm=0 or D9 C0-8C9=0. The latter equations remain the conditional
old-A07 source comparison, not new conclusions of this calculation.

The accepted complete own-wall current is still
integral_Gamma_i (d.nu_i)Im(conjugate(q_i)d_Ti.grad_Gamma_i q_i)
=-k²Fgap, with Fgap=k/(16pi²)integral_S²[1-(d.theta)²]|F(theta)|²>0.
Its full complement to any collar equals -k²Fgap minus the actual
collar contribution. Neither (9.1) nor (9.3) deletes that complement
or identifies this whole-wall current with a weighted auxiliary scalar.

## 10. Scope, actual limitation, and next calculation

At the correct first scale the scalar is (5.1), not the inverse-kernel
logarithm. Its lower power terms can vanish, so a comparison at the
logarithmic scale requires subtracting BOTH of them, yielding (6.2).
The full exterior tail is controlled at that scale, rather than renamed
as an unspecified same-order H remainder. At the finite scale after
all displayed cancellations it is still an original-source quantity.

The normalized original B logarithm is (8.2), supported entirely by
cross-wall blocks. The normalized Hermitian logarithm is the different
local matrix differential form (6.2). No estimate identifying or signing
their difference has been proved. This is not a refutation of a possible
deeper actual-source estimate; it is the precise failure of the proposed
identification from the diagonal test alone. No signed contribution of
the whole complementary walls has been removed.

All-zero C0=C1=C9, I_R=0, J_nm=0, vanishing incidence factors and any
cancellation of L0,L1,Llog remain allowed. Later actual phase constants
and arbitrary original wall jets enter the controlled finite response.
The symbol calculation is local to the unchanged smooth wall; it uses
no analytic wall, convexity, hidden-fluid equality, extra illumination,
or material PDE continuation.

The additional complete-source test motivated by the incidence
difference in (5.1) is developed in TRACE_TRANSLATION_TEST.md. It sums
the three mathematical translation derivatives of the SAME original
field, so its epsilon^N term cancels without assuming u=0 or selecting
the incident direction. It is a new test, not an extra measured column.
Its complete own-fluid and cross-wall costs are retained there.

## Appendix. More explicit bounds for the shrinking-profile passage

The following details specify the remainder in Section 7. They concern
only fixed smooth coefficients; none is a uniform assertion over all
obstacle geometries. After half-density conjugation every real phase
profile in a fixed tube can be expanded through two further transverse
powers with smooth coefficients and Taylor integral remainder. All s
derivatives of these profiles obey the same epsilon power estimates.
The actual radial cutoff differs by epsilon² times a fixed smooth
rescaled profile, with the same bounds. The leading profile is odd,
the next even, and the next odd. These parities matter before taking
absolute values.

Let h=s_x-s_y. In midpoint coordinates the multiplier difference is an
odd smooth function of h. Its terms through degree three are explicit:

 h(A'B-AB')
   +(h³/24)(A'''B-3A''B'+3A'B''-AB''')+O(h⁵).

The O(h⁵) term pairs at O(epsilon^(N+2)): the worst local kernel is
the degree -3 principal kernel, and its two transverse moment
derivatives have degree -5; the factor h⁵ makes the separated
longitudinal integral bounded. In |h|<=Cepsilon direct rescaling gives
an even smaller bound. This is why only first and third derivatives
of the weight enter the logarithm; the matrix form (6.2) implements
all of them automatically.

For the remaining finite symbol terms, the Fourier transforms of the
profile functions are Schwartz, with bounds determined by finitely many
cutoff and source seminorms. The prototype estimates follow from
splitting each integral at |z|=1 after z=epsilon eta. Near zero, subtract
the displayed Taylor monomials; away from zero use Schwartz decay.
For example, with odd phi_n,phi_m,

 integral_(|eta|>=1) conjugate(hat phi_n(epsilon eta))
                      hat phi_m(epsilon eta)/|eta|³ d eta
   =2 epsilon² M_n M_m log(1/epsilon)+O(epsilon²).

For two even next profiles the denominator |eta| gives
2M_nM_m log(1/epsilon)+O(1). With one odd and one even profile,
eta/|eta|³ gives a purely imaginary logarithm of order epsilon,
whose sign is fixed by hat phi_j(z)=-i M_j z. These three integrals
are precisely the entries in (6.3), with 1/(2pi) from transverse
Fourier inversion. The integrals with denominators |eta| and eta²
on two odd profiles are finite after rescaling; their constants are
K_nm,T_nm. The inverse-eta odd/even term gives L_nm. Taylor remainders
have two additional powers of z in each parity class, so the displayed
subtractions leave an integrable bound. Frequencies below the homogeneous
cutoff contribute O(epsilon^(N+2)) by (3.3).

Midpoint powers t and t² are handled by differentiating the profile
Fourier transforms; equivalently, distribute the midpoint t equally
between the two kernel variables. This is exactly the t-derivative
rule in (6.3). A third midpoint power in the principal skew kernel
already costs three epsilon powers compared with its possible
epsilon^(N-1) size, and hence is O(epsilon^(N+2)); a second midpoint
power in the order-zero skew kernel has the same bound. The terms
that could have appeared one power earlier have odd simultaneous
transverse parity, as checked in Section 5.

The coefficient and source Fourier transforms in s have bounds
C_M(1+|xi|)^(-M) for every chosen M, uniformly after their indicated
epsilon factor is removed. Thus the estimates just written can be
summed over the periodic longitudinal frequencies and over coefficient
convolutions: choose M greater than all finite powers of xi in (6.1)
plus the two-dimensional symbol remainder bounds. The cone
|eta|<2(1+|xi|) is then O(epsilon^(N+2)); its low transverse moments
provide epsilon^(n+1)epsilon^(m+1), and its remaining polynomial
frequency factor is summable. This pays the tangential-frequency tail,
rather than assuming only bounded xi.

Finally, for a symbol remainder of order -2, its off-diagonal kernel
has derivative bounds |partial^r K|<=C_r |z-z'|^(-r) for r>=1,
and at most 1+|log|z-z'|| at r=0. Its two-dipole leading kernel on the
curve is O(|h|^-2) with symmetric leading coefficient. Antisymmetry of
the test and smoothness of the two distinct phase amplitudes give an
additional h², making it integrable. A scalar-dipole term has size
O(|h|^-1) and only needs the one h from the test. On the rescaled
near region the log(epsilon) coefficient is spatially constant and
annihilated by the two zero leading transverse masses; the remaining
bounded angular kernel gives O(epsilon^(N+2)). A smoother remainder
is covered by the same estimates, and the full global smoothing
response has the stronger direct two-moment bound in Section 4.

These estimates identify which local coefficients and which full
source tail occur at every normalization in (7.1). They do not create
a sign for that tail, including when all three local coefficients are
zero. This analytic argument remains AUTHOR_UNVERIFIED and is the
principal target for any later nonauthor audit allocated by main.
