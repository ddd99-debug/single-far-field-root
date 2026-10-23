# Proof, actual-source localization, and the remaining comparison

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
This is an internal proof attempt for the whole accompanying statement.
Accepted inputs, at their stated scopes, are ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f,
edce6d1507222d53 and 2c98210dc59fde04. Earlier closureprice author
packets are not predecessors. All new arguments needed from them are
rebuilt here. No positive-matrix counterexample is repeated.

## P1. Exact source, quotient, and the fixed gap

The complete native six-root equation is
Z_h=t_h^2 A_n-ik F_h^*F_h, b_h=4pi F_h(-d),
Z_h alpha_h=b_h, U_D=v_h^bg+w_h alpha_h.
Divide the physical lifts by t_h and put c_h=t_h alpha_h. This proves
S(4); the normalized load and Gram are bhat_h and Ghat_h. In particular
there is no extra small t_h multiplying the normalized coefficient
error. The complete column sum cancels the volume forcings. On G_C,
each column is homogeneous and outgoing with its actual aperture trace.
The complete exterior uniqueness from native 9c therefore gives

 U_D=U_C+E_C(nu_bg+sum_j c_h,j mu_h,j).

Subtracting the native comparison field proves S(4)-(5). In S(5),
subtract (A_n-ik G_n)c_n=b_n from the exact normalized equation before
estimating. Since Ghat_h>=g_K I/2 and A_n is real symmetric,
the imaginary part of v^*(A_n-ikGhat_h)v bounds its inverse by
2/(kg_K), with g_K the unchanged native full-Gram margin. Thus
e_c=2(Delta_b+k Delta_G C_c)/(kg_K) is a valid coefficient bound.
Every off-diagonal Gram entry and all three components occur in it.

For a cap A_p,h, subtract L(y_p) inside its integral:

 int_Ap L dmu_h,j-L(y_p)r_pj
   =[mu_h,j(A_p,h)-r_pj]L(y_p)
       +int_Ap [L(y)-L(y_p)]dmu_h,j.

The second term includes the complete zero-mass spread, irrespective of
the complex sign of the measure. Its bound is
a_1(L)d_ap ||mu_h,j|Ap||TV. Sum over caps and over the three columns,
using Euclidean C^3 norm, and include the background bound. This gives
S(22) exactly. Bilinear transposes, not Hermitian adjoints, occur when
a complex source measure is integrated against L.

The current wall and normal segments in S(14)-(16) are outside C.
The old a||f||C0 and gap qualifications in ac6 imply
delta+a f(x0)>15delta/16. The sphere and observer are also outside C.
Consequently O T=K is an identity of complete outgoing solutions.
It invokes no continuation of the moved U_B into its material.

For H close to H0 in the native product norm controlling its full
observations and load evaluation, put
N(H)=-Im(c0^*b(H)), D(H)=k||H^infinity c0||^2. Direct differentiation
of rho=N/D, with rho(H0)=1, gives

 D rho(H0)[Ddel]
  ={-Im(c0^*b(Ddel))
     -2k Re<(H0)^infinity c0,Ddel^infinity c0>}
                     /(k||(H0)^infinity c0||^2).          (P1)

This is r_delta in S(17), including the passive radiation contribution.
The native neighborhood keeps D(H) at least half its positive value at
H0. Differentiating this quotient twice gives finite constants C_rho,1,
C_rho,2 there. Put DeltaH=-s^2 Ddel+Q_n. Taylor's integral identity is

 epsilon_rho=D rho(H0)[Q_n]
       +int_0^1(1-t)D^2rho(H0+t DeltaH)[DeltaH,DeltaH]dt.  (P2)

Hence |epsilon_rho|<=C_rho,1||Q_n||N+
C_rho,2||DeltaH||N^2/2. The linear Q_n term includes its shifted
deletion contribution. Nothing replaces that term by O(s^4).

## P2. Corrected grid and source-relative boundary regularity

