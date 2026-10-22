# Complete actual phase-source separation and its two-wall response

AUTHOR / UNVERIFIED. One whole candidate prepared by max, controlled round37.
No native review or acceptance is asserted.

## 1. Original pair and conventions

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open sets D_-,D_+ in R^3, with closure(D_-) compactly contained in D_+.
Each material is path connected; each complete boundary Gamma_± is compact,
smooth, embedded, one-sided and connected; each own exterior
G_±=R^3\closure(D_±) is connected. Let p(x)=exp(ik d.x), with coefficient
exactly one. Let U_±=p+s_± solve (Delta+k^2)U_±=0 on their complete own
exteriors, vanish on their complete boundaries, and have outgoing s_±.
Assume equality of their complete complex far fields in the convention
s_±(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2).

Set Omega=D_+\closure(D_-), L=Delta+k^2, U=U_-, and
q=partial_nu- U, r=partial_nu+ U. The normals nu_± point out of the
corresponding materials. Thus the shell-outward normal is -nu_- on
Gamma_- and +nu_+ on Gamma_+. The accepted actual-field entrance gives
U smooth on closure(Omega), LU=0 and U=0 on both complete walls.
All shell components are included.

Put rho=|U|, Z={x in Omega:U(x)=0}, J=Im(conjugate(U)grad U), and
alpha=J/rho^2 on Omega\Z. The phase variable theta means U/rho in S^1;
expressions periodic in theta never require a global real argument.
Let R be the regular interior nodal-sheet locus: points of Z near which
Z is an embedded analytic hypersurface and grad U is nonzero.
On any oriented local sheet put a_R=partial_nR U and theta_R=arg a_R.
The expressions below involving both theta_R and theta_R+pi are independent
of the sheet orientation. The locus R may be empty. Put

    w=1_(Omega\Z) rho|alpha|^2,       dA_x=w dx,
    A0=int_Omega w,                 M0=int_Omega rho,
    M2=int_Omega rho^2,              E2=int_(Omega\Z)rho^2|alpha|^2,
    Rmax=max_closure(Omega)rho,
    B_amp=||q||_L1(Gamma-)+||r||_L1(Gamma+)+2int_R |a_R|dH^2.

Here H^2 is two-dimensional Hausdorff measure. Zero-weight phase expressions
are assigned zero. Every volume/surface measure is Euclidean.
The notation delta_Gamma means surface area measure on Gamma regarded as
an ambient distribution, multiplied by its displayed density.

The complex inner product (v,z)_A=int conjugate(v)z dA_x is antilinear
in its first slot. Let

    E={e in H_0^1(Omega;C):Le=0 weakly},

the entire Dirichlet eigenspace, and let P_E^A be its weighted orthogonal
projection, whose existence is part of the conclusion. H_0^1 is the
closure of compactly supported smooth functions. H^-1(Omega) denotes
its dual with the gradient norm. H^-1(R^3) uses the usual full H^1 norm.
Distributional source pairings, when written F(h), are complex bilinear
and extend the integral int f h; complex conjugation is displayed explicitly.

## 2. Complete amplitude law and angular density

The zero extension of rho has the finite positive distributional source

    nu=L rho=w dx+2|a_R|H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,
    nu(R^3)=k^2 M0,       A0+B_amp=k^2 M0.                 (2.1)

It has no additional mass at interior exceptional zeros or either
wall-critical set. One has A0,E2,Rmax,B_amp>0.

For every smooth complex 2pi-periodic h, define V_h=rho h(theta) in
Omega\Z, zero on Z and outside Omega. It is compactly supported Lipschitz,
lies in H_0^1(Omega), and obeys on R^3

    L V_h=(h+h'')(theta)w dx
       +|a_R|[h(theta_R)+h(theta_R+pi)]H^2|R
       +|q|h(arg q)dS_Gamma-
       +|r|h(arg r+pi)dS_Gamma+.                          (2.2)

This is the full signed measure, including both complete walls.

Define positive measures A,M,W on the phase circle by

    int h dA=int_Omega h(theta)w dx,
    int h dM=int_Omega h(theta)rho dx,
    int h dW=int_R |a_R|[h(theta_R)+h(theta_R+pi)]dH^2
              +int_Gamma- |q|h(arg q)dS
              +int_Gamma+ |r|h(arg r+pi)dS.

