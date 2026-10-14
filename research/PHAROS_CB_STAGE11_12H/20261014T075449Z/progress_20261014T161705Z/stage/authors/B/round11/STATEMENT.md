# Simple-C endpoints: complete smooth resonance and actual two-source rank transfer

Author stage11r2b. Activation 20261014T075449Z, controlled round11.
PHAROS. AUTHOR_UNVERIFIED whole clarification; no native call this round.
The B10 mathematical statement is unchanged. Both complete proof bodies,
the full inherited-source appendix and the equation-level reconstruction
in Section 14 belong to this same object. B10 remains natively rejected.
This is a scoped intermediate result; general N/X/CB/SC remain OPEN.

## 1. Original physical setting and the fixed interval

Fix k>0 and d in S^2 and retain the coefficient-one plane
p(x)=exp(ik d dot x). For i=1,2, let D_i be nonempty bounded open
obstacles with path-connected materials, connected complete compact
embedded one-sided C-infinity walls Gamma_i and connected own exteriors
G_i=R^3 minus closure(D_i). The actual sound-soft fields U_i=p+s_i are
locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout their
own G_i, vanish on the whole Gamma_i, and have outgoing s_i. Use
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2). Assume F_1=F_2 and
let E be the unbounded component of G_1 intersect G_2.

Let an exposed smooth embedded closed orthogonal intersection curve
gamma lie in Gamma_1 intersect Gamma_2 intersect boundary(E). The normals
nu_i point from material to own fluid. Orient arclength s by
T=gamma'=nu_1 cross nu_2, put e_1=nu_2,e_2=nu_1, and define

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+...,
    f_2=e r^2+f r^3+g r^4+d_2 r^5+... .

All Taylor factorials are included. Every higher actual coefficient is
retained in the finite recipes below. The d_i here are wall coefficients.
Set delta=b+f, K=x^2+y^2 and

    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+xa'-ye',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=K C/4-(2ae+b)k^2+(-ax''+ey'')/4
                              +(xy''+yx'')/8+5x'y'/24.

Assume tau=0 on I=(-eta,0), tau is nonzero at points arbitrarily close
on the positive side, C(0)=0 and c1=C'(0)!=0. Choose eta so C is nowhere
zero on I, and FIX THIS I before defining any least degree or phase rank.
The positive-side zero set can have an adjacent component, accumulating
components, or additional zero intervals. No finite-order zero of tau is
assumed. Equal data imply delta=0 on I and tau,delta are flat at0.

Set h=1-xX-yY, W=sqrt(h)U in the common exposed jet, H_l=Im(X+iY)^l,
C_l=Re(X+iY)^l. Let z_l for positive even l be the top H_l coefficient
of the homogeneous normal section W_l, using the harmonic-free inverse
specified in PROOF.md. These are smooth actual jet coefficients. Let n
be the least complex section degree nonzero on I. It is positive even,
W_n=A H_n with A=z_n, and W_l=0 on I for l<n. These lower sections are
flat at0 but may be nonzero on the positive side.

## 2. Smooth singular equation and the entire resonance

