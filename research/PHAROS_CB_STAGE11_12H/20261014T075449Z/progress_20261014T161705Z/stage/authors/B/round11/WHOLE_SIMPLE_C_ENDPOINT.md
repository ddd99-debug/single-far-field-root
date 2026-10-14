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

# Proof attempt — simple-C endpoint with its entire forced lower state

Complete B11 proof attempt, Sections 1--6. Sections 7--12 retain the
entire original source comparison; Section 13 records inherited sources
and Section 14 reconstructs every disputed row. No part has new native
acceptance. Symbols and physical hypotheses are fixed in the statement.

## 1. Accepted entrance and what is not inherited

Accepted e134fee5ad2d6fa8 supplies the common exposed own-fluid jet and
delta=0 on the zero-twist interval. In a chart of the two fluid defining
functions their common positive quadrant is connected and meets E; hence
it lies in E. Only its one-sided limits are used to name both wall jets.
Accepted 352e15c5acb74e86 supplies delta flatness when tau is flat and
the complete undivided tube operator. Smoothness makes tau flat at this
genuine zero-arc endpoint. Both tau and delta therefore have zero Taylor
series at0, though both can be nonzero on the other side.

Accepted 2c98210dc59fde04 supplies finite full boundary order for every
nonzero actual real phase. The real space span{Re U_1,Im U_1} has dimension
two: a nonzero constant real combination has a nonzero sinusoidal incident
part along R d and an O(R^-1) scattered part, and cannot be identically
zero in its connected own fluid. Finite boundary order rules out all its
normal sections vanishing identically on any open interval. Thus a least
nonzero section exists on the FIXED I. The lowest transverse PDE and the
two tangent-wall values make this section A H_n, n positive even. All
lower sections vanish on I and are flat at0. This is not a conclusion
that they vanish as positive-side functions.

Accepted 13151e527ea18cb0 applies on I, where C!=0, and gives exactly
L_n A=0 and (Cw)'+(n+2)D w=0. Its zero-arc equation uses no division
by C and hence its coefficients extend smoothly to0. Its separate
double-zero point theorem does not cover the present C'(0)!=0 case.
The accepted regular-endpoint conclusions d7d67e80115d22f9 and
c199c6b3b0cd3c89 are NOT applied at this endpoint. Their universal finite
algebra is reconstructed below from 352e15; the required singular-domain
argument and physical rank consumer are proved here.

## 2. Entire finite tower and the full forced scalar source

Put rho=xX+yY, J=-Y partial_X+X partial_Y,
mathcal D=partial_s-tau J, beta_geo=mathcal D rho, R2=X^2+Y^2.
The exact gauged operator from 352e15 is

 Delta_perp+mathcal D(h^-2 mathcal D)+k^2+K/(4h^2)
             +(mathcal D beta_geo)/(2h^3)+5beta_geo^2/(4h^4).

For a>=0 its part raising normal degree by a is

 Q_a=(a+1)rho^a(mathcal D^2+K/4)
   +a(a+1)rho^(a-1)beta_geo mathcal D
   +a(a+1)rho^(a-1)(mathcal D beta_geo)/4
   +5a(a-1)(a+1)rho^(a-2)beta_geo^2/24+k^2 1_(a=0).     (2.1)

Zero-prefactor terms are omitted before powers are taken. This follows
by the finite Taylor expansion of h^-2,h^-3,h^-4 at each requested
degree. Every derivative acts on the entire expression to its right.

Let v_1=(1,0),w_1=(0,1),v_2=(0,1),w_2=(-1,0). Start W_0=W_1=0.
At degree l define the full source and full wall shifts

 Gcal_l=-sum_(a=0)^(l-2)Q_a W_(l-2-a),
 S_(i,l)=sum_(j<l)sum_(q=1)^j
  [(partial_(w_i)^q W_j)(v_i)/q!]
                      [t^(l-j+q)]f_i(s,t)^q.               (2.2)

The bracket in the second line is coefficient extraction, not an
asymptotic omission. Homogeneity and Taylor expansion in the displacement
f_i w_i prove this formula directly. Let P_l be the harmonic-free
inverse of Delta_perp: replace R2^q H_m or R2^q C_m in a source by
R2^(q+1)H_m/[4(q+1)(m+q+1)] or its cosine counterpart. Applying
Delta_perp gives the original source. Its denominators are positive
integers; it has no top degree-l harmonic.

Set c_l=-S_(1,l)-(P_l Gcal_l)(v_1). At odd l use

 W_l=P_lGcal_l+c_l C_l
       +[-S_(2,l)-(P_lGcal_l)(v_2)]H_l/sin(lpi/2).          (2.3)

At positive even l use W_l=P_lGcal_l+c_l C_l+z_l H_l and impose

 Rcal_l=Pi_l Gcal_l+l[S_(1,l)-sigma_l S_(2,l)]=0,
 Pi_l F=int_0^(pi/2)sin(ltheta)F(cos theta,sin theta)dtheta,
 sigma_l=(-1)^(l/2).                                      (2.4)

Twice integrating the angular polynomial equation gives
Pi_l Delta_perp W_l=l[W_l(v_1)-sigma_l W_l(v_2)], so (2.4) is
necessary and sufficient for the remaining ray value. Equations
(2.1)--(2.4) are a finite explicit recipe at every specified degree.
They are used on the actual tower, not to assert realizability of an
arbitrary set of free functions.

A change z_j H_j at even j has complete next odd response
-j z_j[a C_(j+1)+e H_(j+1)]. In Rcal_(j+2) its PDE contribution is
K_j[tau z_j'+tau' z_j/2] and the two wall shifts contribute
j(j+2)delta z_j, where K_j=j(j+2)/(j+1). This can be checked by
Pi_(j+2) C_j=(j+2)/[2(j+1)]; the C_j part of -Q_0(z_jH_j) is
j(2tau z_j'+tau' z_j), and the quadratic wall products cancel
only after the odd response is restored. Consequently the actual row is

 K_j T_j z_j+F_j[z_<j]=0,
 T_j=tau partial_s+tau'/2+(j+1)delta.                       (2.5)

F_j is precisely (2.2)--(2.4) at l=j+2 with z_j set to zero and ALL
earlier coordinates and forced sections retained. It is a finite
smooth linear differential expression in them. In particular it preserves
their flatness at0, without estimating F_j/tau.

To identify the delayed scalar source at every j, let Z=z_(j+2).
With lower coordinates zero and A=z_j, use the averaged raw column

 V_j=A H_j, V_(j+1)=-jA[a C_(j+1)+e H_(j+1)],
 V_(j+2)=R2(PH_j+Q C_j)+B_j C_(j+2),
 P=-[A''+(k^2+K/4-j^2tau^2)A]/[4(j+1)],
 Q=j(2tau A'+tau'A)/[4(j+1)],
 B_j=j[(f-b)/2+(j+1)ae]A.                                (2.6)

Determine its entire V_(j+3) by (2.2)--(2.3), using both wall shifts.
The residual (2.4) at j+4 defines a real operator mathcal R_j on A.
It has order at most two: possible third/fourth derivatives occur only
in Q_0 applied to the radial P,Q terms, with angular modes H_j,C_j;
both have zero Pi_(j+4) projection. All remaining source and wall terms
have at most two derivatives. This gives every coefficient of mathcal R_j.

The first-wall convention differs at degree j+2 from (2.6) by

    eta C_(j+2), eta=-j T_j A/[2(j+1)].                   (2.7)

For l=j+2 this change has no next odd response: the first normal
derivatives of C_l on both rays are zero and the next odd PDE sees only
lower degrees. Its complete contribution to degree l+2 is

 Dcal_l eta=-(l+2)/[2(l+1)]
   {eta''+[k^2+K/4-l^2tau^2+l(l^2-1)(a^2+e^2)]eta}.       (2.8)

Here the first part is the projection of -Q_0(eta C_l); the two second
normal wall shifts contribute -l(l-1)(a^2+e^2)eta/2 before multiplication
by l+2. No cubic first-normal shift or odd response is missing.

Define G_j^raw to be the complete residual Rcal_(j+4) from (2.1)--(2.4)
with z_j=z_(j+2)=0 and every earlier coordinate retained. Linearity,
(2.7) and (2.8) yield the exact actual row operation

 G_j=G_j^raw+Dcal_(j+2)F_j/[2(j+2)],
 Rcal_(j+4)+Dcal_(j+2)Rcal_(j+2)/[2(j+2)]
       =mathcal R_j z_j+K_(j+2)T_(j+2)z_(j+2)+G_j=0.       (2.9)

The derivatives of F_j in this formula are part of the source, including
all derivatives of its geometric multipliers. No lower source has been
replaced by its leading coefficient.

On I the accepted zero-arc computation gives mathcal R_j=kappa_j L_j,
so (2.9) gives the exact forced equality L_j z_j=-G_j/kappa_j there.
At0 their coefficient Taylor series also agree: every term distinguishing
the full formula from tau=delta=0 contains tau,delta or their derivatives,
all flat. Since the actual z_(j+2) is smooth, T_(j+2)z_(j+2) is flat.
Taking ALL Taylor coefficients in (2.9) therefore gives (S3), with
H_j=-G_j/kappa_j. This proves the full-source entrance to (S2).
For j=n, all earlier coordinates are flat, so G_n and H_n are flat.
For later j, G_j includes the earlier nonflat coordinates and must remain.

## 3. Exact Taylor recurrence and no flat homogeneous solution