Write bar_theta=theta_*+pi, bar_phi=pi. The actual native grid is
theta_i=theta_*+(i+1/2)s, phi_j=(j+1/2)s, and the deleted index is
(n/2-1,n/2-1). Its position is therefore
(bar_theta-s/2,bar_phi-s/2). Separating the unperturbed raw grid,
the deleted raw row, the surviving real perturbations and the actual
feedback row gives S(18), with no approximation.

If F is any C^1 periodic scalar or Banach-valued integrand, then

 s^2[F(bar_theta,bar_phi)-F(bar_theta-s/2,bar_phi-s/2)]
   =(s^3/2)int_0^1(partial_theta+partial_phi)F
                     (bar_theta-us/2,bar_phi-us/2)du.      (P3)

For the full grid take F=J_delta P_C,Ydelta f_delta^T, in the source
norm being estimated; after c0-projection f_delta^T c0=g. Four angular
derivatives give the periodic quadrature bound
C_Q M_4(F)s^4, where
C_Q=(4pi^2)^-1 sum_(m in Z^2, m!=0)|m|^-4 and
M_4(F)=||(1-partial_theta^2-partial_phi^2)^2 F||infinity.
Indeed its Fourier coefficient at l has norm at most
M_4(F)(1+|l|^2)^-2, and the shifted rule retains exactly l=nm;
the shift only multiplies those coefficients by unit scalars. Absolute
summability, obtained by this same bound, justifies the Fourier summation.

Let W_j be the following bound in C^j of a fixed compact collar K_delta
containing Sigma0 and all Y_u(Sigma0), 0<=u<=a:

 ||Q_n c0||Cj(K_delta)<=W_j
  :=(s^3/2)M_j,1+C_Q M_j,4 s^4
                          +(sqrt(2)+C_zeta)k_j,0 s^8.    (P4)

Here M_j,1 is the C^j(K_delta) norm supremum of the derivative in
(P3), M_j,4 the preceding fourth-derivative bound after c0 projection,
k_j,0 bounds the physical source Poisson column in C^j(K_delta), and
C_zeta bounds the native feedback amplitude divided by s^8. The real
row perturbation sum is the already declared native one. Identical
definitions, with the operator norm from C^3, give a bound W_j^col for
the complete three-column Q_n. The same formula in the original source
norm N defines W_N^col. This includes every term required in (P2).

The constants are available from native 9c's complete inverse, local
boundary regularity and the positive housing-to-collar separation.
For example
P_C,y(x)=partial_nu_y Phi_k(x-y)
 -Lambda_C[Phi_k(x-.)|Gamma](y)
for an observer x outside the housing. The smooth separated loads and
all their fixed observer/source derivatives are estimated by the same
complete outgoing inverse. Indexed physical-area columns have the normal
factor from ac6's pullback formula; their integration Jacobian is counted
once in J_delta. These bounds are not an inverse recovery of a boundary
trace from e.

For clarity one can obtain the needed relative constants without
expanding (P2) to high order. The full-grid estimate, one removed row,
and row/feedback bounds give
||H_n-H0||C3->Cj(K_delta)<=D_j s^2 for s<=1, with a positive
D_j formed from C_Q M_j,4, k_j,0 and the bounded row/feedback masses.
The quotient derivative gives |rho-1|<=C_rho,1 D_N s^2.
Consequently

 ||E_C g-rho H_n c0||Cj(K_delta)<=s^2 A_j,               (P5)

where, for example,
A_j=C_rho,1 D_N||E_C g||Cj+(5sqrt(2)/4)D_j,
using the native rho<5/4. This coarser s^2 estimate includes (P3);
it does not assert an s^4 remainder after removal of the reference row.

