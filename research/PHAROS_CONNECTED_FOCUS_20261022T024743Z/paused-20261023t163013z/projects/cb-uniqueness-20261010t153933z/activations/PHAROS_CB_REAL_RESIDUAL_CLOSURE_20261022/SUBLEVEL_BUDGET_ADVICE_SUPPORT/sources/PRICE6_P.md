# Proof and signed-source diagnosis

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This whole argument is internal to the current packet. Its accepted
inputs, at the scopes used below, are fact_id ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f and
edce6d1507222d53. The R3/R4/R5 author packets are leads, not premises.
No external theorem is newly imported and no mathematical computation
is used. In this proof eta_h is always the physical error measure and
eta_angle is the fixed angle in native ac6.

## 1. Complete physical source and its exact coefficient dependence

The native same-root identities are

 Z_h=t_h² A_n-ik G_h, G_h=F_h*F_h,
 b_h=4pi F_h(-d), Z_h alpha_h=b_h,
 U_D=v_h^bg+w_h alpha_h.

Divide the field columns by t_h and put c_h=t_h alpha_h. This gives
(S3). Normalizing the coefficient equation divides b_h by t_h and G_h
by t_h²; it does not grant another t_h in the normalized error.
All three lift moments and the full complementary field occur in this
identity. Native be009 and affc cancel their volume forcings only in
the complete sum. Outside C_delta each lift is homogeneous and outgoing
with its actual aperture trace. The complete Poisson representation
therefore gives

 U_D=U_C+E_delta(nu_bg+sum_j c_h,j mu_h,j).

The comparison field is U_C+E_delta(sum_j c_n,j mu_n,j). Their difference
is exactly E_delta eta_h, with eta_h as in (S3). The observation annuli
and the whole current outer wall are outside C_delta: native ac6 keeps
the full path in the paid collar with gap greater than 15delta/16.
Thus restriction to Sigma and observation give (S4). In particular O T=K
follows by the complete exterior uniqueness for B. An outgoing column
with boundary trace tau_y has the same whole exterior field as P_delta,y.
No continuation of U_B into an unpaid part of its material is used.

The comparison coefficient satisfies (A_n-ikG_n)c_n=b_n, by the native
real symmetric target construction. Subtract this equation from the
actual one without discarding the off-diagonal Gram entries:

 (A_n-ikGhat_h)(c_h-c_n)=delta b+ik delta G c_n.          (P1)

This proves (S5). Since A_n is Hermitian and Ghat_h>=g_K I/2,
the imaginary part of v*(A_n-ikGhat_h)v has absolute value at least
k g_K |v|²/2. Cauchy-Schwarz gives the inverse norm bound 2/(k g_K),
and hence |delta c|<=e_c. Its third component is generally present.

For each aperture A_p,h, let m_pj=mu_h,j(A_p,h). At positive separation,

 int L d(mu_h,j|A_p,h)
 =m_pj L(y_p)+int_Ap,h [L(y)-L(y_p)]d mu_h,j(y).         (P2)

The first difference from r_pj L(y_p) costs a_0(L)e_mass after summing
over p. The second costs a_1(L)d_ap M_TV, using the fixed physical chart
comparison constants from the native source bounds. The sum over the
three columns gives |delta L|_2<=eps(L). Background costs
|L_bg|<=C_bg a_0(L)h³. Expanding c_h=c_n+delta c before taking absolute
values proves the bilinear transpose formula (S9), then (S10).
The procedure keeps every complex mass, zero-mass spread and background
term. It also shows that E is a finite, continuous, homogeneous seminorm
on smooth kernels with their C1 norm; in particular it is convex.

Applying this calculation to the complete Yplus Poisson columns and
their first source derivatives is exactly the native bound

 e_H^+=sqrt(3)(K_0^+e_mass+K_1^+d_ap M_TV),
 Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c.            (P3)

Here H_K bounds the full finite three-column observation map on the
original compact source box. Thus ||r||Yplus<=Eplus. The existing native
thresholds, before any present kernel is introduced, say

 Eplus<=s² ell min(eta_angle/32,1/64),
 e0>=(1-eta_angle/16)s²ell, e>=47e0/64.                 (P4)