Write A_j=int exp(ij theta)dA, M_j=int exp(ij theta)dM and W_j likewise
for every integer j. Then

    (1+partial_theta^2)A=k^2 M-W,
    (1-j^2)A_j=k^2 M_j-W_j.                              (2.3)

In particular the j=+1 and j=-1 equations are the two compatibility
conditions k^2 M_j=W_j; no division at these indices is made.

The measure A has the continuous density

    a(theta)=(2pi)^-1 sum_(j in Z) A_j exp(-ij theta),

where the series converges absolutely and uniformly. Set

    Lambda_-=E2/Rmax,
    Lambda_+=(3/2)A0+3k^2 M0.

At every theta,

    0<Lambda_- <=2pi a(theta)<=Lambda_+<infinity.         (2.4)

The exact stronger conserved-current law behind the lower bound is

    phase_*(rho^2|alpha|^2 dx)=E2 dtheta/(2pi),
    E2=k^2 M2-||grad rho||_L2(Omega)^2.                  (2.5)

All constants concern this fixed actual field and geometry.

## 3. Whole eigenspace annihilation and the infinite nonlinear source constraint

Let I={m in Z:m odd, |m|>=3}. For m in I put

    g_m=exp(im theta), V_m=rho g_m, f_m=w g_m,
    a_m=m^2-1,
    q_m=|q|exp(im arg q), r_m=|r|exp(im arg r),
    B_m=int_Gamma- conjugate(p)q_m-int_Gamma+ conjugate(p)r_m.

Then the zero extensions of f_m lie in L^1(R^3) intersect H^-1(R^3), and

    L V_m=-a_m f_m+q_m delta_Gamma- -r_m delta_Gamma+,
    int_Omega conjugate(e)f_m=0 for every e in E,
    b_m:=B_m/a_m=int_Omega conjugate(p)f_m.              (3.1)

No resonance, spectral sign, negative odd mode, source zero or wall is
deleted. The weighted norm is positive definite on the entire finite
dimensional E.

Let T be the space of all phase pullbacks F(theta), with
F in L^2(S^1,A), regarded as a subspace of L^2(Omega,A_x). Then

    T is closed,  E intersect T={0},  E+T is closed,
    p notin E+T,
    delta_A^2:=dist_A(p,E+T)^2>0.                        (3.2)

The full space T is not asserted orthogonal to E. For any complete basis
phi_1,...,phi_N of E define

    u=(I-P_T)p, v_i=(I-P_T)phi_i,
    K_ij=(v_i,v_j)_A, c_i=(v_i,u)_A,
    beta=K^-1 c, e_*=sum_i beta_i phi_i.

Here P_T is the orthogonal projection onto T. K is positive definite and

    delta_A^2=||u||_A^2-c* K^-1 c.                       (3.3)

Put p0=p-P_E^A p and C_p^A=||p0||_A^2>0. For clarity its finite regression
is C_p^A=A0-t*G^-1 t, where G_ij=(phi_i,phi_j)_A and
t_i=(phi_i,p)_A. The exact infinite angular Gram is

    H_mn=(g_m,g_n)_A=A_(n-m),   m,n in I.
    Lambda_- Id <= H <= Lambda_+ Id,
    ||H^-1|| <= Rmax/E2.                                (3.4)

It is a bounded positive invertible operator on ell^2(I).
The synthesis S c=sum_m c_m g_m has closed range H_phase in L^2(A_x);
it is orthogonal to the entire E and is contained in T.
All cross entries are retained. Since n-m is even, (2.3), including its
sheet and wall terms and the zero moment, supplies every entry; the
undetermined kernel moments A_+1,A_-1 do not occur as these differences.

The row b=(b_m) lies in ell^2(I), and

    b H^-1 b*=||P_Hphase p0||_A^2
             <=C_p^A-delta_A^2<C_p^A.                  (3.5)

For every finite subset I0 of I the same statement is

    C_p^A-b_I0 H_I0^-1 b_I0*
      =dist_A(p,E+span{g_m:m in I0})^2>=delta_A^2.        (3.6)

Finite Galerkin values along any increasing exhaustion of I converge to
the value in (3.5). This is a fixed-pair uniform gap over all finite mode
sets, and an inverse only of the angular test Gram.

Every quantity retains the original source. With
Phi_k(x)=exp(ik|x|)/(4pi|x|),

    U=p-int_Gamma- Phi_k(x-y)q(y)dS_y,
    r(x)=ik(d.nu_+(x))p(x)
             -int_Gamma- partial_nu+(x)Phi_k(x-y)q(y)dS_y. (3.7)