Repeat the cap calculation of P1 in C^j(K_delta). If K_0^+,K_1^+,H_K
are the positive native observer constants in Eplus, take
L_j=max(1,k_j,0/K_0^+,k_j,1/K_1^+,H_j/H_K), with
H_j=k_j,0 sum_p |r_p|. Then
||E_C eta_h||Cj(K_delta)<=L_j Eplus. Thus Sfield=W0-U_D obeys

 ||Sfield||Cj(K_delta)<=s^2 A_j+L_j Eplus.                (P6)

The exact normal integral for W0(Y_a x0), whose value at Sigma0 is zero,
bounds its C^j pullback by C_W,j a. Use (6), the actual fixed graph
coordinate bounds, and the estimate e>=c_*s^2ell. For example a valid
constant is

 Z_j=C_chart,j/c_* [A_j/ell+L_j min(eta_angle/32,1/64)
                    +C_W,j(1+eta_angle/16)/(4v0)].        (P7)

C_chart,j includes the finite covariant/coordinate transformations of
the actual wall; the map derivatives needed to form those transformations
are included at their proper orders. This proves ||z||Cj<=Z_j e.
Neither n nor h is changed for a new j. Constants can be large, but
they are constructed from source and forward bounds, not from an
unknown trace divided by its observed norm.

## P3. Complete kernel and the r^4 near-diagonal estimate

As a real map, S_lambda at a point with vector qvec has matrix
qvec qvec^T/(|q|sqrt(|q|^2+lambda^2)). Its eigenvalues are
b_lambda and zero, so ||S||<=1. At q!=0 differentiation of
S=b_lambda P_omega gives
|d b_lambda|<=|dq|/lambda and
b_lambda||dP_omega||<=2|dq|/lambda. The map of qvec is therefore
3/lambda-Lipschitz: integrate its derivative along a straight segment
in R^2, splitting once at zero if needed, and use continuity at zero.
Along a shortest wall geodesic this gives ||S_y-S_x||<=L d(x,y).

The separated Poisson map from L^2(Sigma;C) to X is bounded. Its real
adjoint product has kernel Kvec(x,y) and is self-adjoint and positive.
Expanding [S,[S,O^*O]]=S^2O^*O-2SO^*OS+O^*OS^2 proves S(8).
No implication about its sign is taken from this identity.

Let A=S_x, Delta=S_y-S_x, alpha=Re K_B(x,y), beta=Im K_B(x,y),
and let U=zvec(x), V=zvec(y). The alpha part of D_lambda is

 alpha([Delta,A]+Delta^2).                              (P8)

Since A and Delta are symmetric, [Delta,A] is antisymmetric, and
U^T[Delta,A]U=0. The beta part is

 beta{A^2J-2AJA+JA^2-2AJDelta
                             +J(A Delta+Delta A+Delta^2)}. (P9)

For A=b_lambda P with P a rank-one real orthogonal projection,
PJP=0 and PJ+JP=J, hence the first three terms in braces equal
b_lambda(x)^2 J. This too is antisymmetric.

The exact diagonal K_B(x,x)=||p_x||X^2 is real. Therefore
|alpha|<=P_0^2 and |beta|<=P_0 P_1 d(x,y), by integration of the
kernel derivative along a shortest geodesic. Also
|U|,|V|<=Z_0 e, |V-U|<=Z_1 e d(x,y).
Use V-U in the two antisymmetric pairings. The remaining terms have
norm at most ||Delta||^2 or 4||Delta||+||Delta||^2 as appropriate.
For d<=r_geo this yields precisely

 |U^T D_lambda(x,y)V|<=M_lambda e^2 d(x,y)^2.             (P10)

Finally, for each x,
int_(d<=r) d(x,y)^2 dS_y<=r^2 area(B_Sigma(x,r))<=C_area r^4.
Integrate over x and include the factor 1/2 from S(8). This proves
S(10). The proof uses the actual source regularity (P7), not arbitrary
uncontrolled L^2 boundary data. Its local cancellation survives q=0
because it used the Lipschitz matrix S, not a differentiated phase.

## P4. Exact phase decomposition and the regularization part