Dividing these positive inequalities proves (S6). This is an original
paid inequality. No new multiplier has been inserted into its h test.

## 2. Evaluation under the actual dual, without a free wall functional

For a complex trace u, write its pointwise real and imaginary parts as
a vector in R². Multiplication by P_lambda is the real symmetric matrix
q_vec q_vec^T/d_lambda. It has eigenvalues |q|²/d_lambda and zero, with
the zero matrix at q=0. Consequently both P_lambda and I-P_lambda have
real Euclidean operator norm at most one.

The Poisson formula gives (v,O u)_R=Re int w_v u, with w_v=<v,p_x>.
Expanding

 q Re(u conjugate(q))/d_lambda
        =(|q|²u+q² conjugate(u))/(2d_lambda)

and moving the conjugation in the second real part proves exactly
(S8). The transpose of the real contraction just described gives
|chi_v^H|,|chi_v^D|<=|w_v|; this includes q=0.
Finite complex measures and the compact separated kernels justify
Fubini, so

 (v,M_lambda T eta_h)_R=Re I(A_v^M), M=H,D.              (P5)

The physical price of this expression is E(A_v^M), not a wall Sobolev
norm assigned to an arbitrary weight. In particular v=R/e belongs to
the original X and has norm one since e>0 is native. It is the actual
source-generated residual, not a replacement vector.

For each fixed source derivative order j, differentiate tau_y only:

 D_y^j A_v^M(y)=int_Sigma chi_v^M(x)D_y^j tau_y(x)dS_x.

An explicit forward constant is

 K_j^X=sup_y int_Sigma ||p_x||X |D_y^j tau_y(x)|dS_x,   (P6)

enlarged by the finitely many fixed source-chart comparison factors.
It is finite by the complete exterior kernel and the separation of
Sigma from Gamma. It is independent of lambda. Thus
a_j(A_v^M)<=K_j^X ||v||X. No derivative of chi_v in x has been estimated
in (P6). The distinction matters near a zero of q.

The exact sign of the physical contribution is already determined:
z-z_n=-T eta_h, so

 Pi_lambda=e²-(R,D_lambda z_n)_R+e Re I(A_(R/e)^D).      (P7)

This identity contains no error bound yet. It will be combined with a
constraint on this same eta_h, not with a generic conserved-current
estimate for a different field or weight.

## 3. Linked passivity removes one specific source-error moment

We first derive the lossless identity for the finite comparison model;
it does not follow merely by calling the model passive. Native edce's
complete own-exterior Green identity, applied to C_delta and an outgoing
field V=E_delta u, is, in the present FF4 convention,

 int_Gamma u conjugate(q_C)dS
 =F_V(d)-2i kappa <F_C,F_V>_L2, q_C=partial_nu U_C.     (P8)

Native be009's original bilinear reciprocity gives

 4pi V^infinity(-d)=int_Gamma u q_C dS.                 (P9)

Both identities hold for smooth complex traces. They also hold for a
finite complex atomic source: approximate each point measure by real
smooth physical-area mollifiers. The left sides of (P8),(P9) converge
by smoothness of q_C. All full far-field functions and their fixed
angular derivatives converge by smoothness of the separated kernel.
Thus the two displayed identities pass to the limit. This passage
never forms a product of two singular boundary traces or a quadratic
DtN energy of a Dirac measure.

Let V_n=H_n c0 and let gamma_n=sum_j c0,j mu_n,j be its complex source
measure. The mu_n,j are REAL measures. Consequently (P9) says

 int_Gamma conjugate(gamma_n) q_C=c0* b_n.

Taking the imaginary part of the conjugate of this formula and using
(P8), we obtain

 L_C(V_n):=Im F_Vn(d)-2kappa Re<F_C,F_Vn>
                  =-Im(c0* b_n).                         (P10)

By the full scalar quotient in (S2),

 rho L_C(V_n)=kappa rho²||F_Vn||L2².                     (P11)