For every positive even r define

 E_r=(r+1)(r+3)B+(r+1)D'/2+V,
 L_r u=C u''+[C'+(r+2)D]u'+E_r u,
 M_r=-(r+2)D(0)/c1,  kappa_r=r(r+4)/[(r+1)(r+3)].             (S1)

All scalar domain statements concern smooth one-sided germs at0 satisfying
L_r u=H on the negative punctured interval, where H is a specified smooth
germ. They do not assert a PDE extension through material. For a smooth
function v use v_j=v^(j)(0)/j!. Write C_0=0,C_1=c1 for scalar Taylor
coefficients only in the following recurrence; this scalar C_0 is not
the harmonic polynomial C_0=1.

The complete Taylor equations, for j>=1, are

 c1*j*(j-M_r)u_j+F_(r,j)=0,
 F_(r,j)=sum_(l=0)^(j-1)
   [j*l*C_(j+1-l)+(r+2)*l*D_(j-l)+(E_r)_(j-1-l)]u_l-H_(j-1),
 (E_r)_p=(r+1)(r+3)B_p+(r+1)(p+1)D_(p+1)/2+V_p.           (S2)

For M_r not a positive integer, u_0 is arbitrary and (S2) determines
all later coefficients; each u_0 gives exactly one smooth germ solution.
This includes the repeated indicial root M_r=0 and negative integers.
For M_r a positive integer, first solve (S2) for 1<=j<M_r. Existence
then requires the WHOLE finite equation F_(r,M_r)=0. If it holds,
u_(M_r) is an independent free real or complex constant; all later
coefficients are determined, and every such compatible choice gives
exactly one smooth germ solution. No logarithmic solution is admitted
to this smooth domain. No analytic Frobenius convergence is assumed.

For homogeneous H=0, put rho_r=F_(r,M_r) for the recursive choice u_0=1
when M_r is positive integral. The real smooth kernel has dimension two
exactly when M_r is a positive integer and rho_r=0. Otherwise it has
dimension one. If M_r is positive integral and rho_r!=0, its nonzero
solutions have order M_r; in every other one-dimensional case they have
order0. In the two-dimensional case it has a basis h_0,h_M with
h_0(0)=1, (h_0)_(M_r)=0, h_M=s^(M_r)(1+O(s)). All nonzero solutions
have finite order0 or M_r. In particular there is no nonzero smooth
flat homogeneous solution. For flat H there is exactly one flat
particular solution, and all smooth solutions are it plus the full
homogeneous kernel. These are scalar statements only.

More explicitly, in the positive integral case the forced resonance is
rho_r u_0+sigma_r(H)=0, where sigma_r(H) is obtained by setting u_0=0
and applying the finite recursion (S2) through j=M_r. If rho_r!=0 it
fixes u_0; if rho_r=0 it requires sigma_r(H)=0. In either admissible
case u_(M_r) remains free. This retains all source derivatives, not only
H_(M_r-1) or the highest geometric coefficient.

Every actual even coordinate satisfies (S2) with the ENTIRE source

    H_r=-G_r/kappa_r,                                      (S3)

at the level of endpoint Taylor coefficients. In fact the exact equation
L_r z_r=H_r holds on I. Here G_r is constructed
in PROOF.md from all earlier coordinates by the full undivided PDE,
both wall substitutions and the cosine-defect row operation. Formula
(S3) is not an unnamed error term. At the leading r=n, H_r is flat;
on I, L_n A=0 exactly. At later r the source generally has nonzero
Taylor coefficients, which must be retained in F_(r,M_r). A failed
resonance at a later degree restricts its already forced data; it does
not authorize removal of an earlier resonant constant.

## 3. Exhaustive actual leading alternatives

There are two actual real phases from the original unit plane. On this
fixed I their first coefficient image either has rank two at n, or one
constant phase rotation gives two different finite even origins n<m.
Both latter leading coefficients solve their own homogeneous equations
L_n A_n=L_m A_m=0 on I. Each therefore has finite endpoint order0 or its
own positive integral M_r, with the resonance rule above. Different
origins are retained; there is no claim that they must share a root,
a nonzero endpoint value, or a common scalar amplitude.

In the same-origin rank-two alternative, necessarily

    M:=M_n is a positive integer, rho_n=0,
    w=Im(conj(A)A')=s^(M-1)b_*(s), b_*(0)=omega!=0,          (S4)

on I and to leading Taylor order through0. The exact negative-side law is
(Cw)'+(n+2)D w=0. One constant phase rotation has A(0)=a_*>0,
Im A(s)=beta s^M+O(s^(M+1)), beta!=0, and omega=M a_* beta.
Every real nonzero combination of Re A,Im A is nonflat at0. The actual
smooth extension of w is nonzero on both sufficiently small punctured
sides, even though w(0)=0 when M>1.

## 4. Actual lower-source rank restriction, including n=4

Under (S4), there is a neighborhood of0 such that on every positive-side
component J of {tau!=0} which has0 as endpoint or has both endpoints
in that neighborhood, the two-column real matrix

    [(Re z_j(s_*),Im z_j(s_*))]_(j=2,4,...,n-2)             (S5)

has rank TWO for every s_* in J. Its rank is constant on J. Equivalently,
on EITHER original wall set q_i=partial_(nu_i)U_i and
a_(i,l)=partial_r^l q_i(s,0)/l!. Then the matrix with rows
(Re a_(i,j-1),Im a_(i,j-1)), j=2,4,...,n-2, has rank two.
The complete map between these matrices is real triangular and invertible
at interior component points, with diagonal j on wall1 and
-j(-1)^(j/2) on wall2. Every lower derivative is included before its
interior transport elimination. No bound on this map at0 is asserted.

Consequently the actual same-origin rank-two alternative is impossible
for n=2 or n=4 at this SIMPLE-C endpoint. More generally it is excluded
whenever (S5) has rank at most one on a component of the stated type.
There is one additional, separately proved distinct-origin exclusion:
the two actual origins cannot be (n,m)=(2,4). For these origins the full
minor Delta=Im(conj(z_2)z_4) has finite nonzero endpoint order, whereas
the ENTIRE first two transport rows force on every nonzero component

    Delta^3=c_J tau |z_2|^8, c_J!=0.                      (S5a)

This makes it flat at an adjacent endpoint and zero at both endpoints
of a complete nearby component, a contradiction. The source term in
the order-four row cancels from this determinant only after its full
real lower-column reduction; it has not been omitted.

Thus an actual equal-data pair at this endpoint must have a real phase
whose first nonzero normal section on I has degree at least6. This is
a scoped phase restriction. Different-origin pairs with later origin
at least6 remain; they are not discarded by the same-origin test.

At the level of the complete first two actual transport rows there is
the stronger common necessary condition

 Im(conj(z2)z2'), Im(conj(z4)z4'), Im(conj(z2)z4)
                         are all flat at0.               (S5b)

Its proof uses both full rows and the genuine endpoint zero set, not
scalar regularity at C=0. In particular, the complete Taylor jets of
the source coefficients a_(i,1),a_(i,2),a_(i,3),a_(i,4) on either wall span at
most one constant real complex line, for a common phase choice on the
two walls. The simple-C equation is what turns this first-block
necessity into the exclusions above. Higher conormal coefficients
are retained and can carry the missing actual phase.

## 5. Both original conormal currents and the first surviving block

On I put Z=z_(n+2), P=-(A''+(k^2+K/4)A)/[4(n+1)]. There are smooth
real multipliers u_i,v_i, fully obtained from the original conormals,
such that with sigma=(-1)^(n/2)

 q_1=nA r^(n-1)+u_1 A r^n+[(n+2)Z+nP+v_1 A]r^(n+1)+O(r^(n+2)),
 q_2=-n sigma A r^(n-1)+u_2 A r^n
             +[sigma((n+2)Z-nP)+v_2 A]r^(n+1)+O(r^(n+2)). (S6)

Their longitudinal-current coefficient is n^2 w r^(2n-2) on BOTH
walls. Their transverse-current coefficients at r^(2n-1) are

    +2n(n+2)Im(conj(A)Z)-n^2 w'/[2(n+1)],
    -2n(n+2)Im(conj(A)Z)-n^2 w'/[2(n+1)],                 (S7)

respectively. Thus their sum is -n^2 w'/(n+1), with the power M-2
when M>=2, while their difference retains the whole successor phase.
At M=1 use w'=b_*', without inventing a negative power. In particular

 Im(conj(a_(i,n-1)(0)) partial_s^M a_(i,n-1)(0))
             =n^2 a_* beta M!=n^2(M-1)! omega !=0           (S8)

on both original walls. These are coefficients in normal order, not
claims about the first total degree of the entire current; later normal
sections can carry lower total degree than s^M r^(n-1).

For distinct real origins n<m, put Q=A_n A_m and
W_nm=A_n A_m'-A_m A_n'. The entire law remains

 (C W_nm)'+(n+m+4)D W_nm/2
       =-(m-n)[(D Q)'+2(n+m+4)B Q]/2.                   (S9)

The leading transverse/longitudinal currents on wall i are respectively
(m-n)c_(i,n)c_(i,m)Q r^(n+m-3) and
c_(i,n)c_(i,m)W_nm r^(n+m-2), where c_(1,r)=r and
c_(2,r)=-r(-1)^(r/2). If the endpoint orders of A_n,A_m are u,v,
Q has order u+v. If u!=v, W_nm has order u+v-1 with coefficient
(v-u) times the leading coefficient of Q; if u=v its full forced
equation (S9), not that cancelled term, must be used.

The first surviving same-origin case is n=6. On each component in part4,
write u=z_2,v=z_4,A=z_6 and reduce the ENTIRE undivided rows to

 u'=alpha_2 u,
 v'=b42 u+alpha_4 v,
 A'=b62 u+b64 v+alpha_6 A,
 alpha_j=-tau'/(2tau)-(j+1)delta/tau.                     (S10)

All b coefficients are given by a finite recursion through degree8 in
PROOF.md; no off-diagonal coefficient is suppressed. Put
Delta=Im(conj(u)v), D26=Im(conj(u)A), D46=Im(conj(v)A).
Then the two original lower-source minors are

 Delta_1=8Delta, Delta_2=-8Delta,
 Delta_i'=-(tau'/tau+8delta/tau)Delta_i.                   (S11)

They are nonzero on J and flat at0. The first original-wall current
coefficients are

 Im(conj(q_i)partial_r q_i)=2Delta_i r^3+O(r^4),
 Im(conj(q_i)partial_s q_i)=-2(delta/tau)Delta_i r^4+O(r^5). (S11a)

The displayed longitudinal coefficient is the restriction of an actual
smooth flat coefficient at0; no boundedness of delta/tau separately is
inferred. The complete first surviving degree-six current source is

 w_A=-b62 D26-b64 D46,
 Im(conj(A)F_6)=-(48/7)tau w_A,                           (S12)

where F_6 is the FULL degree-eight residual with z_6 set to zero only
as a coefficient extraction. Writing A=x_0 u+y_0 v with real
x_0=-D46/Delta, y_0=D26/Delta gives

    w_A=Delta(x_0 b64-y_0 b62).                          (S13)

Under (S4), w_A has finite order M_6-1. Accordingly the last parenthesis
in (S13) grows faster than every inverse power along component points
approaching0, whereas the complete scalar product in (S12) is flat.
These are precise required source properties, not a contradictory
upper bound. SOURCE_COMPARISON.md evaluates this comparison and retains
the full complementary relative source if global test identities are used.

## 6. Scope

All scalar realizations above are ODE domain assertions, never prescribed
geometry, a realized tower, or a physical counterpair. The n=2,4 result
extends the same-origin phase restriction to the stated singular
endpoint, and the separate whole two-row minor also excludes distinct
origins (2,4). The actual higher blocks and other distinct-origin
alternatives are not excluded. No higher-wall choice, added incidence, material PDE
continuation, hidden-fluid identification, or uniformly bounded singular
transfer is used. General N, X, CB and SC remain separately OPEN.