Native fact 2c applies to the actual smooth sound-soft outer body B
with the prescribed unit plane and its complete exterior. Its part 3
gives area{|q|<=t}<=C_q t^b: use any one phase in that part, since
{|q|<=t} is contained in the corresponding imaginary-component sublevel
set. This also proves that q=0 has area zero. No class-uniform version
of that estimate is used.

In the moving real frame omega, the kernels of O^*O are Ktilde.
P_lambda z=omega b_lambda^2 u and S_lambda z=omega b_lambda u.
Thus

 Pi_lambda=int int b_lambda(y)^2[
               K_R(x,y)u(x)u(y)+K_I(x,y)v(x)u(y)].        (P11)

The square in S(7) is
int int b_lambda(x)b_lambda(y)K_R(x,y)u(x)u(y).
Symmetrize the first term of (P11) in x,y. The same calculation with
any symmetric cutoff gives S(11). This derivation neither rotates the
observer norm nor deletes its imaginary part.

Put d_beta=1-b_lambda. Since d_beta>=0,
(b_lambda(x)-b_lambda(y))^2<=(d_beta(x)^2+d_beta(y)^2).
Moreover d_beta<=1 and d_beta<=lambda^2/(2|q|^2) when q!=0.
Consequently

 int d_beta^2 |u|<=Z_0e[C_q t^b+area(Sigma)lambda^4/(4t^4)].

Use |Ktilde|<=P_0^2 and int|u|<=area(Sigma)Z_0e. This proves S(12).
Taking t=lambda^(4/(b+4)) for sufficiently small lambda, so that
t<=t_q, gives an explicit rate O(lambda^(4b/(b+4)))e^2. These units
are fixed throughout; a fixed reference unit can equivalently be
inserted into t and lambda.

For the phase term use 1-b_lambda^2<=min(1,lambda^2/|q|^2).
The same split gives the error printed after S(13), of order
lambda^(2b/(b+2))e^2 with t=lambda^(2/(b+2)). The estimate

 ||O S_lambda z-O(omega u)||X
 <=P_0 Z_0e[C_q t^b+area(Sigma)lambda^2/(2t^2)]           (P12)

follows by the triangle inequality for the separated kernel. These
arguments are first identities for bounded measurable functions, via
the kernel integral; no DtN is applied to omega u at its possible
singular phase coordinates. All original densities for finite lambda
and all physical fields in the construction are smooth.

## P5. The real source tail and the actual passive trace

Away from ybar on Gamma, the Poisson column P_C,ybar has zero smooth
Dirichlet trace. For d0(x0)>=r, the whole normal segment in S(14) stays
off its boundary pole. The fundamental theorem of calculus gives

 Re tau(Y_a x0)=t(x0)int_0^1 partial_nu0 Re P_C,ybar
                      (Y_delta x0+u t(x0)nu0)du.         (P13)

Its absolute value is at most t_max N(r). On the complementary patch
use d0<=r without estimating the column by a point mass. Splitting
the exact moment M_1 proves (14). This is why the off-patch term is
present even though the housing source itself is a Dirac mass.

The quantities C_B,C_C in (16) are supplied by the complete fixed-domain
pullback and boundary estimates of ac6/9c on the already used compact
outer paths: respectively compare B_a with B0 and C_delta with B0.
Their proofs differentiate the full coefficients, invert the full
outgoing operator, and then use local boundary estimates for scalar
conormals. No h-uniform inverse of the drilled inner material is
claimed. The current dot product/normal conversions are inside C_B.

At the source point the exact Taylor integral for W0 gives
g(ybar)=-delta q0(xbar)+epsilon_g with |epsilon_g|<=C_g delta^2.
At x=Y_a x0, Im(conjugate(omega(x))q(x))=0. Therefore

 |Im(conjugate(omega(x))g(ybar))|
 <=delta Q_1^0 d0(x0)+delta C_B a+C_g delta^2.            (P14)