Here k||V_n^infinity||²=kappa||F_Vn||²; the factor 4pi is retained.
U_C is an actual sound-soft field, so

 Im F_C(d)=kappa||F_C||L2².                              (P12)

One way to obtain (P12) directly from (P8) is to take V=s_C, whose
boundary value is -p. The representation of the actual scattering
field gives F_C(d)=-int conjugate(p) q_C. Thus the left side of (P8)
is conjugate(F_C(d)); rearranging (P8) gives (P12).

Since F_n=F_C+rho F_Vn and rho is REAL, (P10)-(P12) prove

 Im F_n(d)-kappa||F_n||L2²
   =rho L_C(V_n)-kappa rho²||F_Vn||L2²=0.                (P13)

This uses the finite model's exact full linked load and Gram. An
independently selected complex coefficient, an omitted feedback row,
or replacing rho by one would not justify (P11). The third column
remains in the native Schur equation even though c0 has third entry
zero. No claim that U_n satisfies a sound-soft boundary on Gamma is
needed or made.

The actual inner material D satisfies the same identity with F_D;
all its walls and fluid are included in its native exterior problem.
We have F_D=F_n+F_r exactly. Subtract (P13) from the actual identity:

 Im F_r(d)-2kappa Re<F_n,F_r>
                         =kappa||F_r||L2².                (P14)

As F_r=int F_y d eta_h, the left side is Re I(l_n), with l_n in (S11).
This proves (S12). The sign on the right is nonnegative and the base
field is the finite comparison field U_n. It is not U_B and not U_C.

For real alpha, split A_v^D=(A_v^D-alpha l_n)+alpha l_n in (P7).
Equations (S13) and its signed error radius follow from (P14),(S10).
Also

 |Re I(A_v^D)|
 <=E(A_v^D-alpha l_n)+|alpha|kappa||F_r||L2²
 <=E(A_v^D-alpha l_n)+|alpha|kappa Eplus².               (P15)

The last inequality uses the FULL FF4 component of the paid Yplus
norm, whose H² sphere norm dominates its L² sphere norm. Infimizing
over real alpha proves (S14). With Eplus>0 the objective in (P15)
is continuous and tends to infinity at least like
|alpha|kappa Eplus²; hence a minimizer exists. If a zero upper bound
Eplus were supplied, r=0 and the physical error is already zero.
There is no need to choose a nonzero alpha or divide by an unproved
optical divisor. The bound with alpha=0 is always available.

This is the exact improvement over a generic optical scalar: (P14)
constrains the SAME physical error measure occurring in E_D(R/e), and
(P15) subtracts its actual source kernel before taking absolute source
prices. It does not assert that the remaining kernel is small. No
bound for the original residual is improved by discarding that kernel.

## 4. Full finite-source covariance and all physical cross terms

Write H0=E_delta(Re g,Im g,cos(phi)). The equality H0 c0=E_delta g
is exact. There is a necessary correction to the prior R5 grid price.
Native affc uses theta_i=theta_*+(i+1/2)s, phi_j=(j+1/2)s and deletes
p0=(n/2-1,n/2-1). Thus its deleted raw node is

 (theta_del,phi_del)=(bar_theta-s/2,bar_phi-s/2),
 (bar_theta,bar_phi)=(theta_*+pi,pi).                      (P16a)

The leading source Ddel in ac6 is evaluated at the SECOND pair. Put
D_raw,n=J_delta(theta_del)P_delta,y_del,n
                 (Re g(y_del,n),Im g(y_del,n),cos(phi_del))^T.
Let H_raw be the complete shifted raw grid, let epsilon_p=r_p-v_p
be its real perturbations before deletion, and let H_fb be the final
horizontal feedback column at y_* with amplitude zeta. Then exactly

 Q_n=(H_raw-H0)+s²(Ddel-D_raw,n)
                 +sum_(p!=p0)P_delta,y_p epsilon_p^T+H_fb. (P16b)