For fixed even r, write C=s c(s), c(0)=c1!=0. On a short interval c
never vanishes. Dividing L_r u=H by c, define smooth p,q,f by

    (C'+(r+2)D)/c=1-M_r+s p(s),
    q=E_r/c, f=H/c.

The first quotient minus its constant value vanishes at0; its division
by s is smooth by u(s)-u(0)=s int_0^1 u'(ts)dt. The equation becomes

    s u''+(1-M_r+s p)u'+q u=f.                         (3.1)

For Y=(u,su')^T, (3.1) is equivalent, off0, to

 sY'=Acal(s)Y+s f e_2,
 Acal(s)=[[0,1],[-s q,M_r-s p]],
 Acal_0=[[0,1],[0,M_r]].                                 (3.2)

Here e_2=(0,1)^T, a coordinate vector, not the geometric normal frame.
If u is flat, Y is flat. If a nonzero homogeneous solution Y vanished
at an interior point, its integral equation would force zero in a small
interval: successive substitutions bound its supremum by
K^m length^m/m! times that same supremum. Continuing adjacent intervals
would give zero throughout the punctured interval. Thus a nonzero Y has
nonzero norm there. On that interval

    |d log|Y|/ds| <= ||Acal(s)||/|s| <= K_0/|s|.

Integrating from s to a fixed s_* gives
|Y(s_*)|<=constant*|s|^(-K_0)|Y(s)|. Flatness makes the right side tend
to zero, a contradiction. This proves no nonzero flat homogeneous solution
without an analytic regular-singular theorem. It also proves uniqueness
for two smooth inhomogeneous solutions with the same full Taylor series.

For the unnormalized equation, the coefficient of s^(j-1) in C u''
and [C'+(r+2)D]u' involving u_j is
[c1 j(j-1)+(c1+(r+2)D_0)j]u_j=c1 j(j-M_r)u_j.
For u_l with l<j, the C and C' parts combine to
[l(l-1)+(j+1-l)l]C_(j+1-l)u_l=j l C_(j+1-l)u_l.
The remaining D,E_r,H terms are exactly (S2). This proves its complete
coefficient formula, including all source jets, rather than only the
coefficient of the highest wall derivative.

## 4. Smooth sufficiency of the finite resonance; repeated roots retained

Here is an elementary smooth-domain construction, included to avoid
importing analytic Frobenius convergence or a formal-series realization.
Choose an integer N>max(M_r,0). Recursively choose u_0,...,u_N satisfying
(S2) for j<=N, including the resonance if it occurs. Let P(s) be the
vector (P_u,sP_u') with P_u=sum_(j=0)^N u_j s^j. Its complete residual

    Acal(s)P(s)+s f(s)e_2-sP'(s)=s^(N+1)R(s)             (4.1)

has a smooth R. Indeed (S2) makes the first N coefficient equations
vanish, and the first coordinate residual is identically zero. Finite
Taylor division supplies the smooth factor; no infinite series is used.

Seek Y=P+s^(N+1)Z. It must satisfy

 sZ'=[Acal_0-(N+1)Id]Z+(Acal(s)-Acal_0)Z+R(s).           (4.2)

For a bounded solution, the exact integral equation is

 Z(s)=int_0^1 t^(N Id-Acal_0)
                [(Acal(ts)-Acal_0)Z(ts)+R(ts)]dt.        (4.3)

Here t^A means exp((log t)A) for a constant real matrix A. To verify
the equation, differentiate t^((N+1)Id-Acal_0)Z(ts) and integrate
from0 to1. Its limit at0 is zero. When M_r!=0, Acal_0 has the two
distinct real eigenvalues0,M_r and is diagonalizable; the norm of the
kernel is bounded by a constant times t^N+t^(N-M_r). When M_r=0,
Acal_0^2=0 and the kernel is t^N[Id-Acal_0 log t]. Both are integrable.
Thus the repeated root, including its logarithmic matrix kernel, is
explicitly covered.

On [-epsilon,0], the integral of the kernel norm times
sup||Acal(s)-Acal_0|| tends to zero with epsilon. Choose it less than
1/2. Starting Z_0=0 and iterating the right side of (4.3) gives a
uniformly convergent series of differences, with ratio at most1/2.
This proves existence and uniqueness of a continuous fixed point.

The fixed point is smooth. One detailed justification is as follows.
Each iterate is smooth. In the j-th derivative of its difference from
the preceding iterate, the term containing the j-th derivative of the
previous difference is multiplied by the SAME small coefficient
Acal(ts)-Acal_0 and the kernel acquires an extra t^j. Its norm is still
at most1/2. Every other product-rule term involves a lower derivative
of that difference and a bounded derivative of Acal or R. If the lower
derivative differences are summable in the uniform norm, the inequality
d_(m+1,j)<=d_(m,j)/2+sum_(l<j)C_(j,l)d_(m,l) shows the j-th differences
are summable after summing over m. Induction starting with j=0 proves
uniform convergence of all derivatives. This also justifies every
differentiation under the integrable kernel. It follows that Z is smooth
and solves (4.2). For the latter implication put
G=(Acal-Acal_0)Z+R. Differentiate (4.3) and integrate
t^((N+1)Id-Acal_0) partial_t G(ts) by parts: the endpoint at0 is zero
and the one at1 is G(s), giving
sZ'=[Acal_0-(N+1)Id]Z+G(s). The first
coordinate of (3.2) gives Y_2=sY_1', so Y_1=u solves (3.1).

This smooth solution has the prescribed coefficients through N. All its
later Taylor coefficients must satisfy (S2). Beyond N there is no zero
diagonal, so these are determined. Two constructions with the same free
data have identical full jets and differ by a flat homogeneous solution,
which Section3 excludes. This proves the entire smooth-domain assertion.
The interval [-epsilon,0] here is an auxiliary scalar parameter
interval. When coefficients and forcing are supplied on both sides,
the same construction works there too, but no extension theorem is
needed for the stated one-sided domain. This construction does not
extend a physical field across material or impose the zero-arc equation
on the actual positive-side field.

If M_r is not a positive integer, every j>=1 has nonzero diagonal and
u_0 is the single free constant, including M_r=0. If M_r is a positive
integer, all coefficients below M_r are affine functions of u_0 and H;
F_(r,M_r)=0 is its exact finite affine restriction, u_(M_r) remains free,
and all later coefficients are fixed. For H=0 this restriction is
rho_r u_0=0. If rho_r!=0, u_0=0 and every coefficient below M_r is zero;
a nonzero u_(M_r) gives order M_r. If rho_r=0, choosing (u_0,u_(M_r))
as (1,0) and (0,1) gives the basis in the statement. If no resonance
exists, the solution with u_0=1 has order0. No nonzero solution with
both free data zero is possible by the no-flat argument.

For flat H, all its source coefficients are zero. Set all free data
to zero; every coefficient from (S2) is zero and the constructed
solution is flat. It is unique among flat solutions. Adding every
homogeneous solution gives all smooth solutions for this H. This is
the precise flat-source domain statement; flat forcing does not remove
the homogeneous endpoint constants.

## 5. The actual rank-two branch and its endpoint power

On I the leading real coefficient image has rank one or two. For two
independent real solutions of the regular equation where C!=0 their
Wronskian cannot vanish: its scalar law and interior ODE uniqueness
otherwise make them constant multiples. The complex leading A in the
rank-two case therefore has w=Im(conj(A)A') nowhere zero on I.

Since C=s c(s), writing d0=D(0) gives D/C=d0/(c1 s)+mu(s) with smooth
mu. Integrating w'/w=-C'/C-(n+2)D/C gives

    w(s)=K |s|^(M_n-1)b(s), b(0)!=0, K!=0.              (5.1)

The unit b is real and smooth; its sign can be put into K. A negative
power is unbounded, and a nonnegative noninteger power has a divergent
derivative at the first integer strictly above that power. Multiplication
by a smooth nonvanishing unit does not remove that first singular term.
Thus actual smoothness forces M_n-1 a nonnegative integer. The kernel
classification now forces rho_n=0, since there are two independent
smooth solutions. Every nonzero leading combination has order0 or M_n.

In the basis of Section4 write A=a h_0+(r_0+i beta)h_M after one
constant phase rotation, where a=A(0)>0 and beta!=0; otherwise the
two real solutions would be dependent. This gives
w=s^(M-1)[M a beta+O(s)]. Actual smoothness carries these Taylor
coefficients to the positive side, so w has a fixed nonzero sign on
each sufficiently small punctured side. Also Re A remains nonzero in
the whole neighborhood. Consequently (Im A/Re A)'=w/(Re A)^2 has a
strict fixed sign on the punctured positive interval, and every nonzero
constant real phase combination of Re A,Im A has at most one zero there.

If the leading image instead has rank one, a constant phase rotation
makes its coefficient real on I. The other physical real phase is
nonzero and has a finite later even normal origin m>n on this SAME I,
by the finite-boundary-order entrance. Its leading equation is L_m A_m=0.
Section4 applies separately to both coefficients. This justifies all
distinct-origin alternatives without continuing independence through a
different zero of C or asserting finite order of a selected coefficient
merely from whole-field finite order.

## 6. Complete positive-side transfer and the actual endpoint consumer

On a component J of {tau!=0}, eliminate lower derivatives in (2.5)
sequentially. For Z_<j=(z_2,...,z_(j-2))^T with already computed system
Z_<j'=B_<j Z_<j, a derivative row is reduced by

 E_(i,0)=the i-th coordinate row,
 E_(i,a+1)=E_(i,a)'+E_(i,a)B_<j.                         (6.1)

Substitute E_(i,a)Z_<j for each derivative z_i^(a) in the FULL F_j.
The j-th row is then

 z_j'=alpha_j z_j+sum_(i<j)b_(j,i)z_i,
 alpha_j=-tau'/(2tau)-(j+1)delta/tau,
 sum b_(j,i)z_i=-F_j/(K_j tau).                          (6.2)

All coefficients are real smooth at interior points of J. This defines
every off-diagonal term and retains every forced section. Ordinary
first-order uniqueness follows from the successive-integral estimate
used in Section3. On a compact subinterval the iterated-integral series
for a fundamental matrix has its m-th term bounded by (K length)^m/m!
and therefore converges. Constructing the solution of Psi'=-Psi B with
identity initial value in the same way and differentiating Psi Phi gives
the inverse. Thus the fundamental matrix and its inverse exist on compact
subintervals, so the real rank of the two lower phase columns is constant
on J. No endpoint norm is inferred from their interior invertibility.

For an adjacent J=(0,beta), suppose the lower rank is zero. Both z_n
then solve the same scalar homogeneous T_n equation, hence w=0 on J,
contradicting (5.1) and its positive-side Taylor power. Suppose it is one.
Choose a fixed nonzero real phase v annihilating ALL lower coordinates
at one interior point. Uniqueness of the entire lower triangular system
annihilates them throughout J, including every reconstructed lower
section. Its g=z_n[v] solves T_n g=0. It cannot be identically zero,
since the two phase values at degree n would otherwise have w=0 near0.
It is nowhere zero on J. An independent phase has a least nonzero
lower normal degree m<n on J; its f=z_m solves T_m f=0 and is nowhere
zero. Both are smooth actual coefficients up to0, and f is flat there.

Subtracting their logarithmic equations, then integrating, gives

    g^(m+1)=c_J tau^((n-m)/2) f^(n+1), c_J!=0.           (6.3)

All powers are integers, since m,n are even; the signs are included in
c_J. In detail (m+1)g'/g-(n+1)f'/f=(n-m)tau'/(2tau).
The right side of (6.3) is flat at0, so a smooth g could not have a
finite nonzero first Taylor coefficient. It is flat. But the same
actual combination has an independent homogeneous leading solution on
I, where Section4 proves that no such nonzero solution is flat. This
is the contradiction for an adjacent component.

For a component J=(a,b) with 0<a<b sufficiently small, rank zero is
again impossible. Rank one gives the same f,g,m and (6.3). Actual
smoothness bounds f at a,b. Since tau(a)=tau(b)=0 and n>m, the equation
forces g(a)=g(b)=0. Section5's strictly monotone phase ratio permits
at most one zero of this fixed nonzero phase, a contradiction. No
constant c_J is compared between different components.

If there is no adjacent nonzero component but nonzero points approach0,
there are complete components arbitrarily close to0: choose any zero
point between0 and the right edge of the chosen neighborhood and then
nonzero points still closer to0. Their components are bounded by zeros
inside that neighborhood. Thus the actual zero-set geometry is fully
covered. Rank two is required on every component of the stated types.

For n=2 the lower matrix is empty, and for n=4 it has one row. Neither
can have rank two. This proves the new same-origin n=2,4 restriction.
For n=2 alone there is also a direct check: T_2 z_2=0 has no lower load,
so w_2=0 on every nonzero-twist component. Such zeros approach0 and
force the smooth w_2 flat at0, contradicting its finite order in (5.1).
The n=4 proof above does not delete its nonzero order-two source.

An exact adjacent-component smooth extension domain can be stated without
an estimate: fix s_* in J and terminal even degree N. It consists of
initial vectors c for which the complete fundamental solution
Phi_N(s,s_*)c extends smoothly to0 and all coordinates below n are flat.
The undivided reconstruction (2.1)--(2.4) then gives smooth sections.
The actual two phase vectors lie in this domain. This is not a claim
that arbitrary c are physical or that the singular transfer is bounded.
In scalar notation its last coordinate is

 z_n=h_n[c_n-int_(s_*)^s F_n/(K_n tau h_n)],
 h_n=|tau|^(-1/2)exp(-(n+1)int_(s_*)^s delta/tau).         (6.4)

Only the complete expression and its derivatives must have endpoint
limits. The homogeneous and integral summands are never required to
have separate limits.

The two conormal maps, the complete first surviving load and the original
source comparison are proved in SOURCE_COMPARISON.md, the continuation
of this same whole proof.

# Both original conormals and the complete surviving source comparison

Complete B11 proof attempt, Sections 7--12, continuing the preceding body.
The literal formulas are unchanged; Section 14 supplies the complete
degree-five, F4, F6, both-wall and derivative-matrix reconstruction.
No new physical source is prescribed, and no regular-C endpoint theorem
is applied at C(0)=0.

## 7. Exact original-source conversion and finite-jet current powers

Let q_i=partial_(nu_i)U_i on its own original wall. The zero trace on
wall1 gives grad U_1=U_Y grad(Y-f_1) there. The inverse tube metric and
U=h^-1/2 W give the exact conormal formula

 q_1=mu_1 W_Y(s,r,f_1(s,r)),
 mu_1=h^-1/2 sqrt(1+f_(1,r)^2
             +h^-2[f_(1,s)+tau(r+f_1 f_(1,r))]^2).         (7.1)

Wall2 uses the defining function X+f_2(s,Y), giving

 q_2=mu_2 W_X(s,-f_2(s,r),r),
 mu_2=h^-1/2 sqrt(1+f_(2,r)^2
             +h^-2[f_(2,s)+tau(r+f_2 f_(2,r))]^2).         (7.2)

Each h is evaluated on its wall. These multipliers are real positive
and equal one at r=0; the signs are those of the actual normals into
own fluid. Equations (7.1)--(7.2), together with the finite reconstruction
in PROOF Section2, are a complete map from the normal tower to each
original conormal source. Both walls, all tangential derivatives, all
particular sections and the entire graph substitutions are retained.

At a positive even degree j, the new z_j H_j contributes first
j z_j r^(j-1) on wall1 and -j(-1)^(j/2)z_j r^(j-1) on wall2.
Every other term of this coefficient involves earlier coordinates and
their finite derivatives. On a nonzero-twist component reduce those
derivatives by (6.1), with all their geometric coefficients retained.
This gives exactly a_i=P_i Z for the odd conormal coefficient vectors,
with P_i real lower triangular and diagonal j or -j(-1)^(j/2).
Interior invertibility and equality of the two-phase ranks follow.
There is no statement that P_i or P_i^-1 stays bounded at0. Independently
of that divided representation, (7.1)--(7.2) show directly that all lower
conormal coefficients are flat at0 whenever the corresponding lower
sections are flat.

On I the accepted zero-arc sections, with the arbitrary successor kept,
are

 W_n=A H_n, W_(n+1)=-nA[a C_(n+1)+e H_(n+1)],
 W_(n+2)=R2 P H_n+n[-b+(n+1)ae]A C_(n+2)+Z H_(n+2),
 P=-[A''+(k^2+K/4)A]/[4(n+1)].                          (7.3)

These are the sections in accepted13151, not a leading-harmonic
replacement for the complete field. Substituting them into (7.1)--(7.2)
proves (S6): all other coefficients at these orders are real multiples
of A. There is no extra A' term; the exact trace-normal identity has
already included the longitudinal part of the wall normal.

For q=sum_l a_l r^l, direct multiplication gives

 Im(conj(q)q_r)=sum_(i<j)(j-i)Im(conj(a_i)a_j)r^(i+j-1),
 Im(conj(q)q_s)=sum_(i,j)Im(conj(a_i)a_j')r^(i+j).         (7.4)

The coefficients at n-1,n are collinear. At n-1,n+1, use
Im(conj(A)P)=-w'/[4(n+1)]. The original conormal determinants are

 D_1^(n)=Im(conj(a_(1,n-1))a_(1,n+1))
       =n(n+2)Im(conj(A)Z)-n^2 w'/[4(n+1)],
 D_2^(n)=Im(conj(a_(2,n-1))a_(2,n+1))
       =-n(n+2)Im(conj(A)Z)-n^2 w'/[4(n+1)].             (7.5)

Twice these give the transverse coefficient (S7). The longitudinal
coefficient is n^2w on BOTH walls. For M>=2, writing
w=s^(M-1)b_*(s), b_*(0)=omega, gives

 [r^(2n-2)]Im(conj(q_i)q_(i,s))
                         =n^2 omega s^(M-1)+O(s^M),
 D_1^(n)+D_2^(n)=-n^2(M-1)omega s^(M-2)/[2(n+1)]
                                                    +O(s^(M-1)). (7.6)

For M=1 use the exact sum -n^2 b_*'/[2(n+1)]. Their difference is
2n(n+2)Im(conj(A)Z), with no assumption on Z(0). At0 the whole
coefficient equations remain true modulo flat functions from lower
states on the positive side. Thus their printed leading Taylor
coefficients are those of the actual sources on both sides.

After the constant phase rotation in Section5, the derivatives of
Im A of orders below M vanish and its M-th derivative is beta M!.
The conormal multipliers at order n-1 are exactly n and -n sigma;
lower contributions are flat. Their squares prove (S8). Equivalently,
using actual, unnormalized wall derivatives, the determinant of
partial_r^(n-1)q_i and partial_s^M partial_r^(n-1)q_i at (0,0) is

        ((n-1)!)^2 n^2 (M-1)! omega !=0.                 (7.7)

This is a finite-jet original-source consumer with its full new
endpoint vanishing power. It is not a selected-coefficient application
of whole-field finite order: its nonflatness was proved using the
singular equation itself.

There is an important ordering distinction. When M is large, the actual
Z term in (7.5) may contribute to the total current at a lower total
degree than s^(M-1)r^(2n-2). Neither (7.6) nor (7.7) declares the shown
term to be the first TOTAL jet of the full source/current. It is the
specified normal coefficient and tangential jet, which suffices for
the asserted determinant restriction.

For distinct origins, subtract A_m L_n A_n from A_n L_m A_m. Their
potential difference is (m-n)[(n+m+4)B+D'/2], and their first-derivative
terms split into (n+m+4)D W_nm/2+(m-n)D Q'/2. This gives the entire
forced law (S9), with no term discarded. Multiplication by the actual
real conormal factors c_(i,n)c_(i,m) preserves it. Formula (7.4) gives
the two mixed current coefficients in the statement. Taking the first
Taylor powers of A_n,A_m proves the claimed orders for Q and, when
they differ, W_nm. If the powers agree, that Wronskian coefficient
cancels and is not used as a rank test. The transverse Q term survives.

## 8. Entire order-four load, without deleting its order-two state

This explicit base case also explains why the n=4 endpoint argument
cannot simply set its lower source to zero. On a selected nonzero
component put u=z_2, v_geo=(f-b)/2, V0=k^2+K/4 and

 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 S=x xi2+y xi1, E0=x xi1-y xi2, T0=x eta2+y eta1,
 F_H=u''-4tau^2 u, F_C=-2(2tau u'+tau'u),
 P=-[u''+(V0-4tau^2)u]/12,
 Q=(2tau u'+tau'u)/6,
 J2=2(v_geo+3ae)u.                                      (8.1)

The complete lower sections are

 W2=u H2, W3=-2u(a C3+e H3),
 W4=R2(PH2+QC2)+J2 C4+z4 H4.                            (8.2)

The actual homogeneous row T2u=0 implies Q=-delta u, so both ray
values hold. To retain the entire fifth section set

 Da=(au)'-3tau eu, De=(eu)'+3tau au,
 Ua=(au)''-9tau^2 au-3[2tau(eu)'+tau'eu],
 Ue=(eu)''-9tau^2 eu+3[2tau(au)'+tau'au],
 SplusC=2(Ua+V0 au)+yF_H-xF_C+xi2 u'
                                  +2tau xi1 u+(Ky+eta2)u/4,
 SplusH=2(Ue+V0 eu)-xF_H-yF_C-xi1 u'
                                  +2tau xi2 u-(Kx+eta1)u/4,
 SminusC=-yF_H-xF_C-xi2 u'+2tau xi1 u-(Ky+eta2)u/4,
 SminusH=-xF_H+yF_C-xi1 u'-2tau xi2 u-(Kx+eta1)u/4,
 P5=R2(SplusC C3+SplusH H3)/16
                         +R2^2(SminusC C1+SminusH H1)/24,
 T1=2[(-c+3eb-3a^3)u-aP],
 T2w=2[(-g-3af-3e^3)u-eP],
 W5^0=P5+[T1-P5(v_1)]C5+[-P5(v_2)-T2w]H5,
 W5=W5^0-4z4(a C5+e H5),
 Z1=SplusH/2-SminusH/6-5T2w,
 Z2=5T1-SplusC/2-SminusC/6.                              (8.3)

The last response is part of the actual state, not a freely suppressed
column. The complete degree-six lower-wall difference and source are

 Sigma=2(d_1-d_2)u+12(a^2b-e^2f)u-6(ec+ag)u
       +2ae(a^2+e^2)u+2P(b-f)-6J2(a^2+e^2)+aZ1-eZ2,
 VJ=J2''+(V0-16tau^2)J2,
 Zop=xUa-yUe+xi1 Da-xi2 De+[(Kx+eta1)a-(Ky+eta2)e]u/4,
 G=xyF_H+S u'+7tau E0 u+Kxy u/4+T0 u/4+5xi1xi2 u/12
                     +(7/2)(2tau u'+tau'u)(x^2-y^2),
 F4=6[Sigma-VJ/10+Zop/5+G/15],
                (24/5)T4 z4=-F4.                       (8.4)

These are the complete n=2 raw formulas of accepted352e15, specialized
with every summand retained; applying the polynomial identities of
PROOF Section2 gives the same result. The zero cosine mode is included:
its projection against sin(6theta) is 1/3. There is no singular n-2
denominator. At0 the Taylor quotient is F4=(4/5)L2u, but (8.4), not
that quotient, must be used before dividing by tau on the positive side.

In the n=4 rank-two endpoint test u is flat at0 and can be nonzero on
the right. The proof did not infer F4/tau small. It annihilated the
complete one-dimensional lower phase state on a component, then used
the other lower phase and the exact identity (6.3). Thus every term of
(8.4) was present before the legitimate constant-phase cancellation.

### 8.1. The separate actual distinct-origin (2,4) exclusion

This argument is not an application of the same-origin rank test.
Suppose the two actual real phases, after a single constant phase
rotation, have first nonzero sections at2 and4 on I. Then
z2=a(s) is real on I, and z4=c(s)+i b(s), with a,b nonzero real
leading amplitudes of those two actual phases. The real c is its entire
actual forced coefficient, not prescribed zero. The leading equations
are L2 a=0 and L4 b=0. Section4 proves that a and b have finite orders
u and v at0. Therefore

    Delta=Im(conj(z2)z4)=ab
         =a_u b_v s^(u+v)+O(s^(u+v+1)), a_u b_v!=0       (8.5)

on I. Its actual smooth extension has the same nonzero finite Taylor
coefficient, and so Delta is nonzero throughout a sufficiently small
positive punctured interval. In particular z2 is nonzero there.

On every nonzero-twist component, the COMPLETE rows (8.4) reduce to
z2'=alpha2 z2, z4'=alpha4 z4+b42 z2 with a real b42. The latter
coefficient contains every term of F4; the reduction is valid because
all derivatives of z2 are real multiples of z2. Differentiation gives
Delta'=(alpha2+alpha4)Delta, while (|z2|)'=alpha2 |z2|.
Consequently

    3Delta'/Delta-8(|z2|)'/|z2|=tau'/tau,
    Delta^3=c_J tau |z2|^8, c_J!=0.                     (8.6)

The equality is an integer-power identity; |z2|^8=(conj(z2)z2)^4 is
smooth up to every endpoint. On an adjacent component the right side
is flat at0 since tau is flat and z2 is bounded. Equation (8.5) makes
Delta^3 nonflat, a contradiction. On a complete component with positive
endpoints a,b sufficiently near0, (8.6) instead gives Delta(a)=Delta(b)=0,
contradicting its nonvanishing on the positive punctured neighborhood.
The same zero-set dichotomy as PROOF Section6 guarantees one of these
cases. This proves the distinct-origin (2,4) exclusion.

Combining it with the same-origin n=2,4 test exhausts all possible
two-dimensional physical phase filtrations whose origins are both at
most4. Hence at least one actual real phase must first appear at degree
at least6. Origins (2,m), (4,m), or (n,m) with m>=6, and same-origin
rank two at n>=6, remain separate alternatives. Their lower forcing
does not cancel from every relevant determinant.

### 8.2. The common first-block flat-current necessity

In fact the same COMPLETE first two rows force all three quantities
w2=Im(conj(z2)z2'), w4=Im(conj(z4)z4') and Delta=Im(conj(z2)z4)
to be flat at0. This explains their common obstruction without treating
the later distinct-origin test as an instance of the same-origin test.

The first row is homogeneous, so w2 is zero wherever tau!=0. Such
points approach0. A smooth function with a first nonzero Taylor term
cannot have those zeros, proving w2 flat. If Delta were nonflat, it
would be nonzero on the small positive punctured interval. The complete
two-row calculation (8.6) would apply on every component there, regardless
of its values on I. The adjacent/complete-component argument in
Section8.1 would force flatness or an interior-neighborhood zero, a
contradiction. Thus Delta is flat too.

Suppose w4 were nonflat. Then z4 has a nonflat Taylor coefficient; choose
a constant phase so its real part has a finite first nonzero coefficient
and hence is nonzero on the positive punctured interval. The ratio of
its imaginary and real parts has derivative w4/(Re z4)^2 and is strictly
monotone there. On a component with z2 identically zero, the homogeneous
T4 row would give w4=0, impossible. Otherwise z2 has one fixed phase
on that component. In its phase basis write f=Re z2, g=Im z4. Its
entire lower forcing is a real multiple of f, so T2f=T4g=0. The
function g cannot vanish identically since w4!=0, and (6.3) gives
g^3=c_J tau f^5. At an adjacent endpoint this forces g flat; then
w4=Re(z4)g'-g(Re z4)' is flat, a contradiction. At two positive
component endpoints it gives two zeros of g, contradicting the strictly
monotone phase ratio. This proves w4 flat. The complete original F4
was reduced, not removed, in taking its imaginary part in this basis.

For the source assertion in (S5b), a smooth complex germ z with nonflat
Taylor series and flat Im(conj(z)z') has one constant real phase in its
entire Taylor series. Indeed rotate its first nonzero coefficient to
be real, at order p. If its imaginary series had a first nonzero term
at order q>p, the current would have nonzero leading coefficient
(q-p) times the product of those two coefficients at degree p+q-1,
contradicting flatness. Apply this separately to z2 and z4 when their
series are nonzero. Flat Delta makes the two lines agree if both are
nonflat; if one is flat the other determines the line. Every coefficient
of W2,W3,W4,W5, and hence of a_(i,1),a_(i,2),a_(i,3),a_(i,4), is a real smooth
linear differential expression in z2,z4. Real operations preserve that
common line modulo flat germs. This proves the source-jet conclusion
on both walls and retains every forced lower derivative. No statement
is made that these source functions have constant phase off the endpoint
or that the higher complete source has rank one.

## 9. First full surviving source: n=6

At n=6 there are two lower coordinates u=z2 and v=z4. Keep the full
W2,...,W5 in (8.2)--(8.3), including v and its entire odd response.
The degree-six and degree-seven particular sections with z6=0 are
exactly

 Gcal6=-Q0 W4-Q1 W3-Q2 W2,
 W6^0=P6 Gcal6+[-S_(1,6)-(P6Gcal6)(v_1)]C6,
 Gcal7=-Q0 W5-Q1 W4-Q2 W3-Q3 W2,
 W7^0=P7 Gcal7+[-S_(1,7)-(P7Gcal7)(v_1)]C7
                   +[-S_(2,7)-(P7Gcal7)(v_2)]H7/sin(7pi/2). (9.1)

Each S in (9.1) is the full finite binomial sum (2.2), using W6^0
where needed. The complete first surviving load is the following
single finite expression:

 F6=Pi8[-Q0 W6^0-Q1 W5-Q2 W4-Q3 W3-Q4 W2]
                           +8[S_(1,8)^0-S_(2,8)^0].       (9.2)

The superscript means use W2,...,W7^0, not a truncated wall sum.
Formula (2.2) expands it with all graph coefficients up to degree7.
Equations (2.1), (2.2), (8.1)--(8.3), and (9.1)--(9.2) are a
checkable finite recurrence for EVERY coefficient of F6. It uses at
most derivatives through order6 of u and order4 of v before projection,
with the actual curvature, twist, k and wall coefficients. No remainder
or unknown forcing is hidden in its definition. Adding A=z6 restores
A H6 and -6A(a C7+e H7); their combined residual is K6 T6 A,
K6=48/7. The degree-eight free harmonic z8 has no contribution here.

For a completely explicit finite rule for the reduced b coefficients,
write (8.4) as a sum of real coefficient functions times u^(a) and
(9.2) as sum p_a u^(a)+sum q_a v^(a), with finite sums. Let

 d_0=1, d_(a+1)=d_a'+alpha2 d_a,
 b42=-[sum (coefficient of u^(a) in F4)d_a]/(K4 tau),
 B4=[[alpha2,0],[b42,alpha4]],
 e_(u,0)=(1,0), e_(v,0)=(0,1),
 e_(h,a+1)=e_(h,a)'+e_(h,a)B4,
 (b62,b64)=-[sum p_a e_(u,a)+sum q_a e_(v,a)]/(K6 tau).   (9.3)

This is the full forcing map in (S10). Coefficients involving tau may
be divided only at interior component points. Derivatives of these
coefficients are included in the recurrence. It is not a uniform
endpoint estimate or a replacement by principal coefficients.

Set Delta=Im(conj(u)v), D26=Im(conj(u)A), D46=Im(conj(v)A).
Differentiate them using the three COMPLETE rows (S10). The results are

 Delta'=(alpha2+alpha4)Delta,
 D26'=(alpha2+alpha6)D26+b64 Delta,
 D46'=(alpha4+alpha6)D46+b42 D26-b62 Delta,
 w_A=-b62 D26-b64 D46.                                  (9.4)

All off-diagonal source terms are visible. The conormal matrices from
Section7 have determinants8 and -8 on the u,v block. Thus the two
ORIGINAL lower-source determinants are 8Delta and -8Delta, proving
(S11). Rank transfer makes Delta nonzero on every component under
consideration. The actual lower coefficients and their conormals are
flat at0; hence these nonzero determinants are flat there. The law
integrates exactly on each component to

 Delta_i(s)=Delta_i(s_*)|tau(s_*)|/|tau(s)|
                    exp(-8 int_(s_*)^s delta/tau).        (9.5)

No component constant is required to agree with a different component.

For completeness, the ORIGINAL transverse and longitudinal currents on
each wall have the following lowest possible normal coefficients:

 Im(conj(q_i)q_(i,r))=2Delta_i r^3+O(r^4),
 Im(conj(q_i)q_(i,s))=-2(delta/tau)Delta_i r^4+O(r^5).     (9.5a)

Indeed a_(i,1)=2u, a_(i,2) is a real multiple of u, and
a_(i,3)=c_(i,4)v+p_i u with c_(1,4)=4,c_(2,4)=-4 and real p_i after the COMPLETE
interior lower reduction. All lower current terms therefore vanish.
The r^3 transverse term is 2Im(conj(a_(i,1))a_(i,3)). The r^4
longitudinal term is
Im(conj(a_(i,1))a_(i,3)'+conj(a_(i,3))a_(i,1)')
=(alpha4-alpha2)Delta_i=-2(delta/tau)Delta_i.
Derivatives of p_i and the complete b42 source multiply |u|^2 and are
real, so their cancellation here has been accounted for. By the direct
undivided conormal map, this coefficient extends as a smooth flat
function at0. This assertion concerns the product in (9.5a), never a
separate bound on delta/tau.

The first-two-row identity Delta^3=c_J tau |u|^8 also follows here
by exactly the calculation in (8.6). In the n=6 same-origin case both
Delta and u are flat at0, so it supplies a necessary relation without
the nonflat determinant contradiction used in Section8.1.

Since u,v are independent real columns, A=x_0u+y_0v uniquely with
x_0=-D46/Delta,y_0=D26/Delta. The complete coordinate equations are

 x_0'=(alpha6-alpha2)x_0+b62-b42 y_0,
 y_0'=(alpha6-alpha4)y_0+b64.                             (9.6)

Direct multiplication gives

 Im(conj(A)A')
 =Delta[x_0y_0'-y_0x_0'+(alpha4-alpha2)x_0y_0-b42 y_0^2]
 =Delta(x_0 b64-y_0 b62).                                (9.7)

Thus (9.7) evaluates the proposed comparison, rather than merely
pointing to division by a flat function. In the actual same-origin
branch w_A=s^(M6-1)(omega+O(s)), omega!=0. A flat Delta cannot make
the right side small because its COMPLETE coefficient is exactly
w_A/Delta. For every integer N>=0,

 |s|^N |x_0 b64-y_0 b62| -> infinity                     (9.8)

along the relevant component points tending to0. To check this claim,
use |w_A|>=c |s|^(M6-1) and flatness |Delta|<=C_L|s|^L with
L>N+M6-1, increasing L once more if necessary. The constants are
for the fixed actual smooth fields, not chosen uniformly over pairs.

On the other hand, the undivided row gives the FULL source identity

    Im(conj(A)F6)=-K6 tau w_A
            =-(48/7)tau s^(M6-1)(omega+O(s)).             (9.9)

Both sides are flat at0. In fact F6 itself is flat, since every earlier
section is flat and its finite construction is smooth before division.
Equations (9.8)--(9.9) are compatible. They exhibit the precise
amplification and compensating source left by this method. They do NOT
construct such a physical pair or prove that the necessary conditions
are jointly realizable by a complete physical solution. They also do
not supply an opposite bound on any actual source quantity.

For n>6, the same complete finite construction yields the exterior-square
minor equation D'=B_<n D+D B_<n^T for the actual lower phase matrix,
and the last current row is always
K_n tau w_n=-Im(conj(z_n)F_n). All source coefficients remain those of
(2.1)--(2.5), (6.1). At least one lower conormal minor must be nonzero
on each relevant component, but every such minor is flat at0. No claim
that a particular two-row minor stays nonzero is made beyond the n=6
case, where there are exactly two lower rows.

## 10. The full original relative source and why it adds no opposite bound

This paragraph records the global source accounting without importing
the regular-C small-radius estimates or reusing them as another physical
constraint. Let U_i^0 be zero in D_i and equal U_i in G_i. Zero wall
trace gives U_i^0 locally H^1. Integration by parts against a compact
smooth test function gives

 (Delta+k^2)U_i^0=q_i delta_(Gamma_i).

The sign is plus because the exterior-domain boundary normal is -nu_i.
Set w_rel=U_1^0-U_2^0 and S=q_1 delta_(Gamma_1)-q_2 delta_(Gamma_2).
Equal data give w_rel=0 outside a ball, so it is compactly supported
and Lw_rel=S, L=Delta+k^2. In hidden common fluid its value is U_1-U_2;
it is not declared zero. In a one-material/other-fluid region it retains
the corresponding own field. This zero extension asserts no PDE in
material for either original field.

For any smooth cutoff chi_R near gamma(0), the EXACT equation is

 L(chi_R w_rel)=S_R+f_R,
 S_R=chi_R S,
 f_R=2 grad chi_R dot grad w_rel+(Delta chi_R)w_rel.        (10.1)

For every entire Helmholtz test phi, distributional integration by parts
gives <S_R,phi>=-<f_R,phi>. Also <S,phi>=0, hence the complete
complementary original source S_R^out=(1-chi_R)S obeys

    <S_R^out,phi>=-<S_R,phi>.                            (10.2)

Both annular commutator terms and all hidden-fluid values are present.
With plane tests exp(-ik omega dot(x-gamma(0))), (10.2) says the exact
radiation columns of the complementary source are the negatives of the
local columns, for each of the two real phases. Their four-column Gram
matrix is [[G_R,-G_R],[-G_R,G_R]], with the actual full local Gram G_R.
This equality is independent of the order M and supplies compensation,
not an independently smaller complementary source.

The accepted regular-C moments involving A(0),A'(0) have a determinant
proportional to w(0); this quantity is zero here whenever M>1. It would
be invalid to obtain a new full-radiation exponent by replacing w(0)
with omega and shifting its power of R. The arbitrary actual Z and
later sections can contribute at earlier TOTAL orders, as (7.5) shows.
The valid new powers computed here are the specified conormal coefficients
and mixed tangential-normal determinants (7.6)--(7.7). A new radiation
asymptotic would have to apply the ENTIRE maps (2.1)--(2.4), (7.1)--(7.2)
through the required total degree before taking a limit; none is assumed.
Even if such a local moment were nonzero, (10.1)--(10.2) already retain
its exact original-source and commutator compensation.

## 11. Optional exact straight-arc check and retained resonances

If the original arc is straight, x=y=0, the actual definitions give
D=-C' and V=k^2 C. Hence M_r=r+2 and

 L_r u=C u''-(r+1)C'u'
           +[(r+1)(r+3)B-(r+1)C''/2+k^2 C]u.             (11.1)

The full recurrence (S2) still includes every derivative of B,C and
the source. No value of these functions is freely prescribed. As an
exact CONDITIONAL subcase only, if the actual functions also obey
C=c1 s and B=0 on I, then (11.1)/c1 is
s u''-(r+1)u'+k^2 s u. Its homogeneous recurrence is

    j(j-M_r)u_j+k^2u_(j-2)=0, u_(-1)=u_(-2)=0.           (11.2)

Here M_r=r+2 is positive even. Before j=M_r all odd coefficients
vanish, and the even recurrence gives

 rho_r=c1*k^(M_r)/[4^(M_r/2-1)((M_r/2-1)!)^2] !=0.       (11.3)

Indeed u_(2h)=k^2 u_(2h-2)/[2h(M_r-2h)] for 1<=h<M_r/2;
the resonance is c1 k^2 u_(M_r-2). This evaluates its ENTIRE coefficient
in that exact subcase. The scalar smooth kernel has dimension one and
order M_r. It forbids same-origin rank two at every r in that subcase,
while still leaving different physical normal origins. It does not
realize the subcase geometrically or conclude a general pair exclusion.

## 12. Result of the complete comparison

The paid implication is the singular smooth-domain/resonance restriction
and the extension of the actual lower-source rank theorem to simple-C
endpoints, including same-origin n=2 and n=4 and the separately proved
distinct-origin (2,4) exclusion. The first remaining actual
block n=6 is fully displayed in (8.1)--(9.3), its original conormal
determinants in (9.4)--(9.5), and its evaluated comparison in (9.7)--(9.9).
An exclusion of that block requires an independent restriction on this
full forced source or on its complete geometry. Such a restriction has
not been proved. Other different later origins remain independently possible
under these necessary conditions. General N/X/CB/SC remain OPEN.

## 13. Direct predecessors and inherited analytic source interfaces

The direct mathematical predecessors of this whole proof are precisely
13151e527ea18cb0, 352e15c5acb74e86, e134fee5ad2d6fa8 and
2c98210dc59fde04. Their respective uses are the complete zero-arc
operator/current/interval alternatives; the undivided operator and full
finite tower including tau-flat implies delta-flat; the lawful common
exposed own-fluid jet; and finite full boundary order for each nonzero
actual real phase. The regular-C facts d7d67e80115d22f9 and
c199c6b3b0cd3c89 identify overlapping algebra and excluded scope
transfers, but are not additional premises of this proof. All algebra
needed here is reconstructed in Sections 2 and 7--11. No independent
review, source-memory claim, or MAIN26 advice is a proof premise.

For traceability, the standard analytic interfaces inherited through
these accepted facts are recorded here with their original locations.
They establish no extra singular scalar theorem or physical source
estimate. The following statements are paraphrases in explicit notation.

### 13.1. Analyticity and continuation in an actual open fluid

Source identifier HunterPDE2: John K. Hunter, Notes on Partial Differential
Equations, Chapter 2, Theorem 2.10 and Corollary 2.11, printed pp.24--25,
author-hosted https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf; no arXiv ID.
A twice continuously differentiable harmonic function on an open subset
of Euclidean space is real analytic there. On a connected open set, two
harmonic functions with identical derivatives of every order at one
interior point agree throughout the set. The proof bounds Taylor
remainders by geometric decay on smaller balls and then uses the
open-and-closed set of equality of all derivatives.

For a real Helmholtz component u on an actual fluid, exp(kt)u(x) is
harmonic on that fluid times the real t-axis. This yields interior
analyticity and connected continuation there. Applied to U_1-U_2 it
propagates the exterior-ball equality only through E. It does not
identify a hidden fluid component or continue either field through
material. Finite boundary order itself is the separate internal result
2c98210dc59fde04, not a theorem attributed to Hunter.

### 13.2. Smoothness of an existing own-fluid Dirichlet solution

Source identifier HunterPDE4: Hunter, Notes on Partial Differential
Equations, Chapter 4, (4.34)--(4.35), Theorems 4.28, 4.30 and 4.31,
printed pp.114--116, https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf;
no arXiv ID. Let a be real symmetric and uniformly positive definite,
and let m be a nonnegative integer. If a has C^(m+1) coefficients,
f belongs to H^m, and u in H^1 weakly solves -div(a grad u)=f, then
u belongs to H^(m+2) on every compactly contained subdomain. On a bounded
C^(m+2) domain, the same conclusion holds up to its boundary when
u belongs to H_0^1. The estimates retain both the H^m norm of f and
the L^2 norm of u. The m=0 boundary case is Theorem 4.30; Theorem 4.31
gives the higher orders.

Here a is the identity before smooth boundary flattening. Localize the
existing zero-trace field inside a bounded smooth truncation of its own
fluid, put its k^2 u term and cutoff commutators on the right, and
bootstrap. The cutoff vanishes at the artificial outer boundary.
No spectral nonresonance or inverse Dirichlet operator is required.
Only the actual fluid side gains smooth boundary jets.

### 13.3. Outgoing asymptotics and equality outside a containing ball

Source identifier CWGLS2012: S. N. Chandler-Wilde, I. G. Graham,
S. Langdon and E. A. Spence, Numerical-asymptotic boundary integral
methods in high-frequency acoustic scattering, Acta Numerica 21 (2012),
DOI 10.1017/S0962492912000037, (2.9), Lemmas 2.5 and 2.7,
printed pp.104--106, https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In three dimensions an exterior Helmholtz solution satisfying the
uniform Sommerfeld condition partial_R u-iku=o(R^-1) has a smooth
far field with u(R omega)=exp(ikR)[F(omega)+O(R^-1)]/R uniformly
in omega. On a connected Lipschitz exterior, such a C^2 solution is
zero if its squared L^2 norm on spheres tends to zero.

Apply the latter result first outside a ball containing both obstacles.
Equal FF4 far fields make the difference O(R^-2), hence its sphere
L^2 mass tends to zero. The paper's F equals the present F/(4pi).
Section 13.1 then gives equality on E. This avoids any assumption that
the entire boundary of E is Lipschitz. The cited paper refers to
Colton--Kress for these proofs; no fresh reading of that book is claimed.

The original source locations and hypotheses above were checked in B10
and are carried into B11 by the preserved source-reading identities.
No new external search or new primary-source reading is claimed in B11. The direct mathematical entrances remain the four accepted
facts. Sections 3--4 prove the new smooth singular scalar existence,
every resonance and no-flat uniqueness internally. Sections 6 and 10
prove the required interior transport construction and relative-source
integration identities. No analytic Frobenius theorem, Borel theorem,
uniform divided-flat-source estimate or source-realizability theorem
is used.

## 14. Literal degree-five reconstruction and the complete degree-eight source

This section is part of the same whole proof attempt. It reconstructs
Sections 8--9 from (2.1)--(2.4), including the degree-six source and its
lower derivative matrix. It changes no sign in the frozen B10 formulas.
The accepted mathematical input is fact 352e15c5acb74e86, its exact tube
operator and equations (3.5)--(4.7). B10 itself and its rejection are not
mathematical premises. The calculation below is AUTHOR_UNVERIFIED and
does not override that rejection. No new verification was requested.

### 14.1. All four coefficients of the actual degree-five PDE

Use the physical hypotheses and symbols of the statement. Put
R2=X^2+Y^2, rho=xX+yY, beta=xi1 X+xi2 Y and
eta_geo=eta1 X+eta2 Y. Here eta_geo is D beta, whereas eta in the
interval I=(-eta,0) is an unrelated positive interval length.
Write D=partial_s-tau J, J=-Y partial_X+X partial_Y. The operators
needed through degree eight are, explicitly,

 Q0=D^2+K/4+k^2,
 Q1=2rho(D^2+K/4)+2beta D+eta_geo/2,
 Q2=3rho^2(D^2+K/4)+6rho beta D+3rho eta_geo/2+5beta^2/4,
 Q3=4rho^3(D^2+K/4)+12rho^2 beta D+3rho^2 eta_geo+5rho beta^2,
 Q4=5rho^4(D^2+K/4)+20rho^3 beta D
                               +5rho^3 eta_geo+25rho^2 beta^2/2. (14.1)

These are the five corresponding substitutions in (2.1). In particular,
the k^2 term occurs only in Q0. Derivatives act on the complete expression
to their right, including its coefficient functions.

Start with u=z2 and v=z4. The actual first transport row is T2u=0.
The degree-four PDE and the two wall values give (8.1)--(8.2), with
Q=(2tau u'+tau'u)/6=-delta u and J2=(f-b+6ae)u. More explicitly,

 W4(v1)=Q+J2=(-2b+6ae)u,
 W4(v2)=-Q+J2=(2f+6ae)u.                                (14.2)

Both are the negative lower wall shifts at degree four; vH4 vanishes
on both rays. The equality Q=-delta u is used only after T2u=0, as is
appropriate for these actual lower coordinates. An arbitrary test u
which fails that row cannot be assigned both actual degree-four walls.

Set A_a=au and A_e=eu only in this subsection. Then

 D(A_a C3+A_e H3)=Da C3+De H3,
 D^2(A_a C3+A_e H3)=Ua C3+Ue H3,

where Da,De,Ua,Ue are precisely (8.3). Thus

 -Q0W3=2(Ua+V0 au)C3+2(Ue+V0 eu)H3.

For the other source, D(uH2)=u'H2-2tau uC2 and
D^2(uH2)=F_H H2+F_C C2. The four product identities needed are

 XH2=(H3+R2 H1)/2,   YH2=(-C3+R2 C1)/2,
 XC2=(C3+R2 C1)/2,   YC2=(H3-R2 H1)/2.                 (14.3)

Every term of -Q1(uH2) is accounted for in this table. Columns mean
coefficients of C3,H3,R2 C1,R2 H1, respectively.

| Term | C3 | H3 | R2 C1 | R2 H1 |
| --- | --- | --- | --- | --- |
| -2rho F_H H2 | y F_H | -x F_H | -y F_H | -x F_H |
| -2rho F_C C2 | -x F_C | -y F_C | -x F_C | y F_C |
| -2beta u'H2 | xi2 u' | -xi1 u' | -xi2 u' | -xi1 u' |
| +4tau beta uC2 | 2tau xi1 u | 2tau xi2 u | 2tau xi1 u | -2tau xi2 u |
| -(K rho+eta_geo)uH2/2 | (Ky+eta2)u/4 | -(Kx+eta1)u/4 | -(Ky+eta2)u/4 | -(Kx+eta1)u/4 |

Adding the displayed -Q0W3 gives exactly SplusC,SplusH,SminusC,
SminusH in (8.3). In particular the actual last coefficient is

 SminusH=-xF_H+yF_C-xi1 u'-2tau xi2 u-(Kx+eta1)u/4.       (14.4)

No T2 substitution is required for this PDE calculation. The negative
term is already the literal submitted term, not a change proposed now.
Since Delta_perp(R2 C3)=16C3 and
Delta_perp(R2^2 C1)=24R2 C1, with the identical sine identities,
the P5 of (8.3) satisfies

 Delta_perp P5=-Q0W3-Q1W2.                               (14.5)

### 14.2. Both complete degree-five wall values and derivatives

The contributions from W2,W3,W4 to the degree-five wall shifts are

| Section | Wall 1 shift | Wall 2 shift |
| --- | --- | --- |
| W2 | 2cu | -2gu |
| W3 | -6ebu+6a^3u | -6afu-6e^3u |
| W4 | 2aP+4av | -2eP+4ev |

The second wall uses displacement -f2 in the X direction. Hence
S_(1,5)=-T1+4av and S_(2,5)=T2w+4ev. The required values are

 W5(v1)=T1-4av,   W5(v2)=-T2w-4ev.                     (14.6)

The ray values of the particular polynomial are

 P5(v1)=SplusC/16+SminusC/24,
 P5(v2)=-SplusH/16+SminusH/24.

As C5(v1)=H5(v2)=1 and C5(v2)=H5(v1)=0, (14.5)--(14.6)
determine uniquely the very W5 printed in (8.3):

 W5=P5+[T1-P5(v1)]C5+[-P5(v2)-T2w]H5
                                      -4v(aC5+eH5).     (14.7)

Indeed the difference of any two solutions is harmonic of degree five;
its two ray values kill both harmonic coefficients. The last displayed
term is harmonic and gives both retained v-wall responses.

For W5^0, differentiate (14.7) with v=0. Its two derivatives needed
at the next degree are

 partial_Y W5^0(v1)=SplusH/2-SminusH/6-5T2w=Z1,
 partial_X W5^0(v2)=5T1-SplusC/2-SminusC/6=Z2.           (14.8)

For example partial_Y P5(v1)=3SplusH/16+SminusH/24,
and the H5 correction contributes -5P5(v2)-5T2w.
These combine to the first formula. For the second,
partial_X P5(v2)=-3SplusC/16+SminusC/24 and the C5
correction contributes 5T1-5P5(v1). This checks both derivative
signs independently of a recollection of the accepted formula.

### 14.3. Entire F4: both walls and all three PDE summands

Set v=0 only to extract the lower forcing. The degree-six residual
uses W2,W3,W4^0,W5^0. Since sigma6=-1, its wall combination is
S_(1,6)+S_(2,6). Its contributions are

| Section | Contribution to S_(1,6)+S_(2,6) |
| --- | --- |
| W2 | 2(d1-d2)u |
| W3 | 12(a^2b-e^2f)u-6(ec+ag)u+2ae(a^2+e^2)u |
| W4^0 | 2P(b-f)-6J2(a^2+e^2) |
| W5^0 | aZ1-eZ2 |

This is exactly Sigma in (8.4). The normal-displacement signs in
the last row use (14.8), so it is aZ1-eZ2, not aZ1+eZ2.

For any quartic F=sum_(p=0)^4 F_p X^(4-p)Y^p the projection is

 Pi6 F=(F_0+F_4)/5-F_2/30.                              (14.9)

One can check this without evaluating an integral: for an arbitrary
degree-six polynomial V, its Laplacian coefficients are
(6-p)(5-p)V_p+(p+2)(p+1)V_(p+2). Applying the weights in (14.9)
gives 6(V_0+V_6), which is the integration-by-parts identity (2.4).
Delta_perp is onto quartics, so this determines Pi6 on every quartic.
In particular Pi6 C4=3/5, Pi6 C2=Pi6 H2=Pi6 H4=0 on the unit
circle, and Pi6 C0=1/3. The constant angular mode is retained.

Apply (14.9) to each complete PDE term. The results are

 Pi6(-Q0W4^0)=-3VJ/5,
 Pi6(-Q1W3)=6Zop/5,
 Pi6(-Q2W2)=2G/5,                                      (14.10)

with exactly VJ,Zop,G of (8.4). Here is an explicit expansion check
for the last two rows, with all products evaluated on the unit circle:

 Pi6(rho C3)=3x/10,       Pi6(rho H3)=-3y/10,
 Pi6(beta C3)=3xi1/10,    Pi6(beta H3)=-3xi2/10,
 Pi6(eta_geo C3)=3eta1/10, Pi6(eta_geo H3)=-3eta2/10,
 Pi6(rho^2 H2)=-2xy/15,
 Pi6(rho^2 C2)=7(x^2-y^2)/30,
 Pi6(rho beta H2)=-(x xi2+y xi1)/15,
 Pi6(rho beta C2)=7(x xi1-y xi2)/30,
 Pi6(rho eta_geo H2)=-(x eta2+y eta1)/15,
 Pi6(beta^2 H2)=-2xi1 xi2/15.                            (14.11)

For -Q1W3, the terms 4rho(Ua C3+Ue H3),
4beta(Da C3+De H3), and (K rho+eta_geo)(au C3+eu H3)
give 6Zop/5. For -Q2W2, use D^2(uH2)=F_H H2+F_C C2
and D(uH2)=u'H2-2tau uC2 in (14.1). The terms yield,
in order, (2/5)xyF_H, -(7/10)(x^2-y^2)F_C,
(2/5)S u', (14/5)tau E0u, (1/10)Kxyu,
(1/10)T0u, and (1/6)xi1xi2u. Since
F_C=-2(2tau u'+tau'u), their sum is 2G/5.
For -Q0W4^0, all radial P,Q terms retain frequency two and
have zero projection, including their higher tangential derivatives;
the only projected cosine coefficient is -VJ C4.

Combining the walls and (14.10) proves exactly

 F4=6[Sigma-VJ/10+Zop/5+G/15].                           (14.12)

Restoring vH4 and -4v(aC5+eH5) adds
(24/5)[tau v'+(tau'/2+5delta)v]. For the wall portion,
the shifts 4bv and 4fv survive and the quadratic products
-20aev and +20aev cancel. The PDE portion is
(3/5)4(2tau v'+tau'v). Thus the complete actual row is
K4 T4v+F4=0, K4=24/5, with no v-column omitted.

This derivation gives F4_B11=F4_B10. Applying the hypothetical
+4a tau xi2u variation from the old repair note to this original
would introduce a new discrepancy; it is not a repair to (14.12).

### 14.4. Explicit finite inverses and all degree-six to degree-eight walls

The following formulas expose the entire F6 calculation without an
unspecified inverse or unevaluated angular integral. If F has normal
degree four and G has normal degree five, their harmonic-free inverses
are

 P6 F=R2 F/20-R2^2 Delta_perp F/640
                                      +R2^3 Delta_perp^2 F/23040,
 P7 G=R2 G/24-R2^2 Delta_perp G/960
                                      +R2^3 Delta_perp^2 G/46080. (14.13)

These polynomials have no top harmonic, since every term is divisible
by R2. To verify their Laplacians, for F of degree l-2 use

 Delta_perp(R2^(q+1) Delta_perp^q F)
 =4(q+1)(l-1-q) R2^q Delta_perp^q F
                              +R2^(q+1) Delta_perp^(q+1)F.

The successive coefficients in (14.13) cancel every latter term;
Delta_perp^3 F=Delta_perp^3 G=0 at these degrees. This proves both
inverse identities and matches the P_l convention in (2.2).

Write W_j=sum_(p=0)^j w_(j,p) X^(j-p)Y^p, taking coefficients
outside 0<=p<=j as zero. In this subsection w_(j,p) is a monomial
coefficient, not a current. For j<=5 the polynomials are (8.2), (14.7)
with the full actual u,v; for j=6,7 they will be W6^0,W7^0.
Write A6=[r^6]f1, A7=[r^7]f1, B6=[r^6]f2, B7=[r^7]f2.
These are actual wall coefficients, including their factorials.

The entire degree-six shifts are

 S16=2d1u+c w31+2ab w32+a^3 w33+b w41+a^2 w42+a w51,
 S26=-2d2u-g w32+2ef w31-e^3 w30-f w43+e^2 w42-e w54.  (14.14)

For readability only in these finite formulas, w31 means w_(3,1),
and likewise for the other two-digit subscripts; S16 means S_(1,6).
After W6^0 is reconstructed below, the complete degree-seven shifts are

 S17=2A6u+d1 w31+(2ac+b^2)w32+3a^2b w33
       +c w41+2ab w42+a^3 w43+b w51+a^2 w52+a w61,
 S27=-2B6u-d2 w32+(2eg+f^2)w31-3e^2f w30
       -g w43+2ef w42-e^3 w41-f w54+e^2 w53-e w65.     (14.15)

After W7^0 is reconstructed, the complete degree-eight shifts are

 S18=2A7u+A6 w31+(2ad1+2bc)w32+(3a^2c+3ab^2)w33
       +d1 w41+(2ac+b^2)w42+3a^2b w43+a^4 w44
       +c w51+2ab w52+a^3 w53+b w61+a^2 w62+a w71,
 S28=-2B7u-B6 w32+(2ed2+2fg)w31-(3e^2g+3ef^2)w30
       -d2 w43+(2eg+f^2)w42-3e^2f w41+e^4 w40
       -g w54+2ef w53-e^3 w52-f w65+e^2 w64-e w76.     (14.16)

Here is a direct check that these lists are exhaustive. On wall1,
the q-th normal Taylor coefficient at v1 is w_(j,q); on wall2
it is (-1)^q w_(j,j-q). At target degree l the accompanying
coefficient is [r^(l-j+q)]f_i^q. Since f_i starts at degree two,
only 1<=q<=min(j,l-j) can occur. For j=2 the q=2 term is zero
because W2=2uXY. For j=3,4,5,6,7 the successive possibilities at
l=8 are q<=3,4,3,2,1, respectively. Expanding these powers gives
every term of (14.16). The same rule with l=6,7 gives (14.14)--(14.15).
Thus neither sixth/seventh wall coefficients nor cubic/quartic wall
shifts have been dropped.

### 14.5. Reconstructing W6, W7, and the full F6

Using the entire operators (14.1), set successively

 G6=-Q0W4-Q1W3-Q2W2,
 W6^0=P6G6+[-S16-(P6G6)(v1)]C6,
 G7=-Q0W5-Q1W4-Q2W3-Q3W2,
 W7^0=P7G7+[-S17-(P7G7)(v1)]C7
                              +[S27+(P7G7)(v2)]H7,
 G8=-Q0W6^0-Q1W5-Q2W4-Q3W3-Q4W2.                       (14.17)

The S17,S27 use the already constructed W6^0, and S18,S28 use
W6^0,W7^0. The sign of the H7 coefficient follows from H7(v2)=-1.
W6^0 has the specified first ray value and solves its PDE. Its second
ray value holds exactly when the already retained lower row
K4 T4v+F4=0 holds. Indeed (2.4) at degree six, or (14.9), gives

 6[W6^0(v1)+W6^0(v2)]=Pi6G6,
 Pi6G6+6(S16+S26)=K4 T4v+F4.

No first-wall convention is silently imposed as a two-wall solution
for arbitrary coordinates violating the lower row. On the actual
lower state this identity gives W6^0(v2)=-S26. For W7^0 both ray
values follow directly from (14.17); the remaining harmonic freedom
at degree six is exactly A H6, with A=z6, and has been set to zero
only to extract the load.

Write G8=sum_(p=0)^6 g_(8,p)X^(6-p)Y^p. The complete projection is

 Pi8G8=(g_(8,0)-g_(8,6))/7+(g_(8,4)-g_(8,2))/105.       (14.18)

For verification, apply these weights to the Laplacian coefficients
(8-p)(7-p)V_p+(p+2)(p+1)V_(p+2) of an arbitrary degree-eight V.
The interior V_2,V_4,V_6 coefficients cancel and the result is
8(V_0-V_8). Odd coefficients have zero weight. Surjectivity of the
Laplacian, also supplied by its harmonic-free inverse, and (2.4)
prove (14.18) on every sextic.

The promised fully specified finite differential expression is therefore

 F6=(g_(8,0)-g_(8,6))/7+(g_(8,4)-g_(8,2))/105
                                                   +8(S18-S28). (14.19)

Every symbol on its right is determined by (8.1)--(8.3), (14.1),
and (14.13)--(14.18); the free z6 and z8 do not occur. For a completely
componentwise use of the differential operators, on a degree-j
coefficient array w one has

 (D_j w)_p=w_p'-tau(p+1)w_(p+1)+tau(j-p+1)w_(p-1).      (14.20)

Apply this twice for D^2 and use ordinary finite polynomial products
for rho,beta,eta_geo. Equations (14.13)--(14.20) contain only
differentiation, additions, multiplications, and the displayed nonzero
integer divisions. They therefore determine every coefficient of F6,
not merely its principal part, even at tau=0. Derivative order is at
most six in u and four in v: W4 has orders two and zero, W5 has orders
two and zero, W6^0 has orders four and two, and W7^0 has orders four
and two; applying Q0 in G8 gives the asserted upper bounds.

These are exactly the five PDE terms and both full wall sums in (9.2).
The uniquely determined W5 agrees by (14.5)--(14.7); the even
harmonic-free choice and c6 agree by (14.13)--(14.14); the uniquely
determined W7 agrees by (14.15)--(14.17). Hence the whole F6 agrees
with the original (9.2) on the actual lower state. This comparison
does not require an estimate after division by tau.

Restoring A H6 and its full response -6A(aC7+eH7) changes the
degree-eight residual by K6 T6A, K6=48/7. The projected PDE term is
Pi8[C6]6(2tau A'+tau'A)=(4/7)6(2tau A'+tau'A).
The wall terms are 6bA and 6fA; the quadratic products from the odd
response cancel. Their contribution to the residual is 48delta A.
Together these are (48/7)[tau A'+(tau'/2+7delta)A]. A new z8H8
has zero transverse Laplacian and zero ray values, so cannot alter
this row. Thus (14.19) is the entire source of the actual A equation.

### 14.6. Full derivative-reduction matrix, including derivatives of b42

Work only in the interior of a component where tau!=0. Write
alpha=alpha2, beta4=alpha4, b=b42 in this subsection; this b is the
transport coefficient, not the wall coefficient b in other sections.
To avoid any numerical or symbolic omission, extract the real coefficient
functions in the complete expressions just derived as

 F4=r0 u+r1 u'+r2 u'',
 F6=sum_(a=0)^6 p_a u^(a)+sum_(a=0)^4 q_a v^(a).         (14.21)

These coefficient functions are defined by collecting the independent
formal derivative variables in (14.12) and (14.19), respectively.
The formulas defining them are finite and explicit above; no source
is replaced by an arbitrary function. Although a chosen raw extension
away from the lower equations need not obey both walls, the derivative
reduction below is applied to the actual lower state throughout.

Set d0=1 and d_(a+1)=d_a'+alpha d_a. In particular
d1=alpha and d2=alpha'+alpha^2. The complete second row is

 b42=-(r0+r1 alpha+r2(alpha'+alpha^2))/(K4 tau),
 B4=[[alpha,0],[b42,beta4]],       (u,v)'=B4(u,v)^T.      (14.22)

All derivatives of geometry in the r_a from (14.12) are included.
For the v-derivatives define c0=0,t0=1 and

 c_(a+1)=c_a'+alpha c_a+b42 t_a,
 t_(a+1)=t_a'+beta4 t_a.                               (14.23)

Induction and the product rule give
u^(a)=d_a u and v^(a)=c_a u+t_a v. The first three v rows are

 (c1,t1)=(b42,beta4),
 (c2,t2)=(b42'+(alpha+beta4)b42, beta4'+beta4^2),
 (c3,t3)=(b42''+(2alpha+beta4)b42'
       +(alpha'+2beta4'+alpha^2+alpha beta4+beta4^2)b42,
                       beta4''+3beta4 beta4'+beta4^3). (14.24)

Use (14.23) once more for the required fourth row and the d recursion
through order six. This is exactly e_(h,a+1)=e_(h,a)'+e_(h,a)B4,
with e_(u,a)=(d_a,0) and e_(v,a)=(c_a,t_a); hence it explicitly
includes b42',b42'',b42''' and derivatives of both diagonal entries.
The final complete entries are

 b62=-[sum_(a=0)^6 p_a d_a+sum_(a=0)^4 q_a c_a]/(K6 tau),
 b64=-[sum_(a=0)^4 q_a t_a]/(K6 tau).                   (14.25)

Thus the lower derivative matrix used in (9.3) also agrees, entry by
entry, after the actual complete rows are imposed. There is no
delta b42=-(5/6)a xi2 change to the original; that quantity was the
variation for a different, plus-sign input. Nor is there an induced
change to b62,b64 for this unchanged original.

The use of b as a temporary transport abbreviation ends here. All
remaining occurrences of b retain the original wall meaning unless
explicitly subscripted b42,b62,b64.

### 14.7. Both original sources and the remaining n=6 obstruction

The source map remains the exact two formulas (7.1)--(7.2), with
their positive real metric/gauge multipliers. On a nonzero component
its first and third normal coefficients have the form

 a_(1,1)=a_(2,1)=2u,
 a_(1,3)=4v+p1 u,   a_(2,3)=-4v+p2 u,

where p1,p2 are the complete real functions obtained from (14.20)--
(14.23) and the original graph substitutions. Consequently the two
actual minors are 8Delta and -8Delta with Delta=Im(conj(u)v).
For any pair a1=c u, a3=d v+p u with real constant c,d and real p,
their order-four longitudinal current coefficient is

 Im(conj(a1)a3'+conj(a3)a1')=cd(beta4-alpha)Delta.

Indeed the derivatives of p and the b42u forcing multiply |u|^2;
the imaginary parts cancel, and beta4-alpha=-2delta/tau. This
proves the actual S11a coefficients from the complete reduced rows,
including the source term. The undivided conormal map proves their
smooth flat extension; no separate bound on delta/tau is used.

Using the last complete row (14.25) gives all the minor equations
(9.4), and directly

 Im(conj(A)A')=-b62 Im(conj(u)A)-b64 Im(conj(v)A),
 Im(conj(A)F6)=-(48/7)tau Im(conj(A)A').                 (14.26)

The full compensation in (9.7)--(9.9) therefore stays in the whole
object, as do both annular terms and the complementary original source
of (10.1)--(10.2). No whole-source upper bound has emerged from this
reconstruction. The scalar smooth-domain argument, the n=2,n=4 and
distinct-origin (2,4) restrictions, and the full surviving n=6 comparison
are retained together. Higher origins and general N/X/CB/SC remain OPEN.

The precise audit conclusion is limited: the actual negative-sign B10
degree-five formula and its F4/F6 derivative reduction agree with the
general recurrence in this written reconstruction. This resolves the
literal-reason discrepancy on paper. It is neither a new accepted fact
nor an assertion that disagreement with the previous verdict establishes
the whole theorem. Only a later explicitly allocated native whole review
could change the present unaccepted status.