Separate tau into real and imaginary parts, multiply by Jbar and
integrate. This proves the first estimate in (16), once M_I is bounded
as in P6. It does not assume a fixed phase for the actual q.

Next E_Cg=W0-U_C wherever the old continuation W0 is defined outside C.
The outgoing difference has trace g and the same full exterior solution
by uniqueness. On the specified normal segments, Taylor integrals give

 W0(Y_a x0)=a f q0+a^2 f^2 int_0^1(1-u)
                     partial_nu0^2W0(x0+uafnu0)du,
 U_C(Y_a x0)=t(x0)q_C(Y_delta x0)
           +t(x0)^2 int_0^1(1-u)partial_nu0^2U_C
                      (Y_delta x0+ut(x0)nu0)du.          (P15)

Subtract these expressions, add and subtract t(x0)q0, and use
a f-t=-delta. The leading term of g_src is -delta q0, and its
remainder is bounded by
t_max C_C delta+t_max^2 M_C,2/2+a^2W_2.
Its phase perpendicular to current q is bounded by this expression
plus delta C_B a. The same calculation for W0 gives the last bound
in (16). Every bound uses physical area on Sigma.

## P6. Exact radiation formula for the imaginary Poisson tail

This step is derived from the accepted complete Green/FF4 mechanism,
not imported from a finite observation-sphere approximation. Let
G_C(x,y)=Phi_k(x-y)-E_C[Phi_k(x-.)|Gamma](y) be the symmetric outgoing
Dirichlet Green function. It solves
(Delta_y+k^2)G_C(x,y)=-delta_x(y). For distinct exterior x,y apply
the second Green identity to G_C(x,.) and conjugate(G_C(y,.)) on the
exterior, with small balls removed about their poles and then sent to
zero. The housing term is zero. The source terms give
G_C(x,y)-conjugate(G_C(x,y)). The outer sphere term, using the FF4
normalization, tends to

 (2ik/(16pi^2)) int_S2 F_Gx(omega')conjugate(F_Gy(omega'))domega'.

Thus
Im G_C(x,y)=kappa int F_Gx conjugate(F_Gy).
The separated far-field Green representation from native 9c identifies
F_Gx(omega')=U_C^(-omega')(x). All sphere modes are retained.
The identity also implies that this Hermitian integral is real.

Differentiate in the material normal at y on Gamma. Smooth boundary
regularity for these indexed test fields, and their full uniform
omega' bounds, justify that limit. The left side becomes
Im P_C,y(x), with the physical-area column and no second area factor.
The right side becomes S(15). This also explains directly why its
imaginary part has no boundary delta singularity: its housing trace in
x is zero and its derivative is a smooth integral of complete test
fields. In particular this formula is valid even as x approaches the
same housing point; the singular real Poisson part has already canceled.