The deleted perturbation has canceled from the surviving sum. This
formula includes the shifted deletion before any estimate. Native
affc P4.1-P4.3 explicitly has D_s=Ddel+O(s) and its resulting O(s³)
remainder; it does not replace the raw deleted row by s²Ddel exactly.

For any fixed v in X, and M=H or D, substitute the source kernel
A_v^M into (P16b). With F_v=J_delta g A_v^M o Y_delta the scalar
identity is

 (v,M_lambda Tr(Q_n c0))_R
 =Re{ s² sum_(all grid nodes) F_v(theta_i,phi_j)
                            -int_T² F_v(theta,phi)dtheta dphi
       +s²[F_v(bar_theta,bar_phi)-F_v(theta_del,phi_del)]
       +sum_(p!=p0)(epsilon_(p,1)+i epsilon_(p,2)) A_v^M(y_p)
       +zeta A_v^M(y_*) }.                                (P16c)

The exact fundamental-theorem-of-calculus identity on the short coordinate
segment is

 s²(F_v(bar_theta,bar_phi)-F_v(theta_del,phi_del))
  =(s³/2)int_0^1(partial_theta+partial_phi)F_v
                     (bar_theta-ts/2,bar_phi-ts/2)dt.      (P16d)

The full grid term is bounded by C_Q M_4(v)s^4 by the Fourier argument
given in P6. The surviving perturbation sum is <=sqrt(2)a_0(A_v^M)s^8,
and the feedback term is <=C_zeta a_0(A_v^M)s^8. This proves S17a-S17b
for the stipulated actual test v=R/e and M=D. Source derivatives through
four in P6 give lambda-uniform bounds for both M_1 and M_4.

This corrects the justification of R5 P15 and the s^4+s^8-only bound
for ||Q_n|| used after its P16. A valid bound at that point includes
the new s³ source-derivative term. The R5 exact algebra remains exact;
its pointwise chi bound and physical h-error price do not involve the
omitted grid estimate and are unaffected. No sign or nonvanishing of
P16d at the actual dual has been proved, so this is an omitted term,
not a demonstrated negative contribution or a refutation of an actual
signed inequality.

With this entire Q_n, and because rho is real,

 z_n=(1-rho)Tr E_delta g+rho s² Tr Ddel c0
                                  -rho Tr Q_n c0-W0|Sigma. (P16)

This is (S15). Every phi_i is smooth on Sigma by separation. Expanding
the real bilinear pairings of their complete observations proves
(S16)-(S17). In particular, if v=R/e, its weights also expand from
these SAME sources:

 w_v(x)=e^-1[sum_i b_i <O phi_i,p_x>-<r,p_x>].           (P17)

Because the b_i and e are real, the real-linear maps in (S8) obey the
same expansion. Thus no free v remains after the source is substituted.
Neither positive semidefiniteness of G nor the original one-dimensional
angle with f has evaluated the separate entries C_ij(lambda).

For a more direct evaluation, expand the full pairing using (S4):

 Pi_lambda=(R_n-r,H_lambda(z_n-T eta_h))_R
 =Pi_n-(R_n,H_lambda T eta_h)_R
       -(r,H_lambda z_n)_R+(r,H_lambda T eta_h)_R.       (P18)

The first cross term is Re I(A_Rn^H). The second equals
Re I(y -> <H_lambda z_n,k_y>), because the real pairing is symmetric.
Their SUM is Re I(B_n,lambda); neither term is deleted or assumed equal
to the other. Applying (P14) to this sum gives (S19).

Its complete linear source moment, for L=B_n,lambda-alpha l_n, is

 I(L)=int L d nu_bg+delta L^T c_n
 +(L_n+delta L)^T(A_n-ikGhat_h)^(-1)
                                  (delta b+ik delta G c_n). (P19)

This explicitly retains every mass, spread, all Gram cross entries,
original load correlation, background and the third coefficient.
In particular the last term is not replaced by an independent scalar
coefficient error. The quadratic term in (P18) remains the exact signed
Q_lambda(eta_h). If r!=0, apply (P5),(S10) with r/||r||X to get

 |Q_lambda(eta_h)|<=||r||X E(A_(r/||r||X)^H)
                        <=Eplus E(A_(r/||r||X)^H).      (P20)