In particular the incident term inside r is not removed.

## 4. Bounded separator and its complete weak conormal

Set

    psi=(I-P_T)(p-e_*),     f_sep=psi w on Omega, zero elsewhere.

It is a bounded phase-space residual:

    ||psi||_A^2=delta_A^2,
    ||psi||_Linf(A_x)<=2(1+||e_*||_Linf(Omega)),
    int conjugate(p)f_sep=delta_A^2,
    int conjugate(e)f_sep=0 (e in E),
    int conjugate(F(theta))f_sep=0 (F in L^2(A)).         (4.1)

The zero extension f_sep is a fixed L^1 intersect H^-1(R^3) volume source,
with

    ||f_sep||_L1<=||psi||_infty A0,
    ||f_sep||_H^-1(R^3)<=||psi||_infty ||nu||_H^-1(R^3).  (4.2)

This fixed full-space functional induces a canonical bounded functional
F_sep on H^1(Omega), agreeing with int f_sep h for its volume
representatives. It is independent of the H^1 extension chosen for h.

Use the complete real L^2-orthonormal Dirichlet basis eta_j with
eigenvalues lambda_j>0. There is a unique z in H_0^1(Omega) with Lz=f_sep
and zero ordinary L^2 projection on E. It is

    z=sum_(lambda_j!=k^2)
          F_sep(eta_j)/(k^2-lambda_j) eta_j,             (4.3)

converging in H_0^1. Every coefficient with lambda_j=k^2 vanishes by (4.1);
the ordinary spectral complement differs from the weighted projections.

For gamma h the complete trace of h in H^1(Omega) define the bilinear
weak shell-outward conormal by

    N_z(gamma h)=F_sep(h)
              +int_Omega [grad z.grad h-k^2 z h].        (4.4)

It depends only on the trace, belongs to H^-1/2(partial Omega), and uses
the specified full H^1 source functional. Its two restrictions are written
as partial_nu+ z on Gamma_+ and -partial_nu- z on Gamma_-.
For the original plane,

    <partial_nu+ z,conjugate(p)>_Gamma+
       -<partial_nu- z,conjugate(p)>_Gamma-
       =delta_A^2>0.                                   (4.5)

The full-space source value on conjugate(p) means its value on
chi conjugate(p) for any smooth compact chi equal to one near
closure(Omega); it is independent of chi. Thus (4.5) retains a nonzero
complete two-wall response, including the source's precise extension.

## 5. Exact high-mode domain loss

Let G_D=(-Delta_D,Omega)^-1 be the positive variational Dirichlet inverse,
let lambda_1>0 be its bottom eigenvalue, and use the gradient-dual
H^-1(Omega) norm. For every m in I,

    ||V_m||_2^2=M2,
    ||grad V_m||_2^2=k^2 M2+a_m E2,
    a_m^2 ||f_m||_H^-1(Omega)^2
       =a_m E2-k^2 M2+k^4 (V_m,G_D V_m)_L2,             (5.1)
    0<=(V_m,G_D V_m)_L2<=M2/lambda_1,
    |m| ||f_m||_H^-1(Omega) -> sqrt(E2).                (5.2)

The map c -> sum_m c_m f_m is compact and injective from ell^2(I)
to H^-1(Omega), and is not bounded below. Its series also converges in
L^1(Omega), to w times the angular synthesis S c, with the same
distributional limit. Thus the bound in (3.4) cannot be transferred to
the H^-1 norm of these actual loads.

## 6. Two radial profiles in both kernel phase channels

Define

    H_R(t)=t^2/(1+t^2),      H_G(t)=1-exp(-t^2),  t>=0.

For i in {R,G}, epsilon>0 and sigma in {+1,-1}, let U_sigma=U for
sigma=+1 and U_sigma=conjugate(U) for sigma=-1, and put

    h_i=H_i(rho/epsilon),
    V_bulk,i,sigma=h_i U_sigma,
    V_layer,i,sigma=(1-h_i)U_sigma.

These are smooth on the full closed shell, zero on both walls. The bulk
has zero complete conormal, while the layer has q,r when sigma=+1 and
conjugate(q),conjugate(r) when sigma=-1.