Since U_C^(-omega') vanishes on Gamma,

 U_C^(-omega')(Y_a x0)=t(x0)int_0^1 partial_nu0
       U_C^(-omega')(Y_delta x0+ut(x0)nu0)du.

Cauchy-Schwarz in omega' and the stated G_1,Q_bar give S(15)'s M_I
bound. All relevant test loads exp(-ik omega'.x) and their fixed
derivatives are bounded on the compact truncated exterior; native
9c/ac6's complete inverse and boundary regularity bound G_1,Q_bar.
This is a mathematical kernel representation. It does not change the
single physical incident plane producing z, q, c_h or eta_h.

## P7. Both source slots, all errors, and the same optical subtraction

Combine H0c0=E_Cg, (3), and W0=U_C+E_Cg to obtain exactly

 z_n=(1-rho)g_src+rho s^2 d_src-rho Tr(Q_n c0)-W0|Sigma.

With (P2) and (P15) this is S(20). For each j a direct full price for
its error is

 ||epsilon_z||Cj(Sigma)
 <=s^2|rho-1|||d_src||Cj+|epsilon_rho|||g_src||Cj
       +|rho|C_chart,j W_j+a^2 W_j^W+C_chart,j L_j Eplus, (P16)

where W_j^W bounds the exact w2/a^2 Taylor integral and its pullback
derivatives. The constants of (P16) are finite and independent of a
new n or h choice; they are not asserted to meet a new relative budget.
Both (P4) and (P2) contain the shifted-deletion s^3 term.

Define, for real traces u_v=Re(conjugate(omega)v),
v_v=Im(conjugate(omega)v), the bilinear phase form
B_phase(v,w)=int int K_I(x,y)v_v(x)u_w(y). Then the EXACT expansion is

 J_phase=s^4 B_phase(zeta,zeta)
      +s^2[B_phase(zeta,epsilon_z)+B_phase(epsilon_z,zeta)]
      +B_phase(epsilon_z,epsilon_z).                    (P17)

The identical expansion holds with a symmetric spatial cutoff. Also

 A_lambda=s^4||O S_lambda zeta||X^2
  +2s^2(O S_lambda zeta,O S_lambda epsilon_z)_R
                             +||O S_lambda epsilon_z||X^2. (P18)

These expansions establish the exact same s^4 scale in S(21). They do
not treat the leading passive factor, the spent path or a/s^2 as free
parameters. The formulas remain true at the one old positive h. In
particular, calling epsilon_z small without its full price (P16) would
not settle the leading sign even if its errors were negligible.

For completeness reconstruct the optical identity of the comparison
field without assigning it a fictitious wall. Native edce/be009 give,
for V=E_C u and smooth complex u,

 int_Gamma u conjugate(q_C)dS
       =F_V(d)-2i kappa<F_C,F_V>_L2,
 int_Gamma u q_C dS=4pi V^infinity(-d).                 (P19)

For atomic u approximate by smooth physical-area bumps. Both identities
pass through their smooth separated far-field kernels and smooth q_C.
No product of two singular traces or Dirac DtN energy is formed.
For V_n=H_n c0, the native measures mu_n,j are real. Hence
int conjugate(sum_j c0,j mu_n,j)q_C=c0^* b_n. Taking imaginary parts
in (P19) gives

 Im F_Vn(d)-2kappa Re<F_C,F_Vn>=-Im(c0^* b_n).

The real rho in (3) therefore satisfies
rho[-Im(c0^*b_n)]=kappa rho^2||F_Vn||_L2^2.
The actual U_C obeys Im F_C(d)=kappa||F_C||_L2^2. Expanding
F_n=F_C+rho F_Vn proves this same optical identity for F_n.
Subtract it from the actual identity for F_D=F_n+F_r to get (23).

Pointwise P_lambda and I-P_lambda are real contractions. Their
transpose on the scalar kernel w_R produces chi_R^P,chi_R^D in S(24),
so |chi_R^D|<=|w_R|. Fubini gives
(v_R,D_lambda T eta_h)_R=Re I(A_R^D).
Every source derivative differentiates tau_y only, so

 ||D_y^j A_R^D||infinity
 <=sup_y int_Sigma ||p_x||X |D_y^j tau_y(x)|dS_x.         (P20)

These prices are uniform in lambda. They are not profile derivatives
on Sigma. Since z=z_n-T eta_h, the first equality in (24) follows by
Pi=e^2-(R,D_lambda z)_R and then subtracting alpha l_n. Taking absolute
values with (22)-(23) proves its final bound, including the quadratic
kappa Eplus^2. Alpha=0 shows that this price is no worse than the old
one. No strict improvement is asserted. The linear moment in (24)
keeps (5), so it retains the third coefficient and every mass/spread.

## P8. Honest comparison at the old instance and failed sign attempts

Here is the complete positive localization price actually produced by
P5-P6. Denote the three right sides of (16) by D_perp,G_perp,W_perp.
Let W_0^Sigma=C_chart,0 W_0 from (P4). Then

 p_perp(z)<= |rho|s^2 D_perp+|1-rho|G_perp
       +|rho|area(Sigma)W_0^Sigma+W_perp
       +area(Sigma)C_chart,0 L_0 Eplus.                  (P21)

Divide this stated upper bound by the ALREADY PAID c_*s^2ell from (6),
and call the result B_loc. This defines a positive source/forward
constant, not a constant obtained by dividing an unknown trace by e.
Its dependence on the old n,h and on the source-patch radius r is fully
displayed. In particular it contains

 |rho|Jbar delta Q_1^0
 [rM_0+diam(Sigma0)t_max area(Sigma)N(r)]/(c_*ell),        (P22)

as well as the full imaginary-kernel term
|rho|Jbar|g(ybar)| kappa t_max area(Sigma)G_1 Q_bar/(c_*ell),
the passive G_perp term, the spent-field term, and the exact s^3/s^4/s^8
and positive-h error terms of (P21). These are the physical source
terms that survive the localization bound. No chosen value of r is
proved to make their sum small enough at the frozen instance.

To record an honest comparison with the square, put
T=O(i omega v), H=O(omega u). Then R=H+T, ||T||X<=P_0 B_loc e,
J_phase=(T,H)_R and ||H||X>=e-||T||X. The exact regularized comparison
is additionally priced by (P12) and S(12). IF P_0 B_loc<1, the bound
would give
||H||X/e>=1-P_0 B_loc and
|J_phase|/||H||X^2<=P_0 B_loc/(1-P_0 B_loc).
This is ONLY an audit of what the computed upper certificate would
need to pay. It is not a new assumption or the advertised advance.
No such strict comparison is derived from the old qualifications.
When P_0 B_loc>=1, the same bound supplies no positive lower bound for
the square. One cannot use it to divide by a supposedly known positive
constant. In particular A_lambda is nonnegative; this packet does not
establish a quantitative positive lower bound for it at a chosen lambda.

Two direct attempts can now be assessed without generic matrix algebra:

1. Localize the actual double commutator in wall-pair distance. The
   source-relative C^1 estimate really pays the near term as r^4e^2.
   The complement still contains the actual separated phase product
   in (21). Shrinking r shrinks the controlled piece, not that complement.
   The amplitude-difference part can be made small by (12), but the
   limiting (13) has no extra lambda factor.
2. Localize the actual housing point source before observing it. The
   complete Green identity prices its imaginary tail and the fundamental
   theorem of calculus prices its real off-patch tail. The same estimates
   price the passive and spent traces in (16). At the frozen delta their
   comparison is exactly (P21)-(P22), and is not paid by (6). Its leading
   signed value is (21), with source order s^4 just like (P18).

The fixed original-f angle from ac6 is a pairing of R with a different
complete observation. It supplies e>0 and its own paid descent, but none
of its inequalities identifies (21) with that angle. The exact physical
optical subtraction removes one specified component of eta_h; it leaves
the linear source moment (24) and does not change the leading phase
coefficient in (21).

We also tested whether this analysis supplied an actual failure witness:
it does not determine the sign of (21), and none of the positive prices
is a lower bound for its magnitude. A vanishing or favorable weighted
phase is consistent with the recorded estimates. Replacing the physical
source or incident wave to manufacture a negative example is forbidden
and was not done. Thus the witness test is INCONCLUSIVE, not refuted.
No general physical obstruction follows from either failed comparison.

Further unsigned refinement of this same localization certificate is
not recommended without new actual source information. A useful further
step would have to value the signed leading phase (including its linked
passive/spent terms) or the optical-subtracted physical moment at the old
parameters. This is a task recommendation, not an automatic successor.

## P9. Correct derivative orders and split-only second variation

For fixed j, put Q_j=||q||Cj, let D_j bound the order-j derivatives of
|q|^2 through their finite product sums, and set
V_0(lambda)=lambda^-2,
V_j(lambda)=lambda^-2 sum_(r=1)^j binom(j,r)D_r V_(j-r)(lambda).
Differentiating d_lambda d_lambda^-1=1 proves these reciprocal bounds.
With N_j=sum_(r=0)^j binom(j,r)Z_r Q_(j-r), a valid B_j(lambda) is
the finite-atlas maximum of
sum_(r=0)^l binom(l,r)N_r V_(l-r)(lambda), 0<=l<=j,
including the covariant/coordinate factors. This proves the profile
bound in S6 and retains all rational q derivatives.

Extend m_lambda nu_B by a fixed cutoff in a current-wall collar smaller
than one quarter of its reach and one quarter of its distance to D.
For a hypothetical multiplier t_trial, the global map I+t_trial V is
invertible if |t_trial|||DV||infinity<1/2, and separation persists if
|t_trial|||V||infinity<gap/4. Higher inverse derivatives follow by
differentiating Phi o Phi^-1=I, multiplying the highest derivative by
(I+t_trial DV)^-1 and retaining all lower terms. A C^j displacement/
inverse bound uses map C^j and the C^1 reserve. The formula
nu_new=D Phi^-T nu/|D Phi^-T nu| and the area formula
det(D Phi)|D Phi^-T nu| depend on one map derivative, so C^j normals/
area need C^(j+1) map/profile data. Curvature differentiates the normal
once more and needs C^(j+2). The actual field and conormal prices use
their additional boundary regularity orders from native 9c. The old
C^6 response chart reserve is a separate inequality, not supplied by
small lambda or by a dual-source estimate. No t_trial is selected.

For precision about the inherited R4 terminology, along the OLD path
write the pulled phase density as j(u)=j^S(u)+j^W(u), where
Sfield=W0-U_D is fixed, and the second summand is the contribution of
-W0|Sigma_u. Let K_u denote the full changed observer/phase-density
map specified in S6, defined first on smooth densities. With
H0=div_Sigma0 nu0, the full first conormal derivative is
q1=-Lambda_0(q0 f)-H0 f q0 by native 9c's actual shape formula.
The old Dirichlet condition and its tangential derivatives imply
partial_nu0^2 W0=-H0 q0 at Sigma0. Hence
W0(Y_u)=u f q0-u^2 H0 f^2 q0/2+O(u^3),
q_u(Y_u)=q0+u q1+O(u^2), and J_area,u=1+u H0 f+O(u^2).
In -J_area,u Im(W0(Y_u) conjugate(q_u(Y_u))), the order-u product
and the curvature-only order-u^2 products are real. The remaining
order-u^2 coefficient is -f Im(q0 conjugate(q1)), which equals
-f Im(conjugate(q0)Lambda_0(q0 f)). Thus j^W(0)=0, (j^W)'(0)=0 and
(j^W)''(0)/2=c_f^W=-f Im(conjugate(q0)Lambda_0(q0 f)).
For the source part, set j_0=j^S(0), C_f(z_0)=(j^S)'(0),
and T^S(u)=K_u j^S(u). The product rule, with every area and Poisson
derivative inside K_u, gives exactly

 (K_u j(u))''|0/2
  =K_0 c_f^W+[K_0''j_0+2K_0'C_f(z_0)+K_0(j^S)''(0)]/2.

This defines the terms mentioned in S6 and shows why the old-field
coefficient is only a split contribution. No nonvanishing of the total
coefficient is used here. Any DtN form of K'_u is first an identity on
smooth j, involving -f Lambda_u, the rational-q derivative and the
physical-area derivative. An extension to rough densities is by the
complete separated observer kernel after those terms are combined;
it is not an L^1 boundary DtN assertion. This incorporates all three
PRICE4 review corrections without changing the preserved old packets.

## P10. Status

The result is a source-specific localization calculation and a precise
failed comparison, at one already qualified output. The requested
positive canonical sign and the alternative actual source witness are
both open. There is no mathematical computation, new seed, physical
step, native submission, actor, Goal operation or automatic successor.
All new mathematics remains within this one author proof attempt.