This is an auxiliary bound for the second-order error only. The main
test is still (P7) at v=R/e and its improved physical error (P15).

As a check that every physical coefficient has actually been included,
write z using the seven real traces in (S20). Since each c_h,j has real
and imaginary parts and the fixed background has coefficient one,
z=sum_(j=0)^6 beta_j psi_j. Expanding both slots proves (S20) without
error. This representation involves all three complete lift functions,
not three selected observation modes. The sphere integration is over
all of S² and the Cartesian derivatives of the full fields are kept.

The two direct attempts have therefore made distinct progress. Substituting
both source slots resolves the dependence of the dual on the physical
error, producing (P18)-(P19). Substituting the linked load/Gram equation
removes exactly the l_n component via (P14). What neither attempt yet
does is estimate the SIGN of the remaining covariance at its actual
coefficient vector b or beta.

## 5. Positivity audit, with no substituted physical counterexample

This section tests only the inference that same-source Gram positivity
makes the canonical pairing positive. It does not test or refute the
original CB estimate by changing its physical data.

Regard L²(Sigma;C) as a real Hilbert space with inner product
Re int conjugate(u)v. The separated kernel makes O a bounded map to X.
Let K_B=O*O, using its REAL Hilbert adjoint. This operator is self-adjoint
and positive. P_lambda is the pointwise positive contraction of P2.
Its bounded self-adjoint positive square root S_lambda is defined at
q!=0 by sqrt(|q|²/d_lambda) times the real orthogonal projection onto
the line spanned by q, and by zero at q=0. No differentiability of this
square root is needed. Direct multiplication gives S_lambda²=P_lambda.

The canonical pairing is the symmetric product

 Pi_lambda=(z,(K_B P_lambda+P_lambda K_B)z/2)_L2,R.

Expanding the double commutator [S,[S,K]]=S²K-2SKS+KS² proves

 Pi_lambda=||O S_lambda z||X²
        +(z,[S_lambda,[S_lambda,K_B]]z)_L2,R/2.         (P21)

All operators in (P21) are the actual current ones. Thus the actual
seven-column covariance (S20) has a positive contribution plus a signed
commutator contribution; positivity of its factors does not by itself
evaluate their sum.

For an elementary algebraic check, take the real matrices
K=[[1,2],[2,5]], P=diag(1,0) and z=(1,-1)^T. The form
x^T K x=(x_1+2x_2)²+x_2² is strictly positive for x!=0;
P is an orthogonal projection. Nevertheless

 z^T K P z=1-2=-1, and z^T K z=2.

This explicitly invalidates the proposed positive-matrix inference.
It supplies no ac6 source, no linked plane load and no physical CB
pair; it is not evidence that the actual (S20) is negative. No different
incident field, scalar optical diagnostic or numerical trend is offered
as an actual signed obstruction. The source-specific possibility that
ac6 controls its own commutator remains open.

The linked relation (P14) supplies one real equality for eta_h. In the
actual formulas it identifies Re I(l_n), and nothing in the derivation
identifies B_n,lambda or A_(R/e)^D with a real multiple of l_n. To use
this cancellation further one must estimate their REMAINING actual
source moments. This is a location of the missing estimate, not a proof
that no further physical relation could exist.

## 6. Physical Cj prices and their unchanged parameter order

We reconstruct the source-relative trace price, rather than citing the
unverified R5 bound. Let K_delta={dist(x,Sigma0)<=delta/4}, which lies
outside C_delta and in the paid continuation collar. For each fixed j,
define finite forward constants k_j,0 and k_j,1 bounding respectively
||P_delta,y||Cj(K_delta) and its first physical source derivative.
The complete Poisson identity from native 9c is

 P_delta,y(x)=partial_nu_y Phi_k(x-y)
        -Lambda_C[Phi_k(x-.)|Gamma](y),
 Phi_k(t)=exp(ik|t|)/(4pi|t|).                           (P22)