Set t=rho/epsilon and let primes denote derivatives of the profiles.
Off Z their complete bulk forcing is

    L V_bulk,i,sigma=exp(i sigma theta)[
       (2H_i'(t)+t H_i''(t))|grad rho|^2/epsilon
       +rho t H_i'(t)(|alpha|^2-k^2)
       +2i sigma t H_i'(t)grad rho.alpha].              (6.1)

The layer forcing is its negative inside Omega. In (6.1),

    2H_R'+tH_R''=2t(3-t^2)/(1+t^2)^3,
    tH_R'=2t^2/(1+t^2)^2,
    2H_G'+tH_G''=2t(3-2t^2)exp(-t^2),
    tH_G'=2t^2 exp(-t^2).

The smooth field formulation extends these equations through every zero.
In particular their mixed imaginary term is retained and no division by
sigma^2-1 is made.

For the antilinear-first form
Q(v,z)=int grad conjugate(v).grad z-k^2 int conjugate(v)z, define

    E_ij(epsilon)=int_Omega rho^2 grad h_i.grad h_j,
    c_ij=int_0^infinity t^2 H_i'(t)H_j'(t)dt,
    B_sing=2|a_R|H^2|R+|q|dS_Gamma-+|r|dS_Gamma+.

For each sigma and i,j in {R,G}, the exact full correlation is real:

    Q(V_bulk,i,sigma,V_bulk,j,sigma)
      =Q(V_layer,i,sigma,V_layer,j,sigma)=E_ij,
    Q(V_bulk,i,sigma,V_layer,j,sigma)=-E_ij.             (6.2)

The possible current contribution vanishes by a proved integral of
div J; it is not removed pointwise. The opposite-channel correlations
are retained by the exact formula

    Q(V_layer,i,sigma,V_layer,j,-sigma)
      =int_Omega conjugate(U_sigma)^2 grad h_i.grad h_j; (6.3)

no positivity or vanishing is asserted for (6.3).

As finite measures on R^3, with volume densities zero outside Omega,

    epsilon^-1 rho^2 grad h_i.grad h_j dx
                       -> c_ij B_sing.                 (6.4)

This is weak convergence against all continuous compact tests, with

    c_RR=pi/8, c_GG=3sqrt(pi)/(8sqrt(2)),
    c_RG=c_GR=4int_0^infinity
                       t^4 exp(-t^2)/(1+t^2)^2 dt.

The matrix C=(c_ij) is strictly positive definite. Consequently

    epsilon^-1 [E_ij(epsilon)] -> B_amp C.              (6.5)

For either sigma the layers tend strongly to zero in H_0^1 and satisfy
||V_layer,R,sigma||_infty<=epsilon/2 and
||V_layer,G,sigma||_infty<=epsilon/sqrt(2e).
Their quotients by sqrt(epsilon) are bounded in H_0^1 and tend to zero
in L^2, with the nonzero energy concentration (6.4).
The bulk fields tend to U_sigma in H_0^1.

Define the fixed signed wall source
mu_+=q delta_Gamma- -r delta_Gamma+, mu_-=conjugate(mu_+).
With tildes denoting zero extension of functions,

    L V_tilde_layer,i,sigma
           =1_Omega L V_layer,i,sigma+mu_sigma,
    1_Omega L V_layer,i,sigma -> -mu_sigma in H^-1(R^3),
    1_Omega L V_bulk,i,sigma -> mu_sigma in H^-1(R^3).   (6.6)

In contrast, L V_layer,i,sigma tends to zero in H^-1(Omega).
Thus the original complete wall sources survive the change of domain.
The fixed separator satisfies

    |int conjugate(V_layer,i,sigma)f_sep|
                          <=C_i epsilon ||f_sep||_L1,  (6.7)

so those pairings also vanish after division by sqrt(epsilon).

## 7. Scope of the conclusion

Equations (2.1)--(6.7) are one actual-field nonlinear source and response
structure for the original strictly nested pair. They preserve every shell
component, both original complete walls, the full resonant eigenspace,
and the prescribed k,d,p. They assert neither an inverse for physical
matching nor an additional incident datum. They give no bound uniform
over obstacle pairs.

An independent original-source restriction contradicting the entire
conormal value (4.5), or violating (3.5), is not supplied. The radial
correlation (6.5) controls B_amp; it does not control the same separator
fee delta_A^2. No original matching pair is constructed or excluded, and
no general N/X/CB/SC uniqueness or novelty conclusion is asserted.