Its fixed complete inverse and boundary regularity applied to the
separated loads give these constants and any higher fixed source
derivatives. This is a full exterior estimate, without a shell inverse
or a nonresonance assumption.

Use torus angles theta,phi on Gamma and its physical area density
J_delta(theta). The three-column Cj(K_delta)-valued periodic integrand
J_delta P_delta,Ydelta(Re g,Im g,cos(phi)) has four source derivatives.
For Fourier frequency l in Z², applying
(1-partial_theta²-partial_phi²)² under the integral bounds its Fourier
coefficient by M_j,4(1+|l|²)^(-2). The sequence is summable; its
absolutely convergent Fourier sum equals the integrand, as seen by
convolution with the product Fejer approximate identities. The actual
shifted n by n rule retains only l=nq, q in Z². Summing q!=0 gives
an error <=C_Q M_j,4 s^4. The shifts only insert unit-modulus factors.

The one removed row costs <=k_j,0 V_*s². The native perturbation sum
is <=s^8 and the exact feedback amplitude is <=C_zeta s^8. With s<=1,
there is a forward-defined D_j such that

 ||H_n-H0||_(C³->Cj(K_delta))<=D_j s²,
 D_j=C_Q M_j,4+k_j,0(V_*+1+C_zeta).                      (P23)

Do the same in the original product source norm N that controls the
full far field and its evaluation at -d. The quotient rho(H) has a
bounded first derivative C_rho on the native small source neighborhood
with denominator bounded below by k||H0^infinity c0||²/2. Differentiating
its numerator and denominator both gives this bound. Native be009 gives
rho(H0)=1, so

 |rho-1|<=C_rho D_N s²,
 ||E_delta g-H_n c_n||Cj(K_delta)
 <=s² A_j,
 A_j=C_rho D_N ||E_delta g||Cj(K_delta)
                                  +(5sqrt(2)/4)D_j.    (P24)

Here rho<5/4 is native. This estimate includes the passive even source;
no half-turn projection was performed.

Let H_j=k_j,0 sum_p |r_p|_2, enlarged to the native box supremum if
needed, and
L_j=max(1,k_j,0/K_0^+,k_j,1/K_1^+,H_j/H_K).
Repeat (P2),(P3) in Cj(K_delta), term by term, to obtain

 ||E_delta eta_h||Cj(K_delta)<=L_j Eplus.

Thus for S=W0-U_D,

 ||S||Cj(K_delta)<=s²A_j+L_j Eplus
 <=S_j e0,
 S_j=[A_j+L_j ell eta_angle/32]
                              /[(1-eta_angle/16)ell].  (P25)

Every constant in (P25) was constructed from positive source bounds;
none is defined by dividing an unknown trace by its observed error.
The path remains in K_delta. Along its reference normal lines,

 W0(Y_a(y))=int_0^a f(y)partial_nu0 W0(Y_u(y))du.

Fixed derivatives of f, W0, and Y_u on the compact paid collar bound
this pulled trace by C_W,j a. Native a<=e0/(4v0), e0/e<=64/47, and
the physical chart transformations yield

 ||z||Cj(Sigma)<=Z_j e,
 Z_j=(64/47)C_chart,j(S_j+C_W,j/(4v0)).                  (P26)

C_chart,j includes the actual inverse graph, normal and area formulas
det(DPsi)|DPsi^-T nu0| from ac6. These constants may be large and no
uniformity over future geometries or designs is asserted.

Here is an explicit derivative recursion for the regularized control.
In a finite actual physical atlas let Q_j bound derivatives of q through
order j. Let D_j^q bound derivatives of |q|² of exact order j, using the
product sums of Q_r Q_(j-r); chart/tensor factors are included. Put

 V_0(lambda)=lambda^-2,
 V_j(lambda)=lambda^-2 sum_(r=1)^j binom(j,r)
                                      D_r^q V_(j-r)(lambda). (P27)

Differentiating d_lambda d_lambda^-1=1 proves that V_j bounds the
j-th reciprocal derivative. If N_j=sum_(r=0)^j binom(j,r) Z_r Q_(j-r),
then, after the finite atlas conversion,

 B_j(lambda)=C_atlas,j max_(0<=l<=j)
                sum_(r=0)^l binom(l,r)N_r V_(l-r)(lambda) (P28)

is a valid constant in (S21). Lower-order terms and all rational-q
derivatives occur in this maximum. Uniform source-dual prices as
lambda tends to zero do not bound (P28) uniformly.

To make its physical meaning concrete, choose a fixed smooth normal
cutoff on a collar of the CURRENT Sigma, with width below one quarter
of its actual reach and one quarter of its distance to D. The collar
lies inside |x|<44/k. Extend m_lambda nu_B with this cutoff to V_lambda.
The finite product and chain rules give

 ||V_lambda||Cj<=L_ext,j B_j(lambda)e.                   (P29)

For a hypothetical scalar step t, |t| ||DV_lambda||infinity<1/2 gives
a global inverse of I+tV_lambda by contraction; a further
|t| ||V_lambda||infinity<gap/4 preserves separation. Higher inverse
derivatives are bounded recursively by differentiating
(I+tV_lambda) o Phi_t^-1=I: the order-j highest inverse derivative
is multiplied by I+tDV_lambda and all other terms contain derivatives
of V_lambda through order j and lower inverse derivatives. Its inverse
matrix norm is <=2. This explicitly pays every fixed derivative.
Normal and physical-area costs use D Phi_t^-T nu/|D Phi_t^-T nu| and
det(D Phi_t)|D Phi_t^-T nu| with the same denominators bounded away
from zero. Eligibility in the native outer C6 chart additionally needs
the actual C6 displacement to fit its remaining rB reserve. These are
separate conditions involving B_6(lambda)e, not consequences of (S6).

No t is selected and no step is performed in this packet. The true
ordinary first derivative of e²/2 is -Pi_lambda by native 9c. Without
its sign and the required second-order forward price, (P29) alone
does not certify a finite decrease or a future return.

## 7. Where both direct attempts stop

All physical choices precede this work: k,d,p; B0,W0 and f; delta and
the outer constants; the finite n, rows and feedback; positive h and
the six-root D; the executed a and current B,q. The mathematical tests
lambda, v=R/e and the scalar subtraction alpha are introduced only
after this freeze. They change no material or source.

The prior projected-grid estimate must first be corrected by P16d.
Native ac6 already paid the unprojected O(s³) error; it did not pay the
new actual-dual coefficient M_1(v) introduced here. No new n is chosen.
The finite model's removed-row/passive expression is now an explicit
same-source quadratic b^T C(lambda)b, and the full physical answer is
beta^T Cphys(lambda)beta. The physical correction to the comparison
quadratic is given by (S19),(P19), with an exactly quadratic optical
component and all other complex correlations intact. This goes beyond
inserting an arbitrary unit-dual upper bound into the old formula.

However the native qualifications control the unprojected finite-source
error, the original f angle, the complete forward maps and the physical
moduli. They have not been used here to prove a positive lower bound
for b^T C b, nor to dominate the remaining signed moment
Re I(B_n,lambda-alpha l_n) by that quadratic. The actual l_n-subtracted
price has not been shown small enough at ANY specific lambda. It is
possible that the exact moment is much smaller than its upper bound;
the upper bound cannot be called an actual obstruction.

The positivity audit in P5 rejects only one algebraic shortcut. The
optical calculation in P3 removes one real component and leaves the
actual source covariance in P4. Neither establishes a signed failure
for the physical family. No new h,n,delta, incident field, Fourier
profile or observation norm has been used to repair the missing sign.

The bounded deliverable is therefore a PARTIAL author result with a
precise remaining source pairing, not a successful canonical correction
or an impossibility theorem. A further attempt must evaluate that
covariance (or its actual l_n-subtracted source moment) using information
specific to the frozen source. Another scalar flux identity, a generic
positive Gram estimate, or another finite arbitrary-weight constant
would leave this same unresolved quantity.
