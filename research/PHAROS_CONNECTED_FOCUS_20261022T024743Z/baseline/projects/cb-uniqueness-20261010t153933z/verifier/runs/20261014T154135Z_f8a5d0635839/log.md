started_at_utc: 2026-10-14T15:41:35.567960+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13b13-828e-72d3-a227-e90d3831d0eb
--------
user
Run_id: 20261014T154135Z_f8a5d0635839. Statement: # Simple-C endpoints: complete smooth resonance and actual two-source rank transfer

Author stage11r2b. Activation 20261014T075449Z, controlled round10.
PHAROS. Complete native-review candidate, preserving the B09 mathematical
statement. Its complete proof includes both original proof bodies below.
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
. Proof:
# Proof attempt — simple-C endpoint with its entire forced lower state

Complete B10 proof, Sections 1--6. Sections 7--12 below are the entire
B09 SOURCE_COMPARISON body and are part of this same proof. Symbols and
original physical hypotheses are fixed in the submitted statement.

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

Complete B10 proof, Sections 7--12, continuing the preceding body.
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

The original source locations and hypotheses above were checked during
this round. The direct mathematical entrances remain the four accepted
facts. Sections 3--4 prove the new smooth singular scalar existence,
every resonance and no-flat uniqueness internally. Sections 6 and 10
prove the required interior transport construction and relative-source
integration identities. No analytic Frobenius theorem, Borel theorem,
uniform divided-flat-source estimate or source-realizability theorem
is used.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json.
codex
I’ll use the three required verification skills in order to check the proof, its cited facts and external sources, then write the verdict to the requested JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md . ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n 'N/X|\"N\"|\"X\"|\"CB\"|\"SC\"|PROOF|SOURCE_COMPARISON|H_l|z_l' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
The first resonance after an even transverse leading order produces a real scalar transport equation along an orthogonal exposed curve. Its periodicity and regular-singular compatibility give geometric exclusions while retaining the actual one-sided complex field. This is a scoped candidate, not general CB uniqueness.
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc 'cat ../fact_graph/facts/13151e527ea18cb0.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 13151e527ea18cb0
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion

Author: stage11r2b. Project cb-uniqueness-20261010t153933z.
Stage 20261014T075449Z, author round02 frozen candidate. Execution backend PHAROS.
Status **AUTHOR_UNVERIFIED**. No fact_submit is authorized in this round;
none has been made. This manuscript is a single proof candidate, not a
new accepted fact. General N/X/CB/SC remain independently OPEN.

## 1. Complete physical statement and notation

Fix arbitrary k>0 and d in S^2 before choosing the obstacles, and retain
only p(z)=exp(ik d dot z), with coefficient exactly one. For j=1,2 let D_j
be nonempty bounded open subsets of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundaries
Gamma_j and connected own exteriors G_j=R^3 minus closure(D_j).
Let U_j=p+s_j be their actual sound-soft fields, locally H^1 to their
walls, satisfying (Delta+k^2)U_j=0 in the WHOLE G_j, U_j=0 on the WHOLE
Gamma_j, with outgoing s_j. Set

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed orthogonal curve gamma. Take its arclength s, oriented by
T=gamma'=nu_1 cross nu_2, where nu_j points out of the corresponding
material and into its own fluid. Write e_1=nu_2, e_2=nu_1 and

    T'=x e_1+y e_2,
    e_1'=-xT+tau e_2,       e_2'=-yT-tau e_1.

The real smooth functions x,y are curvature components. In the actual tube

    Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s),

write the original wall graphs, with their Taylor factorials included, as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

Here d_1,d_2 are graph coefficients, distinct from the obstacles D_j.
All graph coefficients are real smooth functions of s. All higher wall
coefficients remain the actual ones. A prime means d/ds.

Choose a nonempty connected open arc I of gamma on which tau is
IDENTICALLY zero. No extension of this condition outside I is assumed.
Under F_1=F_2, fact e134fee5ad2d6fa8 forces

    delta=b+f=0 on I, hence f=-b.                         (1.1)

All formulas below concern this actual zero-twist arc and use (1.1).
Define the four real geometric coefficients

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+x a'-y e',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                           +(x y''+y x'')/8+5x'y'/24.     (1.2)

The letters C,D,B,V in (1.2) are scalar functions, not a curve, obstacle,
or physical field space. For every positive even integer n define

    L_n A =
      C A''+[C'+(n+2)D]A'
       +[(n+1)(n+3)B+(n+1)D'/2+V]A.                     (1.3)

No coefficient in (1.2) divides by tau, C, D, or a field amplitude.

Here are the candidate conclusions.

(a) Suppose a real or complex actual phase combination u has all transverse
Taylor sections below n identically zero on an open subarc and has
nonzero section W_n=A(s)H_n there, in the real positive gauge

    h=1-xX-yY, W=h^(1/2)u, H_r=Im(X+iY)^r,
    C_r=Re(X+iY)^r, H_0=0, C_0=1.

Then n is positive even and its FIRST COMPLETE degree n+4 compatibility
is exactly L_n A=0. Its unscaled angular residual is

    n(n+4)/[(n+1)(n+3)] L_n A.                          (1.4)

The arbitrary harmonic amplitude Z(s)H_(n+2) at the next even degree
contributes zero to this row ONLY after including its whole degree n+3
wall response. The arbitrary degree n+4 harmonic also remains free in
this row. Neither function is set to zero in the actual tower.

(b) For the original-source assertions in this part, apply (a) to the
ORIGINAL COMPLEX common jet of U_1,U_2, and take its actual amplitudes
A and Z. Put w=Im(conjugate(A)A'). The undivided current law is

    (Cw)'+(n+2)D w=0.                                  (1.5)

On a connected subarc J where C is nowhere zero,

    C(s)w(s) exp((n+2) integral_(s_*)^s D/C)=constant.    (1.6)

This allows w to be nonzero. It is a restriction on the spatial phase
of the actual leading source, not a claim of constant phase.

Let q_j=partial_(nu_j)U_j on each original wall. In the two graph
coordinates r used above, the leading longitudinal current is

    Im(conjugate(q_j)partial_s q_j)
       =n^2 w r^(2n-2)+O(r^(2n-1)),                   (1.7)

for both j. More precisely, writing P=-(A''+(k^2+K/4)A)/[4(n+1)],
the leading potentially nonzero transverse current coefficients are

    Im(conjugate(q_1)partial_r q_1)
       =[2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)),
    Im(conjugate(q_2)partial_r q_2)
       =[-2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)).                          (1.8)

In particular Z disappears from (1.3), but does NOT disappear from the
actual conormal phase currents. No unknown current is discarded.

(c) On any J where C is nowhere zero, the two actual real phases have
the following exhaustive leading alternatives. Either their leading
coefficient image has real dimension two at one common n, in which case
w is nowhere zero for the complex leading A; or one constant phase
rotation gives distinct finite even section origins n<m, with real
nonzero leading sections A_n H_n and A_m H_m, respectively.
The functions A_n,A_m may have zeros; nonzero means nonzero as sections.

For the latter alternative put Q=A_n A_m and
W_nm=A_n A_m'-A_m A_n'. The FULL mixed-current relation is

    (C W_nm)' + (n+m+4)D W_nm/2
      =-(m-n)/2 [(D Q)'+2(n+m+4)B Q].                  (1.9)

The forcing on the right is retained. On a wall, replace A_n,A_m by
their corresponding constant real conormal multipliers; the same
relation holds for the resulting product and determinant.

If instead C=0 identically and D is nowhere zero on J, every first
coefficient has a one-dimensional real solution space and the actual
phases have two distinct origins after constant phase elimination.
Setting E_0=V-B-D'/2, their determinant has the more explicit form

    W_nm=(m-n)/D [E_0/((n+2)(m+2))-B]Q.                (1.10)

No assumption of common orders, common nonvanishing amplitudes, or an
order that stays constant across singular points is made.

(d) Here is an explicit original-pair exclusion. Suppose a subarc J of I
has C=D=0 identically, and at some s_0 in J there is a sign epsilon in
{1,-1} such that

    epsilon B(s_0)>=0,
    epsilon[15B(s_0)+V(s_0)]>0.                        (1.11)

Then F_1 cannot equal F_2. This is an actual condition on the unchanged
geometry and the originally fixed k. No geometric modification or
realization of prescribed coefficients is used.

More generally, the following FINITE POINT conditions suffice; C and D
need not vanish identically on a neighborhood. At a point s_0 in I assume

    C(s_0)=C'(s_0)=D(s_0)=0,
    c_*=C''(s_0)/2, d_*=D'(s_0),
    b_*=B(s_0), v_*=V(s_0).                           (1.12)

For positive even n and nonnegative integer m set

    I_n(m)=c_* m(m+1)+(n+2)d_* m
            +(n+1)(n+3)b_*+(n+1)d_*/2+v_*,
    R_*={(n,m): n>=2 even, m>=0 integer, I_n(m)=0}.    (1.13)

Equality F_1=F_2 necessarily implies that R_* contains at least TWO
DISTINCT pairs. The index n is the first normal degree with a nonflat
tangential coefficient at s_0; it need not be the first nonzero section
germ. The two phases can share n and have different m. Neither lower
flat section germs nor their forced successors are deleted.

Here is a finite geometric sufficient condition for exclusion. Put
e_*=15b_*+3d_*/2+v_*. Suppose one sign epsilon satisfies

    epsilon c_*>=0, epsilon d_*>=0, epsilon b_*>=0,
    epsilon e_*>=0,                                  (1.14)

and either epsilon e_*>0, or all of

    e_*=0,
    epsilon(2c_*+4d_*)>0,
    epsilon(20b_*+d_*)>0.                             (1.15)

Then R_* has at most one pair, so F_1 cannot equal F_2.
Condition (1.11) is included by c_*=d_*=0 and epsilon e_*>0.

There is also a useful straight-arc specialization not requiring
epsilon d_*>=0. If x=y=0 on I and C(s_0)=C'(s_0)=0, then
d_*=-2c_*, v_*=0. The sufficient test

    epsilon c_*>=0, epsilon(b_*-c_*)>0                (1.16)

also excludes equality for every actual positive even origin.

At such a straight-arc point with c_*!=0, equality also necessarily
requires b_*/c_* to be a rational number at most one whose reduced
numerator and denominator are both odd (the numerator may be negative).
This arithmetic concerns a double zero of C inside the zero-twist
class, not a finite-order zero of tau.

For the general coefficients in (1.12), equality forces c_*,d_*,b_*
to be linearly dependent over Q. Indeed the two distinct indicial
equations eliminate v_* and leave a nonzero rational linear relation.
No such rational dependence is assumed for an arbitrary original pair.

Finally, (1.12)--(1.16) and the two-index necessity remain valid if the
zero-arc hypothesis is replaced by tau being FLAT at s_0: every
s-derivative of tau vanishes there. In this extension delta is flat
by accepted 352e15c5acb74e86. Only the indicial assertions and their
exclusions are extended. The exact interval equation (1.3) and its
interval current laws are NOT asserted where tau is nonzero.

(e) The row is not an identity on the zero-twist class: its coefficient
of the independently occurring fifth-wall difference is
(n+1)(n+3)(d_1-d_2)A. Special geometries can make the row identically zero.
Section 10 gives a fully evaluated next independent whole row in a
precise such subclass and states why no universal finite independent
row exists for every smooth zero-arc geometry.

(f) Here is a separate WHOLE-LOOP specialization. Assume, in addition,
that tau=0 on the entire original closed curve, not merely I. All
coefficients in (1.2) are then periodic. If one sign epsilon satisfies

    epsilon C>0 everywhere on the loop,
    epsilon B<=0 everywhere,
    epsilon H<=0 everywhere, H=15B+V-D'/2,
    at least one of B,H,D' is not identically zero,   (1.17)

then F_1 cannot equal F_2. This additional conclusion is not used to
extend an arbitrary zero arc around the whole loop. Under the three
sign conditions, the exact remaining first-row borderline is
B=H=D'=0 identically. Then V=0, D is constant and every positive
even n has a one-dimensional real periodic constant kernel for L_n.
No exclusion of that borderline by this first-row test is claimed.

All these conclusions are finite one-sided jet assertions. They assert
neither convergence of an infinite tower nor a Helmholtz extension into
material, equality in hidden fluid, extra observed incidence, removal of
resonant kernels, or general N/X/CB/SC uniqueness.

## proof
# Proof for the zero-twist successor and two-phase exclusions

All symbols and original-pair assumptions are defined in STATEMENT.md.
Status AUTHOR_UNVERIFIED; no fact_submit authorized or made.

## 2. Actual own-fluid entrance and finite origins

We use accepted e134fee5ad2d6fa8 for the common exposed jets and undivided
leading transport, and accepted 2c98210dc59fde04 for finite boundary order
of EVERY actual nonzero real phase and the complete source/current scope.
The carrying finite operator and full raw row in accepted
352e15c5acb74e86 and 5c672a0e2a039ba2 were read; Sections 3--6 below
derive the zero-arc row directly, without importing their divided
nonzero-twist reductions.

Equal complete complex far fields give U_1=U_2 only on E. In a small
chart at an exposed transverse point, the two fluid defining functions
and s form coordinates. Their common positive quadrant is connected.
Exposure makes it meet E, so it lies in E. All derivatives agree there;
their smooth own-fluid boundary limits give the common full jet.
Both actual wall traces may be substituted into that jet. A smooth
extension merely names the jet and is not asserted to solve any PDE in
material.

Let the real space of actual fields be
mathcal P=span_R{Re U_1,Im U_1}. Every nonzero real linear combination
is a nonzero constant multiple of Im(exp(-i theta)U_1). On the ray Rd
its incident part is a sine of nonzero amplitude and its scattered
part is O(R^-1). It is not identically zero in connected G_1.
Thus dim_R mathcal P=2. Fact 2c98210dc59fde04 supplies finite full
boundary order for every nonzero member at every original wall point.

For any such member, the transverse sections cannot all vanish
identically on any open arc: all their s derivatives would then vanish
at each arc point, making the entire boundary jet zero. Hence there is
a least nonzero section degree on every chosen open arc.
At a chosen s_0 one can instead take the least degree with nonzero
section GERM. There are only finitely many lower degrees; their zero
germs vanish identically on a common neighborhood of s_0. This preserves
possible pointwise order increases and amplitudes that vanish at s_0.

The lowest PDE is Delta_perp W_n=0. The two tangent-wall values kill
C_n and require n even for H_n. Constants and linear polynomials cannot
survive both axes. Thus n>=2 is even and W_n=A H_n, with A a nonzero
section or germ as appropriate. No division by A occurs below.

For orientation comparison with e134fee5ad2d6fa8, its coordinates are
(u,v)=(Y,X), its twist is -tau, and its cubic derivatives are
beta_1=6b,beta_2=-6f. If sigma=(-1)^(n/2), its leading amplitude is
-sigma A. Its undivided transport becomes

    tau A'+[tau'/2+(n+1)(b+f)]A=0.

Its zero-arc conclusion gives (1.1) without requiring A nowhere zero.

## 3. Exact zero-twist operator and the first two corrections

On I, the tube metric is h^2 ds^2+dX^2+dY^2, with
rho=xX+yY and h=1-rho>0 after shrinking the tube.
Write beta=rho'=x'X+y'Y and beta'=x''X+y''Y.
The inverse-metric formula and product differentiation give

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 partial_s^2+h^-3 beta partial_s,

    [Delta_perp+partial_s(h^-2 partial_s)+k^2+K/(4h^2)
                    +beta'/(2h^3)+5beta^2/(4h^4)]W=0.   (3.1)

For example partial_s h^-1/2=beta h^-3/2/2 and its second derivative
is beta' h^-3/2/2+3 beta^2 h^-5/2/4. The transverse first derivatives
cancel under the gauge. The longitudinal first derivatives combine
to 2 beta h^-3 partial_s. These facts give every term in (3.1).

Set V_0=k^2+K/4. The operator terms of normal degrees zero, one and two
outside Delta_perp are

    Q_0=partial_s^2+V_0,
    Q_1=2rho partial_s^2+2beta partial_s+(K rho+beta')/2,
    Q_2=3rho^2 partial_s^2+6rho beta partial_s
                      +3K rho^2/4+3rho beta'/2+5beta^2/4. (3.2)

Every derivative acts on the complete expression to its right.
The full equations through the requested row are

    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-Q_0 W_n,
    Delta_perp W_(n+3)=-Q_0 W_(n+1)-Q_1 W_n,
    Delta_perp W_(n+4)=-Q_0 W_(n+2)-Q_1 W_(n+1)-Q_2 W_n. (3.3)

No higher operator term can reach the last source degree n+2.

For r2=X^2+Y^2 and integers h>=0,q>=0,

    Delta_perp(r2^q H_h)=4q(h+q)r2^(q-1)H_h,
    Delta_perp(r2^q C_h)=4q(h+q)r2^(q-1)C_h.           (3.4)

The q=0 right sides are zero, H_0=0 and C_0=1.
Let M=n+1, L=n+3, N=ML and sigma=(-1)^(n/2).
The degree n+1 wall requirements uniquely give

    W_(n+1)=-nA[a C_(n+1)+e H_(n+1)].                (3.5)

Their values are -nAa and -sigma nAe on the two rays.
Define

    P=-[A''+V_0 A]/(4M),
    J_n=n[-b+M ae]A.                                 (3.6)

Then the complete degree n+2 section is

    W_(n+2)=r2 P H_n+J_n C_(n+2)+Z H_(n+2).          (3.7)

Indeed its required ray values are A[-nb+nM ae] and
sigma A[nb-nM ae], respectively. The first is J_n and the second
is -sigma J_n. The radial H_n term and the free H_(n+2) vanish there.
The leading compatibility is identically zero because tau=b+f=0,
but the particular radial term P and the arbitrary Z remain.

## 4. Entire odd response and both fifth-order wall shifts

For a scalar u define

    H_op u=u''+V_0 u,
    R_x u=x u''+x'u'+(Kx+x'')u/4,
    R_y u=y u''+y'u'+(Ky+y'')u/4.

For the column with named representative Z=0, the four angular source
coefficients of -Q_0 W_(n+1)-Q_1 W_n are

    S_+C=n H_op(aA)+R_y A,
    S_+H=n H_op(eA)-R_x A,
    S_-C=-R_y A,             S_-H=-R_x A.             (4.1)

Plus modes have frequency n+1 and minus modes frequency n-1.
They follow by XH_n=(H_(n+1)+r2 H_(n-1))/2,
YH_n=(r2 C_(n-1)-C_(n+1))/2 and the corresponding cosine identities.
The V_0 terms, curvature derivatives and A' terms are all present.

A particular polynomial is

    P_3=r2[S_+C C_(n+1)+S_+H H_(n+1)]/[4(n+2)]
          +r2^2[S_-C C_(n-1)+S_-H H_(n-1)]/(8M).      (4.2)

Write A_c=(n^2+3n-1)/3 and

    T_1=n[(-c+M e b-A_c a^3)A-aP],
    T_2=n[(-g+M a b-A_c e^3)A-eP].                   (4.3)

These are the required degree n+3 ray values, the second divided by
sigma. On wall 1 the shifts from W_n,W_(n+1),W_(n+2) are

    nAc-n(n-1)(n-2)Aa^3/6,
    -nM A e b+n^2 M Aa^3/2,
    n a P,

whose negative sum is T_1. On wall 2, after division by sigma, they are

    nAg-n(n-1)(n-2)Ae^3/6,
    -nM A a b+n^2 M Ae^3/2,
    n e P,

whose negative sum is T_2. Thus both exact substitutions are retained.
Writing v_1=(1,0),v_2=(0,1), the entire representative is

    W_(n+3)^0=P_3+[T_1-P_3(v_1)]C_(n+3)
                      +[P_3(v_2)/sigma-T_2]H_(n+3). (4.4)

Its two needed graph-normal derivatives, divided on wall 2 by sigma,
are

    Z_1=S_+H/2-S_-H/(2M)-L T_2,
    Z_2=L T_1-S_+C/2-S_-C/(2M).                      (4.5)

Here Z_1,Z_2 are derivative abbreviations, not the free function Z.
Differentiation of (4.2)--(4.4) proves (4.5). The plus-mode pair supplies
2(n+2), the minus-mode pair supplies 4, and the second-ray sine signs
at frequencies n+1,n-1,n+3 are sigma,-sigma,-sigma.

At degree n+4, let Sigma be wall 1's complete lower shift minus sigma
times wall 2's. Its four parts are

| Lower section | Contribution to Sigma |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)b(a^2+e^2)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M b(a^2+e^2)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | 2nbP-M(n+2)J_n(a^2+e^2)/2 |
| W_(n+3)^0 | aZ_1-eZ_2 |

Every graph-composition factorial is included: the cubic normal shift
from W_n has coefficient a^2b/2 or e^2f/2; the W_(n+1) shifts use
c,g; ab,ef; and a^3/6,e^3/6. The degree n+2 radial term has first
normal derivative nP on each ray after the second-ray normalization.
The cosine term has second normal derivatives -M(n+2)J_n and
+M(n+2)J_n. These give the table, with f=-b.

The full free response omitted only in the named representative is

    W_(n+3)-W_(n+3)^0
        =-(n+2)Z[a C_(n+3)+e H_(n+3)].               (4.6)

It is harmonic and supplies both quadratic shifts of Z H_(n+2).
Thus setting Z=0 in (4.1)--(4.5) has not removed Z from the actual state.

## 5. Projection of the complete PDE source, including n=2

Put r=n+4 and
Pi_r F=integral_0^(pi/2) sin(r theta)F(cos theta,sin theta)dtheta.
For any homogeneous degree-r polynomial Q,

    Pi_r Delta_perp Q=r[Q(v_1)-sigma Q(v_2)].          (5.1)

This follows by integrating the angular equation
Delta_perp Q=Q_thetatheta+r^2Q twice. Its endpoint sine values are
zero and cos(r pi/2)=sigma.

The needed elementary integrals are

    Pi_r H_n=Pi_r H_(n+2)=Pi_r H_(n-2)=Pi_r C_n=0,
    Pi_r C_(n+2)=r/[2(n+3)],
    Pi_r C_(n-2)=r/[6(n+1)].                          (5.2)

For n=2 the last cosine is C_0=1 and its integral is 1/3, agreeing
with (5.2); H_0 is zero, not an independent mode.
Product-to-sum uses signed frequencies before merging coincident
terms. No division by n-2 or dropping a zero-frequency cosine occurs.

For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta), giving

    Pi_r(rho^2 H_n)=-nr xy/(6N),
    Pi_r(rho beta H_n)=-nr(xy'+yx')/(12N),
    Pi_r(rho beta' H_n)=-nr(xy''+yx'')/(12N),
    Pi_r(beta^2 H_n)=-nr x'y'/(6N).

The mixed identities follow by bilinear polarization of the rho^2
identity. Also
Pi_r(rho C_(n+1))=xr/(4L),
Pi_r(rho H_(n+1))=-yr/(4L), with x,y replaced by their derivatives
for beta or beta'. These identities evaluate every term of (3.2).

Define

    G_A=xy A''+(xy)'A'
            +[Kxy/4+(xy''+yx'')/4+5x'y'/12]A.        (5.3)

The COMPLETE source projection for the representative is

    Pi_r[-Q_0 W_(n+2)^0-Q_1 W_(n+1)-Q_2 W_n]
      =-r H_op(J_n)/(2L)
        +nr[R_x(aA)-R_y(eA)]/(2L)+nr G_A/(2N).       (5.4)

The radial P H_n part retains frequency n under Q_0, so its projection
is zero, including all derivatives of P. This explains the disappearance
of apparent A'''' terms; they have not been discarded as small.
Equations (5.1) and the actual ray values -S_1,-S_2 give raw residual

    R_n[A]=r[ Sigma-H_op(J_n)/(2L)
                     +n(R_x(aA)-R_y(eA))/(2L)+nG_A/(2N)]. (5.5)

For the free Z column at order j=n+2, Q_0(ZH_j) contains only H_j;
its projection at degree j+2 is zero. The two complete wall shifts
from ZH_j and -jZ[a C_(j+1)+e H_(j+1)] cancel their quadratic-wall
products and leave j(j+2)(b+f)Z=0. This is also the undivided
K_j T_j Z, with K_j=j(j+2)/(j+1). There are no Z'',Z',Z terms in
(5.5) after the whole response is restored. A free H_(n+4) has zero
Laplacian and both ray values zero; it is absent from this row.

## 6. All-degree collection and the scalar pencil

The table in Section 4 and (4.5) simplify before expanding derivatives.
Set

    B_geom=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2).

Then

    Sigma/n =
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
        +[-a R_x A+e R_y A]/(2M)
        -(b+L ae)H_op A/(2M).                        (6.1)

For explicit arithmetic, the b(a^2+e^2) coefficient is
(n^2+5n-2)/2+M(n+2)/2-LM=-3.
The ae(a^2+e^2) coefficient is
nM(n-1)/6-M^2(n+2)/2+L(n^2+3n-1)/3=-2.
The ag+ec coefficient is L-M=2. The remaining derivative terms are
exactly the last three summands in (6.1).

Insert (6.1) and J_n=n(Mae-b)A into (5.5). Dividing only by the nonzero
integer nr gives the COMPLETE unreduced expression

    R_n[A]/(nr)=
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
      -(b+L ae)H_op A/(2M)
      +[-a R_x A+e R_y A]/(2M)
      -H_op((Mae-b)A)/(2L)
      +[R_x(aA)-R_y(eA)]/(2L)+G_A/(2N).              (6.2)

Collect A'',A',A after multiplying by N. The three coefficients are

    A'':  -2ae-b-ax+ey+xy/2 = C,
    A':   M[2(ae)'+b'+x a'-y e']
                      -ax'+ey'+(xy)'/2 = C'+(n+2)D,
    A:    N[B_geom-a'e']+M D'/2+V.                  (6.3)

For the first line,
ae[1-L/(2M)-M/(2L)]=-2ae/N, and
-b/(2M)+b/(2L)=-b/N. The two R terms contribute
(-ax+ey)/N, and G_A contributes xy/(2N).
For the second line the product rule gives the printed coefficient
directly. The identity
C'+D=-ax'+ey'+(xy)'/2 then gives its alternative form.
For the last line, the second derivatives of ae combine to
(ae)''/L and those of b to b''/(2L); together with
(xa'-ye')'/(2L) they give D'/(2L). The remaining product-rule term
is -a'e'. The potential terms are

    -(2ae+b)V_0
       -[a(Kx+x'')-e(Ky+y'')]/4
       +Kxy/8+(xy''+yx'')/8+5x'y'/24,

which equal V in (1.2). This verifies every k^2, curvature and derivative
term without using a logarithmic derivative of A.

Equations (6.2)--(6.3) prove (1.4) for every positive even n, including
n=2. They are a written algebraic proof, independently of the computation
audit. With t=n+2, the same operator has the useful symmetric form

    L_n A=(C A')'+t[D A'+D'A/2]
                        +[t^2 B+V-B-D'/2]A.          (6.4)

On C!=0, put J(s)=integral D/C and A=exp(-tJ/2)Y. Product
differentiation gives

    L_n A=exp(-tJ/2)
      { (C Y')'+[t^2(B-D^2/(4C))+V-B-D'/2]Y }.        (6.5)

This is a local change of dependent variable, not a periodicity or
global boundary condition. It does not eliminate either solution of a
regular second-order equation.

## 7. Actual currents, free Z, and two different physical orders

For the original source formulas in this section, A and Z are the
coefficients of the ORIGINAL COMPLEX fields' common jet. Their real
phase projections are used separately only in the phase alternatives
and indicial arguments. Take Im(conjugate(A) times (1.3)). Since
Im(conjugate(A)A'')=w' and all coefficients are real, this gives
Cw'+[C'+(n+2)D]w=0. It proves (1.5) everywhere, including zeros of C.
Integration only where C!=0 proves (1.6).

To derive (1.7)--(1.8), use the exact zero-wall identities on wall 1:

    U_X=-f_(1,r)U_Y,       U_s=-f_(1,s)U_Y,
    q_1=sqrt(1+f_(1,r)^2+f_(1,s)^2/h^2) U_Y.

Because W=0 on the wall, U_Y=h^-1/2 W_Y there. The square-root/gauge
multiplier is real, with constant term one. Consequently for real
smooth functions u_1,v_1 (whose explicit values are irrelevant to an
imaginary determinant),

    q_1=nA r^(n-1)+u_1 A r^n
                 +[(n+2)Z+nP+v_1 A]r^(n+1)+O(r^(n+2)). (7.1)

There is no hidden A' in this coefficient: wall trace differentiation
has already incorporated the entire s component of the normal.
On wall 2 the corresponding exact formula uses U_X, with real positive
multiplier and constant term one. Since
partial_X H_n(0,r)=-n sigma r^(n-1) and
partial_X H_(n+2)(0,r)=(n+2)sigma r^(n+1),

    q_2=-n sigma A r^(n-1)+u_2 A r^n
           +[sigma((n+2)Z-nP)+v_2 A]r^(n+1)+O(r^(n+2)), (7.2)

with u_2,v_2 real. Taylor remainders here retain all fixed tangential
derivatives on compact subarcs.

For q=sum a_j r^j, the coefficient of its transverse current from
indices i<j is (j-i)Im(conjugate(a_i)a_j)r^(i+j-1).
The indices n-1,n have collinear complex coefficients, so contribute
zero. At indices n-1,n+1 insert (7.1),(7.2), and use

    Im(conjugate(A)P)=-w'/[4(n+1)].

This yields (1.8). The lowest longitudinal term is the square of
the real leading multiplier times w, giving (1.7).
In particular the sum of the two transverse coefficients is
-n^2 w'/(n+1), while their difference is
4n(n+2)Im(conjugate(A)Z). The original source retains the missing Z phase.

For the physical phase alternatives, work first on a connected regular
subarc C!=0 and choose the least complex section degree n for U.
The image of the real two-dimensional space mathcal P in its degree-n
amplitude functions has rank one or two. Every image solves the same
real second-order equation. For two such real solutions, the Wronskian
satisfies (1.5). Vanishing of the Wronskian at one point implies it
vanishes everywhere by (1.6). A nonzero solution's value and derivative
cannot both vanish at a point: write the equation as a first-order real
two-component system; an integral estimate on a small interval gives
uniqueness for zero initial data, and successive intervals give uniqueness
on J. Therefore zero Wronskian makes the two solutions constant real
multiples on J. This proves rank two is exactly w nowhere zero.

If the rank is one, choose one constant phase rotation making the whole
leading A real. Its imaginary physical phase is nonzero in its own
exterior by the fixed incident-plane argument. The accepted finite-order
result forces a finite next least section degree m>n on J. It is even and
its leading A_m satisfies the same derived row at m. This permits isolated
zeros of A_n or A_m and makes no crossing claim at C=0.

For two real leading amplitudes, subtract A_m L_n A_n from
A_n L_m A_m. Writing Q=A_n A_m and W_nm=A_n A_m'-A_m A_n',
the zeroth coefficient difference is

    E_m-E_n=(m-n)[(n+m+4)B+D'/2].

The first derivative terms split into
[(n+m+4)/2]D W_nm+[(m-n)/2]D Q'.
The resulting equality is exactly (1.9).
For the conormal amplitudes on either wall, the multipliers are
c_(1,l)=l and c_(2,l)=-l(-1)^(l/2), for l=n,m.
Multiplying both Q and W_nm by their product preserves (1.9).

These are the leading actual current coefficients after the phase rotation:

    kappa_(j,r)=(m-n)c_(j,n)c_(j,m)Q r^(n+m-3)
                                       +O(r^(n+m-2)),
    kappa_(j,s)=c_(j,n)c_(j,m)W_nm r^(n+m-2)
                                       +O(r^(n+m-1)). (7.3)

They hold also at zeros of the amplitudes as finite coefficient identities.
No nonzero-current assertion is made at a zero of their printed leading
product; later coefficients remain present there.

When C=0 identically and D!=0, the coefficient of A' in (1.3) is
(n+2)D, so the equation is a regular real first-order equation. A nonzero
solution is a nonzero real constant times a nowhere-zero real generator.
Thus the rank-one elimination and finite later phase apply. Its logarithmic
derivative is

    A_n'/A_n=-[(n+2)B+D'/2+(V-B-D'/2)/(n+2)]/D.

Subtracting the n and m formulas gives (1.10). This is not a reason to
delete the later phase: the transverse determinant in (7.3) is then
nowhere zero.

## 8. Complete own-fluid consumer for the explicit local exclusion

Assume (1.11) and suppose, for contradiction, that F_1=F_2.
Take ANY nonzero member of mathcal P and at s_0 take its least nonzero
section GERM, of positive even degree n, as justified in Section 2.
Shrink within J so the finitely many lower sections vanish identically.
The derived equation for this actual leading germ, since C=D=0 on J, is

    [(n+1)(n+3)B+V]A=0.                               (8.1)

At s_0 its scalar multiplier has sign epsilon, because

    epsilon[(n+1)(n+3)B+V]
      =epsilon(15B+V)
            +[(n+1)(n+3)-15]epsilon B >0.

The last inequality uses n>=2 even. This continuous multiplier remains
nonzero on a neighborhood, which may depend on n. Equation (8.1) makes
A identically zero there, contradicting its nonzero germ.
Thus no nonzero real physical phase is possible. In particular the
two-dimensional actual phase space supplied by the unchanged unit plane
is impossible.

All continuation in this proof occurred in E or in the original connected
own exterior used to certify each phase nonzero. The finite-order theorem
concerns the original own-fluid boundary limit. The proof never propagates
through material or identifies fields in hidden common fluid; it does not
prescribe a source, remove an eigenmode, or vary an original obstacle.
This proves the claimed scoped pair exclusion as an author candidate.

### 8.1. Complete tower modulo flat coefficients

We prove the stronger point conclusion without assuming that the first
nonzero section germ has finite tangential order.
Let F_0 be the ideal of smooth scalar germs flat at s_0. Products by
smooth coefficients, sums and s derivatives preserve F_0. Taking all
s-Taylor coefficients therefore commutes with every finite PDE row,
polynomial Laplacian inverse and wall substitution used in Sections 3--6.
This is a statement about formal Taylor coefficients, not convergence.

For a nonzero actual real phase v, fact 2c98210dc59fde04 gives a
nonzero finite full boundary jet at s_0. Thus some transverse section
has a coefficient outside F_0. Let n be the least such normal degree.
All coefficients of the finitely many sections below n are flat.
In the quotient by F_0 the lowest PDE and the two tangent-wall values
make the section exactly A H_n, with n positive even and A a nonzero
formal Taylor series. Let m>=0 be its least tangential exponent,
and write A=a_m t^m+O(t^(m+1)), t=s-s_0, a_m real and nonzero.
Terms below n can be nonzero smooth germs; only their Taylor series
are zero, which is precisely why this quotient is needed.

The finite construction of the next three sections still applies in
this quotient. A fixed polynomial right inverse exists without dividing
by any geometric coefficient: on a homogeneous polynomial F use

    P_r F=sum_(q>=0)(-1)^q I_X^(2q+2) partial_Y^(2q)F,

where I_X is integration in X with zero integration constant.
The sum is finite. Differentiating twice in X and Y cancels every
term except F, proving Delta_perp P_r F=F. It preserves flat
coefficient functions. The harmonic ray corrections also use only
fixed nonzero integer coefficients, so preserve flatness.

In particular the arbitrary coefficient of H_(n+2) need not be flat.
Its COMPLETE response is kept in the quotient just as in
(3.7),(4.6); it cancels from the degree n+4 compatibility exactly as
proved in Section 5. The H_(n+4) freedom is absent from that row.
All contributions from lower flat sections remain flat after every
derivative and substitution. Therefore the full actual degree n+4 row,
modulo F_0, is

    L_n A=0 as a formal Taylor series.                (8.2)

This is a complete-tower argument: no successor is assumed zero and
no lower forcing is replaced by a homogeneous equation unless its
entire Taylor series has actually been shown zero.

### 8.2. Indicial coefficient and the two actual indices

Under (1.12), Taylor's formula gives

    C=c_* t^2+O(t^3), D=d_* t+O(t^2),
    C'+(n+2)D=[2c_*+(n+2)d_*]t+O(t^2).

The zeroth-order coefficient in L_n has value
(n+1)(n+3)b_*+(n+1)d_*/2+v_*.
Substitute A=a_m t^m+O(t^(m+1)) in the ENTIRE formal equation
(8.2). The coefficient of t^m is exactly a_m I_n(m).
Terms of higher Taylor order cannot contribute to t^m, including for
m=0 and m=1 where the appropriate derivative prefactors are zero.
Since a_m is nonzero, I_n(m)=0.

Apply this to two independent actual real phases. If their first
nonflat index pairs differ, two distinct elements of R_* are already
obtained. If both pairs are (n,m), let their nonzero real leading
coefficients be a_m and b_m. Subtract (b_m/a_m) times the first
actual field from the second. This is a nonzero actual real phase:
the two physical fields in mathcal P are independent in connected G_1.
Its complete boundary jet cannot be flat by 2c98210dc59fde04.
All previous normal sections are still flat; its coefficient at
(n,m) is now zero. Its next first nonflat pair is either (n,m') with
m'>m or a pair with greater normal degree. The argument above again
puts this different pair in R_*.

This proves #R_*>=2 with the exact actual two-phase consumer. It does
not assume identical section origins, a nowhere-zero leading value,
or that a flat lower germ is identically zero.

### 8.3. Finite sign tests and the straight-arc arithmetic

For all allowed n,m,

    I_n(m)-e_*
      =c_*m(m+1)+(n+2)d_*m
          +[(n+1)(n+3)-15]b_*+(n-2)d_*/2.           (8.3)

Under (1.14), multiplying by epsilon makes every term on the right
nonnegative. If epsilon e_*>0, there are no roots.
If e_*=0, an m>=1 contributes at least epsilon(2c_*+4d_*),
and an n>=4 contributes at least epsilon(20b_*+d_*).
Under (1.15), the only possible root is (n,m)=(2,0).
Either case contradicts #R_*>=2.

On a straight zero-twist arc, the definitions give exactly

    C=-2ae-b, D=-C', V=k^2 C.

At a point where C=C'=0 this gives d_*=-2c_* and v_*=0.
The full indicial expression factors as

    I_n(m)=c_*(m-n-1)(m-n-2)
                        +(n+1)(n+3)(b_*-c_*).       (8.4)

The two factors m-n-1 and m-n-2 are consecutive integers, whose
product is nonnegative for EVERY integer m, including 0 and 1.
Condition (1.16) therefore makes epsilon I_n(m)>0 for all n,m.
No physical field with a finite boundary jet could satisfy this.
All functions here are evaluated on the original walls; this is not
a prescribed-jet construction or a claim of a generic condition.

If c_*!=0 and any index pair is allowed, (8.4) gives

    b_*/c_*=1-(m-n-1)(m-n-2)/[(n+1)(n+3)].           (8.5)

The numerator of the subtracted fraction is an even nonnegative
integer and its denominator is odd. After subtraction and cancellation,
both numerator and denominator of b_*/c_* are odd; it is at most one.
This proves the straight-arc arithmetic assertion, with no sign
restriction on its nonzero odd numerator.

For general coefficients, subtract two distinct equations in (1.13).
The resulting coefficients of c_*,d_*,b_* are rational. They cannot
all vanish. If the two n values differ, (n+1)(n+3) differs strictly;
if n agrees and m differs, the d_* coefficient differs by the nonzero
number (n+2) times the m difference. Thus a nontrivial rational
linear relation among c_*,d_*,b_* is forced. Equivalently the full
quadruple lies in a countable union of codimension-two linear
subspaces of R^4: each indicial row has last coordinate one, and
two different rows are linearly independent by the same argument.
This is a statement in coefficient space, with no claim of genericity
or realizability for the original obstacle class.

### 8.4. Extension to a flat twist point, without declaring it an arc

Assume now only that tau is flat at s_0 on the exposed orthogonal
curve. Under equal data, accepted 352e15c5acb74e86(2) forces delta=b+f
to be flat there too. In the quotient by F_0, tau and all its
derivatives vanish and f=-b exactly. The FULL undivided tube operator
of that accepted fact is

    Delta_perp+D_s(h^-2 D_s)+k^2+K/(4h^2)
                   +(D_s beta)/(2h^3)+5beta^2/(4h^4),
    D_s=partial_s-tau(-Y partial_X+X partial_Y),
    beta=D_s(xX+yY).

Modulo F_0 it is precisely (3.1), since every term containing tau or
one of its derivatives has flat coefficients. The two wall substitutions
also reduce exactly to the f=-b substitutions. No inverse of tau,
division by t, or division by a field appears in this reduction.
The complete quotient proof of Sections 8.1--8.3 therefore applies
unchanged. This proves only the pointwise formal-indicial restriction
and its actual finite-order exclusions at the flat point.

It does not say that a flat zero is an open zero arc, and does not
extend the exact interval Wronskian law into a region where tau!=0.
Isolated flat zeros, accumulating zeros and zero arcs are distinguished
geometrically even though they have the same Taylor quotient at this point.

### 8.5. Whole-zero-loop energy consumer

Under the ADDITIONAL assumption tau=0 around the complete closed curve,
the gauge, coefficients and each actual amplitude are smooth periodic.
Every nonzero actual real phase has a finite least section degree n
on that loop by Section 2; the corresponding A is a nonzero real
periodic solution of L_n A=0.

Integrating A times (6.4) over one period gives the exact identity

    0=-integral C(A')^2
          +integral [(n+1)(n+3)B+V-D'/2]A^2.         (8.6)

Indeed the periodic boundary term from (C A')' is zero, while
integral [D A A'+D' A^2/2]=0 by the product rule.
This cancellation uses the COMPLETE skew first-derivative term in
(6.4); replacing it by D A' would give the wrong potential.
No division by tau, C or A and no periodic inverse is involved.

Multiply (8.6) by epsilon and put H=15B+V-D'/2.
Its potential is H+[(n+1)(n+3)-15]B.
Under (1.17), both terms in the integrated equality are nonpositive.
Since epsilon C is strictly positive on the compact loop, it follows
that A'=0 everywhere. Thus any surviving A is constant.
If H is not identically zero, its weak sign and continuity make
epsilon H strictly negative on an open set. The integrated potential
then excludes a nonzero constant A at every positive even n.

If H is identically zero but B is not, every n>=4 is excluded because
(n+1)(n+3)>15 and epsilon B is strictly negative on an open set.
At n=2 the real leading amplitude space has dimension at most one,
consisting of constants; the pointwise equation may reduce it further.
If either of two independent actual phases starts at n>=4, it is
already excluded. Otherwise both start at n=2 and their constant real
leading coefficients can be cancelled by a real constant combination.
The resulting actual nonzero phase has a finite later even origin by
accepted 2c98210dc59fde04, hence n>=4, a contradiction. All later
coefficients and their freedom are retained in that actual phase.

It remains to check B=H=0. Now V=D'/2. Substituting the already forced
constant A into the FULL pointwise equation (1.3), not just its integral,
gives

    (n+2)D'A/2=0.                                  (8.7)

If D' is not identically zero, (8.7) excludes every nonzero constant A.
This proves the strengthened condition (1.17) in all its cases.

Only B=H=D'=0 identically survives this first-row test. In that case
D is constant, V=0 and L_n A=(C A')'+(n+2)D A'. The same energy identity
forces every periodic real solution to be constant, and every constant
is indeed a solution. There is one real kernel direction at EACH
positive even n. The later forced equations and the full original
source remain; this first-row borderline has not been excluded.

This proves (1.17) as a scoped own-fluid pair exclusion. It uses a
genuine global geometric condition on the entire zero-twist loop,
not an inference that the selected local zero arc is global.

## 9. What the first row leaves free

The entire leading operator T_n vanishes on I, but the derived L_n is
not identically zero on the zero-twist class. Fifth-wall coefficients enter
B explicitly, while C,D,V depend on lower wall data and curvature.
No limit of delta/tau, and no nonzero-twist inverse, was used.

The first row alone does not exclude a regular C!=0 interval: a real
second-order equation permits two independent solutions and a nonzero
weighted Wronskian. This does not realize a physical scattering pair; it
identifies the exact missing implication.

Likewise, a restriction allowing only one degree n does not by itself
force a one-dimensional amplitude space. When C=D=0 and
(n+1)(n+3)B+V vanishes identically for one n, that row puts no differential
condition on its A. Arbitrary smooth A is still allowed by this row,
although the whole tower and global physical problem may restrict it.

Z also persists beyond its explicit current in (1.8). By linear
superposition of the complete finite columns, its contribution to the
degree n+6 compatibility, after propagation through degrees n+4 and n+5,
is exactly

    (n+2)(n+6)/[(n+3)(n+5)] L_(n+2) Z.                (9.1)

This follows by applying the proved first-successor computation to the
difference column whose first term is Z H_(n+2); its lower sections are
zero. The new degree n+4 harmonic has only its T_(n+4) response in that
row and therefore again contributes zero. Formula (9.1) identifies the
complete Z response, not the complete independent A-forcing at degree
n+6. We do not replace that forcing by zero or claim to have evaluated
it in arbitrary geometry.

The first unproved arrow for a general zero arc is an additional
restriction on the surviving physical amplitudes and later coefficients
that contradicts the original full source. Equations (1.5)--(1.10)
provide necessary source-phase restrictions, not that contradiction.

## 10. Identically zero first rows: a next whole row and the exact limit

Here is a concrete subcase in which (1.3) really is the zero operator.
Assume on an open subarc that x=y=0 (a straight curve with parallel
normal frame), tau=0, and both actual wall graphs have vanishing
coefficients through degree five. Retain the arbitrary sixth and
seventh coefficients as

    f_1=alpha_6 r^6+alpha_7 r^7+O(r^8),
    f_2=beta_6 r^6+beta_7 r^7+O(r^8).                  (10.1)

Thus a=b=c=d_1=e=f=g=d_2=0 and C=D=B=V=0. The entire first
successor (1.3) is identically zero for every n. We now derive the
next whole row, rather than treating that zero as an obstruction.

Let H_op=partial_s^2+k^2 in this paragraph, R2=X^2+Y^2 and retain
arbitrary actual successor functions Z and Y_4. The full lower
sections are

    W_n=A H_n,                W_(n+1)=0,
    W_(n+2)=-H_op A R2 H_n/[4(n+1)]+Z H_(n+2),
    W_(n+3)=0,
    W_(n+4)=H_op^2 A R2^2 H_n/[32(n+1)(n+2)]
                  -H_op Z R2 H_(n+2)/[4(n+3)]+Y_4 H_(n+4),
    W_(n+5)=-nA[alpha_6 C_(n+5)+beta_6 H_(n+5)].       (10.2)

The first five formulas follow by applying Delta_perp and both
zero tangent-wall values; the identity (3.4) gives the displayed
denominators. The source for W_(n+5) is zero since W_(n+3)=0.
Its two required values are -n alpha_6 A and -sigma n beta_6 A,
which uniquely give the last formula. All A'''' and Z'' contributions
are explicitly present in W_(n+4), and Y_4 has not been removed.

At degree r=n+6 the source is -H_op W_(n+4). On the unit circle it
contains only H_n,H_(n+2),H_(n+4); each is orthogonal on [0,pi/2]
to H_(n+6). Thus its complete angular projection is zero, including
every derivative of A,Z,Y_4 and every k term.

The only lower wall shifts at this degree are n alpha_7 A on wall 1
and sigma n beta_7 A on wall 2. No shift of W_(n+2) can occur before
degree (n+2)-1+6=n+7. The shift of W_(n+5) first occurs at n+10.
The sixth wall terms already determined the odd section and do not
enter this row. Since cos((n+6)pi/2)=-sigma, the COMPLETE residual is

    n(n+6)(alpha_7+beta_7)A.                           (10.3)

This is the next independent whole row in this subclass; it is a
sum, not a difference. If alpha_7+beta_7 is nonzero at some point,
the least-germ argument in Section 8 excludes the original equal-data
pair. This is a further scoped actual test, with both sixth coefficients
arbitrary. It is not a claim about arbitrary geometries with L_n=0.

There cannot be a universal finite independent row on every zero arc.
For x=y=0 and wall jets equal to the coordinate axes to ALL orders,
one can check this algebraically, without constructing a scattering pair.
For any smooth A, the formal sections

    W_(n+2j)=(-H_op)^j A
       (X^2+Y^2)^j H_n/[4^j j! (n+1)(n+2)...(n+j)],
       j>=0,                                         (10.4)
    W_(n+2j+1)=0,

satisfy every finite Helmholtz jet equation and both wall substitutions;
the empty product at j=0 is one. Applying (3.4) gives cancellation
against H_op W_(n+2j-2), and H_n vanishes on both axes. The construction
is only a formal coefficient diagnostic; convergence and global
physical realization are not asserted. Arbitrary smooth A is permitted
by these finite equations, so every projected compatibility there is
dependent. The accepted local diagnostic in 2c98210dc59fde04(6) also
retains an actual local-fluid field with nonzero spatial phase current
and flat nonanalytic walls. That fact supplies no outgoing bounded
obstacle pair, and we do not seek one.

Accordingly, (10.3) evaluates the first independent whole row when its
specified seventh-wall coefficient is nonzero. If all transverse wall
jets are flat, an exclusion of this entire formal class cannot follow
from these finite jet rows alone; the original global source restrictions
remain unused. This is a limitation of this method, not a refutation of
uniqueness for the original physical problem.

## 11. Proof audit and status

The independently derived core formula (6.2)--(6.3), the source-current
calculation (7.1)--(7.3), and the germ consumer in Section 8 are the
carrying argument. The flat-through-five calculation in Section 10 is
an explicit degeneration test and continuation of the same complete-row
mechanism. No result in this manuscript has been promoted to fact.

Two narrow default-tier computations were used only as algebraic audits:

1. computation/stage11r2b_zeroarc_alln_check.py checks the coefficient
   collection from the complete raw scalar expression with n symbolic
   and all s-jets independent. It returned exact difference zero.
2. computation/stage11r2b_zeroarc_n2_direct.py reconstructs the n=2
   columns independently using a monomial right inverse of Delta_perp
   and BOTH graph substitutions. The leading degree-four row is zero;
   the full degree-six row agrees exactly with (1.4), with every Z
   derivative absent. Its JSON output records PASS.

An initial version of audit 1 failed before doing mathematics because
SymPy interpreted a digit-containing symbol-range name as an empty tuple.
The corrected version creates jet symbols individually. The failed script
is preserved as computation/stage11r2b_zeroarc_alln_check_v1.py.
This was an operational script correction, not a mathematical discrepancy.
No bare Python, heavy tier, physical counterpair, root, radius, donor,
new source, external model actor, or verifier call was used.

The source/dependency and immutable-input ledger is the complete copied
round01 ledger INHERITED_SOURCE_READINGS.md; its exact original path is
stages/20261014T075449Z/authors/B/round01/SOURCE_READINGS.md.
No external theorem is imported beyond the accepted fact graph.
The title and all conclusions refer only to the printed zero-arc class.

## intuition
The complete undivided successor on a zero-twist arc is a real second-order pencil. Its actual source currents and two-phase finite-jet filtration give precisely scoped indicial and whole-loop exclusions while retaining every free response.

exec
/bin/bash -lc 'cat ../fact_graph/facts/352e15c5acb74e86.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof
# Complete proof candidate for finite-order twist zeros

Stage11 author stage11b, round02; PHAROS; AUTHOR_UNVERIFIED.
This is one whole candidate. Its only accepted mathematical inputs are
e134fee5ad2d6fa8, 2c98210dc59fde04, and the finite algebra of
5c672a0e2a039ba2 at the precisely explained scope below.
The earlier B01 and main advice are source drafts, not predecessors.
The delayed Q=3 work is separate and is not used here.

All geometric symbols are defined in STATEMENT.md. Temporary symbols
below are local to their displayed equations. In Sections3--5, the letter
M means the integer n+1; the primitive M(t) is used only from Section7.
The tube gauge h=1-rho in Sections2--6 is distinct from the integer
vanishing order h of tau in Sections6--10.

## 1. Actual jet entrance and a least section germ

Assume equality of the complete complex far fields. Facts
e134fee5ad2d6fa8 and 2c98210dc59fde04(4) identify U_1 and U_2 on E.
At every exposed transverse point the two fluid defining functions
and a curve coordinate form a smooth chart with a connected positive
quadrant. Exposure makes this quadrant meet E, so it lies in E.
Equality of all interior derivatives and their continuous own-fluid
limits gives a common full one-sided jet on the curve. Both original
wall traces may be substituted into it. A smooth extension can name
coefficients of this jet, but is not asserted to satisfy any PDE in
material. No bounded common-fluid component is used.

Let V=span_R{Re U_1,Im U_1}. A nontrivial real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1). On the ray R d its incident
part is a sine of nonzero amplitude and the scattered part is O(R^-1).
The combination is therefore not the zero field. Thus dim_R V=2.
Fact 2c98210dc59fde04(1) states that every nonzero element of V has a
nonzero finite full boundary derivative at each original wall point.

For v0 in V, let W_r be the degree-r normal Taylor section of the real
gauged field defined in Section2. If every coefficient of every W_r
were flat in s at s0, every mixed tangential/normal derivative would
vanish there. The coordinate diffeomorphism and the nonzero smooth
gauge unit would make the whole boundary jet of v0 zero, contradicting
that fact. Consequently, for nonzero v0 some section has a nonzero
germ at s0. Let n be the least degree with a nonzero germ. Finitely
many lower section germs are zero, so on one sufficiently small arc
I about s0 all sections below n vanish identically. The section W_n
need not have a nonzero value at s0.

The lowest PDE is Delta_perp W_n=0, and its two tangent-wall values
are zero. Write C_r=Re(X+iY)^r and H_r=Im(X+iY)^r, with C_0=1,H_0=0.
For r>=1 these span the real degree-r harmonic polynomials; the
degree-zero case is the constants. The first ray eliminates C_n,
and the second eliminates H_n unless n is even. Constants and linear
polynomials cannot survive both rays. Thus n>=2 is even and
W_n=A(s)H_n, where A is a nonzero smooth germ.

In the predecessor e134fee5ad2d6fa8 the normal coordinates are u=Y,v=X,
its twist is tau_old=-tau, and its cubic derivatives are beta_1=6b,
beta_2=-6f. For sigma=(-1)^(n/2), Im(u+iv)^n=-sigma H_n.
Its undivided equation, or Section3 below, therefore gives

    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)

Only this undivided identity is used before the zero geometry has been
analyzed. In particular nonflatness of A is not assumed. Section6 uses
the ENTIRE tower to rule out irregular cases in which individual
homogeneous amplitudes could indeed be flat.

## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).

## 5. Pointwise rational reduction on a punctured arc

Here divisions are made **only where tau and A are nonzero**. Section 7
proves nonvanishing there. Set ell=A'/A, u=delta/tau, ell0=-tau'/(2tau).
By (1.1), ell=ell0-Mu. Define

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    Vaux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
        +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
        +3(ay+ex)/2+(x^2-y^2)/2,
    Sder=tau Vaux'+2delta Vaux.                       (5.1)

Using the B,R defined in the statement, the full rational identity is

    F_n:=Rraw_n[A]/[n(n+4)A]
       =(d_1-d_2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3).    (5.2)

This is a pointwise identity, before any integral or residue. To make
its algebra auditable, divide the smooth expressions (3.1)--(4.2) by A
and replace derivatives using

    (Az)'/A=z'+ell z,
    (Az)''/A=z''+2ell z'+(ell'+ell^2)z,
    ell'+ell^2=ell0'+ell0^2-M(u'+2ell0 u)+M^2 u^2,
    2tau ell+tau'=-2M delta,
    ell0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.                   (5.3)

Substitution in (4.5) gives the following full coefficient identity:

| Power of n in N[F_n-(d_1-d_2)] | Coefficient |
| --- | --- |
| 3 | Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+Sder |
| 0 | 3B+2R+Sder |
| greater than 3 | 0 |

In performing this collection the apparent factor 1/n cancels because
Bn=n[v+M ae]A. Details separating all derivative terms are as follows.
The second-derivative part of Sder is

    (ae)''-(tau'/tau)(ae)'
      +(a''x+a'x'-e''y-e'y')/2
      -(tau'/tau)(a'x-e'y)/2
      +(b''-f'')/4-(tau'/tau)(b'-f')/4.

Its delta terms are tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], plus 2delta times the first
four summands of Vaux. Its remaining terms are
3tau(ay+ex)'/2+3delta(ay+ex)+tau(xx'-yy')+delta(x^2-y^2).
The coefficient of the pole at n=-1 is precisely R, using
ell0'+ell0^2=-tau''/(2tau)+3(tau')^2/(4tau^2); the coefficient at
n=-3 is Sder-R. After subtracting these two rational terms, the
remaining expression is nLcal+B. Its wall-fourth-jet and cubic-product
terms are 2(ag+ec) and (-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
The remaining derivative, frame, and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These enumerate every term of B. Multiplication by
N=n^2+4n+3 gives the printed coefficient table and proves (5.2).
The k^2 part supplies a separate check: the two contributing normalized
terms are k^2[(n-1)ae+v]/[2(n+1)] and
-k^2[v+(n+1)ae]/[2(n+3)], whose sum is k^2(v-2ae)/N,
exactly the k^2 part of 2R/N. No division by n-2 occurs, so n=2 is
included, with the C_0 term already accounted for in (4.3).

This reconstructs the pointwise algebra in accepted
`5c672a0e2a039ba2` from the displayed finite rows. Its global theorem,
its periodic weights, and its assumption tau!=0 on a whole loop have
not been extended by assertion to the present zero.

## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.
Suppose now tau has finite order h>=1 and delta has finite order
l<h-1. For a smooth z with least nonzero Taylor coefficient z_m at
degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
The product (j+1)delta z has first nonzero Taylor coefficient
(j+1)d_l(0)z_m at degree l+m. The other terms tau z' and tau'z/2
have Taylor order at least h+m-1, strictly larger; for m=0 the
derivative term has at least this order as well. Thus T_j z cannot
be flat. Equivalently,

    T_j z flat implies z flat                       (6.6)

in this case. If tau is flat and delta has finite order, both terms
containing tau have zero Taylor series and multiplication by delta
is injective on nonzero formal Taylor series. Equation (6.6) remains
valid. This reasoning concerns Taylor series of smooth functions
only; it does not assume their convergence.

Apply (6.5) at j=2. The lower load is flat, so z_2 is flat by (6.6).
Its particular part and the following odd section are flat by their
explicit finite constructions. Repeating for j=4,6,... shows that
EVERY coefficient of EVERY W_r is flat at s0. Consequently the full
boundary jet of v0 is zero, contradicting the accepted finite-order
statement in Section1. This works for any nonzero v0 in V.

We have proved the necessary inequality ord_0(delta)>=h-1 whenever
ord_0(tau)=h is finite, and proved that delta is flat whenever tau
is flat. In the latter case the proof stops: if both are flat,
(6.6) is unavailable and (6.5) by itself supplies no flatness
propagation or pair exclusion.

## 7. Legitimate reduction, exact order, and indicial arithmetic

At a finite zero write tau=t^h b0, with b0 smooth and nonzero after
shrinking I. The conclusion of Section6 and smooth Taylor division
give delta=t^(h-1)d0 with d0 smooth, possibly zero at zero for now.
Equation (1.1) factors as t^(h-1) times

    t b0 A'+[h b0/2+t b0'/2+(n+1)d0]A=0.            (7.1)

All coefficients in (7.1) are smooth. The equation holds for t!=0
by division and at t=0 by continuity. Conversely it implies (1.1)
by multiplication. There is no independent point-supported smooth
solution lost by this reduction.

Put c=d0(0)/b0(0) and

    alpha_n=-h/2-(n+1)c,
    mu(t)=(d0(t)/b0(t)-c)/t,
    M(t)=integral_0^t mu(u)du.                       (7.2)

The numerator of mu is smooth and vanishes at zero, so mu is smooth.
Off zero, (7.1) is

    A'/A=alpha_n/t-b0'/(2b0)-(n+1)mu                (7.3)

whenever A is nonzero. Its full homogeneous solution on each
punctured half is a real constant times

    |t|^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).       (7.4)

This expression solves the linear equation, and scalar regular ODE
uniqueness on each half shows it describes ALL solutions there,
including the zero solution. Since A is a nonzero germ, at least
one side constant is nonzero.

If alpha_n<0, a nonzero side solution is unbounded. If alpha_n>=0
is not an integer, differentiating the power through order
floor(alpha_n)+1 leaves a nonzero power of negative exponent;
the smooth unit cannot cancel its first singular derivative.
It therefore fails to be smooth. Thus a nonzero smooth germ requires
alpha_n to be a nonnegative integer. Its alpha_n-th derivative
at zero matches the two side constants with the sign of t^alpha_n.
A zero constant on one side forces the other to be zero.
Consequently the full smooth homogeneous kernel is one-dimensional:

    A=c_n h_n, h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),               (7.5)

with a single real constant c_n. A nonzero solution has precisely
finite order alpha_n and is nonzero on BOTH punctured halves.
This pays for every division by A in Section5.

If d0(0)=0, alpha_n=-h/2<0. Since a least nonzero section germ exists,
this is impossible. Thus ord_0(delta)=h-1 exactly. Moreover (7.2)
and alpha_n>=0 imply

    lambda=-2d0(0)/b0(0)=(2alpha_n+h)/(n+1)>0.       (7.6)

Reduce this rational number to P/Q. The denominator n+1 is odd,
so Q is odd. Cancellation is by an odd divisor and hence preserves
the parity of the numerator; P has the parity of h. Coprimality
gives Q|(n+1). Conversely, for any even n>=2 with Q|(n+1),
P congruent h modulo2, and P(n+1)/Q>=h, formula (7.5) is a
smooth nonzero homogeneous germ. This is a scalar converse only,
not realization of a physical field or complete tower.

In this notation (7.2) is precisely mu=delta/tau+lambda/(2t).
A local origin is defined by a nonzero section GERM. The proof did
not require A(s0)!=0 and in particular includes alpha_n=0 and
every positive alpha_n. It also does not say that the set of
admissible n is finite: after one admissible n, every n+2Q r,
r a nonnegative integer, is admissible with exponent alpha_n+Pr.

## 8. Full first successor, excess powers, and the necessary residue

Assume Q=1, write its numerator as P, and retain an actual origin n.
Then P>0, P congruent h modulo2, alpha_n>=0, and
alpha_(n+2)=alpha_n+P is also a nonnegative integer. Define w as in
the statement. From (7.5),

    h_n/h_(n+2)=t^(-P)e^(2M)=w,
    w'=2delta w/tau.                                (8.1)

The factor |b0|^(-1/2) in BOTH generators is essential; it cancels
in their ratio but not in either homogeneous equation. All powers
of t here are INTEGER powers, so these are identities on both
sides of zero with one common smooth unit.

Let A=c_n h_n, c_n!=0. Sections3--4 give the complete smooth raw
forcing, with every lower wall, frame, k^2 and odd-response term:

    T_(n+2)z=f_raw,
    f_raw=-Rraw_n[A]/K_(n+2).                        (8.2)

Here z is the actual coefficient of H_(n+2) after the printed
particular choice; it is a smooth real function on I. It was
never set to zero in the actual tower. Section5 and (8.1) imply,
on the two punctured halves,

    (z/h_(n+2))'
       =-c_n*n(n+3)/(n+2)*(w/tau)F_n.               (8.3)

Necessity of a residue condition follows directly from actual
smoothness: with beta=alpha_(n+2),
z/h_(n+2)=t^(-beta) times a smooth function. The derivative of a
finite Laurent-smooth function has zero t^(-1) coefficient. This
does not require any sufficiency theorem for (8.2).

For h>1 there are further, logically separate necessary conditions.
Its undivided left side is t^(h-1) times a smooth function. Thus

    f_raw^(r)(0)=0, 0<=r<h-1.                       (8.4)

Equivalently, write h_(n+2)=t^beta g, where g=|b0|^(-1/2)e^(-(n+3)M)
is a smooth nonzero unit. The function
f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g)
cannot have powers t^(-h-beta),...,t^(-beta-2), since the derivative
of t^(-beta) times a smooth function has lowest possible power
t^(-beta-1). Vanishing of these h-1 excess coefficients is
equivalent to (8.4). Even after (8.4), the coefficient at t^-1
must vanish. These are retained conditions on the COMPLETE f_raw.
We neither replace (8.4) by the residue nor claim residue sufficiency.

For the finite geometric evaluation, tau'/tau has pole order at
most1, tau''/tau at most2, and delta/tau has pole order1.
Inspection of the full B,R in the statement gives poles of order
at most2. Hence (w/tau)(d_1-d_2+B) and (w/tau)R have poles at most

    P+h+2.                                         (8.5)

The auxiliary Vaux of (5.1) has pole at most h+1, since its
delta/tau^2 term has that order; w Vaux remains Laurent-smooth
of finite integer pole order. This explicitly treats the
higher-order zero rather than using the simple-zero pole count.

If H=t^-q a with a smooth, finite Taylor expansion of a determines
all negative Laurent coefficients. Increasing q leaves the same
coefficients. Differentiation gives no t^-1 term: an integer power
t^r differentiates to r t^(r-1), whose possible r=0 contribution
is zero. The smooth remainder has no negative powers. Thus every
derivative of a finite Laurent-smooth function has zero residue
in the real definition of the statement.

Now use the COMPLETE pointwise identity (5.2). Equations(5.1),(8.1)
give exact derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w Vaux)'.                           (8.6)

They are valid on both punctured halves; both primitives have
finite integer Laurent orders across zero. Their derivative
residues vanish, but their source contributions have not been
deleted from (8.2). Taking the residue in (5.2) gives

    Res_0[(w/tau)F_n]
       =J_h+[1/(n+1)-1/(n+3)]R_h
       =J_h+2R_h/[(n+1)(n+3)].                      (8.7)

The left side is zero by (8.3), and its prefactor there is nonzero.
This proves the full first-successor NECESSARY condition, including
n=2. No negative-frequency truncation or division by n-2 occurs
in Sections3--5; the C_0 projection was included in (4.3).

A legitimate smooth particular-coordinate change at degree n+2
adds chi H_(n+2), with its entire odd response (4.6). Its raw
load changes by K_(n+2)T_(n+2)chi. After the corresponding division
its change is (chi/h_(n+2))', of zero residue. The added raw source
is also divisible by t^(h-1). Thus both (8.4) and the residue
necessity are invariant under such a coordinate change. A smooth
homogeneous multiple of h_(n+2) remains available whenever a smooth
particular solution exists; subsequent rows may restrict it. The
still higher free H_(n+4) section never enters (8.2).

The fifth-wall contribution provides a concrete nonzero coefficient
in the test, without any physical deformation:

    Res_0[(w/tau)(d_1-d_2)]
       =[t^(P+h-1)] e^(2M)(d_1-d_2)/b0.

The coefficient multiplying (d_1-d_2)^(P+h-1)(0) is exactly
1/[b0(0)(P+h-1)!], which is nonzero. Neither R_h nor the other
terms of J_h involve this fifth-wall derivative. This is only an
identity in the stated actual geometric data, not a construction
of an equal-data pair or a claim that its values are generic.

## 9. Two actual origins, including at a multiple zero

Choose two independent v_1,v_2 in V. Each has a least nonzero
transverse section germ by Section1 and an admissible even origin
by Section7. If their origins differ, label them n<m. If both
start at n, their leading coefficients are c_1 h_n,c_2 h_n with
nonzero REAL constants, on a common small arc around s0.
The field v_2-(c_2/c_1)v_1 is nonzero by independence in the actual
own exterior. Its sections through n are identically zero on that
arc, while finite boundary order at s0 supplies a finite next
origin m>n. Its amplitude again belongs to span_R{h_m}.
This yields two distinct actual origins without assuming either
leading value is nonzero at the distinguished point.

If Q=1, applying (8.7) to both gives

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h+2R_h/[(m+1)(m+3)]=0.

The two positive denominators differ strictly for n<m. Subtraction
gives R_h=0, and either equation then gives J_h=0. Therefore a
nonzero residue pair excludes the original equal-far-field pair.

Both original sources remain present. On wall1 the first coefficients
are nA and mA_m; on wall2 they are -(-1)^(n/2)nA and
-(-1)^(m/2)mA_m. Real normalizations, actual unit normals, and the
smooth gauge act triangularly in normal order. In particular these
are the two original real phases, not independent prescribed
densities. The amplitudes may vanish at s0 but have finite
tangential orders there; the accepted full finite-jet injection
is exactly what is used.

## 10. Explicit simple-zero specialization and precise boundary of scope

When h=1, lambda=P/Q has positive odd coprime numerator and denominator.
This is the accepted simple-zero arithmetic in the present coordinates.
For Q=1, P is positive odd and

    alpha_n=[P(n+1)-1]/2,
    h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),
    w=t^-P e^(2M), pole bound P+3.

To compare with B01's normalization, put
mu_old=(delta+(P/2)tau')/tau and M_old=int_0^t mu_old.
Then

    mu_old=mu+(P/2)b0'/b0,
    M_old=M+(P/2)log(|b0(t)|/|b0(0)|),
    tau^-P e^(2M_old)=b0(0)^(-P) w.                 (10.1)

The factor is nonzero, including when b0 is negative. The two residue
pairs differ by precisely this common nonzero factor and therefore
give the same vanishing tests on both sides. The old leading generator
tau^alpha_n e^(-(n+1)M_old) is also a nonzero real constant multiple
of (7.5). Thus the claimed simple-zero inclusion is an actual
specialization, not a change in hypotheses.

For h=1, (8.4) is empty. For h>1 its h-1 conditions are not omitted.
No sufficiency of the residue alone is asserted in either the theorem
or its physical consumer. All results are local at the selected zero;
other parts of the closed curve can contain arbitrary zeros or zero
arcs. No periodic inverse from a nowhere-zero loop is carried through
this zero.

The full proved-on-paper chain is: original equal-data pair ->
actual exposed two-wall jets and two independent real phases ->
entire-tower restriction on orders and regular-singular generators ->
complete first-successor residue equations -> contradiction if
(J_h,R_h)!=(0,0). The first arrow not supplied toward a general-CB
proof is that an arbitrary surviving pair has an applicable selected
zero with Q=1 and a nonzero residue pair, or another condition that
excludes the remaining actual two-origin towers. In particular Q>1,
both residues zero, simultaneous flat tau/delta, nonorthogonal
intersections, and the general nested branch are not resolved.

## intuition
Use every even transport row to force the entire boundary jet flat when the twist/cubic orders mismatch, then classify the regular-singular germs. In the integer-gap case the complete first inhomogeneous source has two finite geometric residues; two independent original real phases force two distinct origins and hence both residues vanish. This is a scoped finite-order twist-zero theorem, not general CB uniqueness.

exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n '"'^(#|##|###)|Do not cite|do not cite'"' ../expert_guidance/GUIDANCE.md ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md ../fact_graph/facts/13151e527ea18cb0.md ../fact_graph/facts/352e15c5acb74e86.md ../fact_graph/facts/d7d67e80115d22f9.md ../fact_graph/facts/c199c6b3b0cd3c89.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces

 succeeded in 0ms:
../fact_graph/facts/c199c6b3b0cd3c89.md:10:## statement
../fact_graph/facts/c199c6b3b0cd3c89.md:11:# Paired endpoint adjoints and the complete localized-source radiation
../fact_graph/facts/c199c6b3b0cd3c89.md:20:## 1. Original physical hypotheses
../fact_graph/facts/c199c6b3b0cd3c89.md:75:## 2. Complete finite paired adjoint
../fact_graph/facts/c199c6b3b0cd3c89.md:151:## 3. Original moments and exact cutoff source
../fact_graph/facts/c199c6b3b0cd3c89.md:187:## 4. A different full-source comparison: two radiating channels
../fact_graph/facts/c199c6b3b0cd3c89.md:300:## 5. Scope and first unresolved implication
../fact_graph/facts/c199c6b3b0cd3c89.md:316:## proof
../fact_graph/facts/c199c6b3b0cd3c89.md:317:# Complete proof attempt: finite paired adjoint and original-source radiation
../fact_graph/facts/c199c6b3b0cd3c89.md:329:## 1. Actual-fluid entrance and endpoint Taylor data
../fact_graph/facts/c199c6b3b0cd3c89.md:396:## 2. Complete finite rows and the cosine-defect correction
../fact_graph/facts/c199c6b3b0cd3c89.md:523:## 3. Exact complete finite Lagrange pairing and rank loss
../fact_graph/facts/c199c6b3b0cd3c89.md:577:## 4. The original two moments paired with all finite rows
../fact_graph/facts/c199c6b3b0cd3c89.md:754:## 5. The full curved-tube current and longitudinal commutator
../fact_graph/facts/c199c6b3b0cd3c89.md:845:## 6. Exact annular and interface terms for the original sources
../fact_graph/facts/c199c6b3b0cd3c89.md:906:## 7. Alternative complete-source adjoint: low angular harmonics
../fact_graph/facts/c199c6b3b0cd3c89.md:991:## 8. Matching radiation upper scales, complete successor retained
../fact_graph/facts/c199c6b3b0cd3c89.md:1047:## 9. All remaining original source and annular compensation
../fact_graph/facts/c199c6b3b0cd3c89.md:1089:## 10. Exact status
../fact_graph/facts/c199c6b3b0cd3c89.md:1112:## Appendix A. Complete leading radiation determinant and the successor
../fact_graph/facts/c199c6b3b0cd3c89.md:1275:## intuition
../fact_graph/facts/d7d67e80115d22f9.md:10:## statement
../fact_graph/facts/d7d67e80115d22f9.md:11:# Actual phase rank transfer at a genuine zero-twist endpoint
../fact_graph/facts/d7d67e80115d22f9.md:162:## proof
../fact_graph/facts/d7d67e80115d22f9.md:163:# Complete lower-state transfer at a genuine zero-arc endpoint
../fact_graph/facts/d7d67e80115d22f9.md:172:## 1. Original physical scope and precise question
../fact_graph/facts/d7d67e80115d22f9.md:247:### 1.1. Internal regularity calculation from the accepted raw row
../fact_graph/facts/d7d67e80115d22f9.md:305:## 2. Complete finite reconstruction, with no suppressed lower load
../fact_graph/facts/d7d67e80115d22f9.md:394:## 3. Exact first transport of both phase columns on a nonzero component
../fact_graph/facts/d7d67e80115d22f9.md:469:### 3.1. Equivalent finite-jet test on either ORIGINAL conormal source
../fact_graph/facts/d7d67e80115d22f9.md:553:## 4. Finite rank transfer restriction, first for an adjacent component
../fact_graph/facts/d7d67e80115d22f9.md:607:## 5. The actual zero set: accumulating components, with no neighbor assumption
../fact_graph/facts/d7d67e80115d22f9.md:649:## 6. Entire first nontrivial forcing: the order-four transfer
../fact_graph/facts/d7d67e80115d22f9.md:736:## 7. Failed flat-forcing estimate: an exact auxiliary operator diagnostic
../fact_graph/facts/d7d67e80115d22f9.md:853:## 8. A second own-fluid continuation test: the quotient and its exact cost
../fact_graph/facts/d7d67e80115d22f9.md:916:## 9. Exact norm cost of the remaining actual-source transfer
../fact_graph/facts/d7d67e80115d22f9.md:961:## 10. Status and precise remaining question
../fact_graph/facts/d7d67e80115d22f9.md:982:## Appendix A. Concrete dependency and elementary-input audit
../fact_graph/facts/d7d67e80115d22f9.md:989:### A.1. Accepted inputs, conventions, and hypothesis checks
../fact_graph/facts/d7d67e80115d22f9.md:1061:### A.2. Finite polynomial decomposition and compatibility
../fact_graph/facts/d7d67e80115d22f9.md:1078:### A.3. The precise ODE facts, with a direct proof
../fact_graph/facts/d7d67e80115d22f9.md:1119:### A.4. Smooth division, flatness, and the finite norm estimate
../fact_graph/facts/d7d67e80115d22f9.md:1154:## intuition
../fact_graph/facts/2c98210dc59fde04.md:10:## statement
../fact_graph/facts/2c98210dc59fde04.md:11:# Complete actual-wall source rank and phase current
../fact_graph/facts/2c98210dc59fde04.md:217:## proof
../fact_graph/facts/2c98210dc59fde04.md:218:# Proof
../fact_graph/facts/2c98210dc59fde04.md:220:## 1. Dependencies, actual domains, and interior continuation
../fact_graph/facts/2c98210dc59fde04.md:293:## 2. Complete finite-boundary-order proof
../fact_graph/facts/2c98210dc59fde04.md:404:## 3. The complete original source jet and compactness
../fact_graph/facts/2c98210dc59fde04.md:451:## 4. First nonzero source current, including critical zeros
../fact_graph/facts/2c98210dc59fde04.md:488:## 5. The actual one-sided fluid current
../fact_graph/facts/2c98210dc59fde04.md:526:## 6. Whole-wall sublevel estimates
../fact_graph/facts/2c98210dc59fde04.md:587:## 7. General exposed curves and the full coefficient tower
../fact_graph/facts/2c98210dc59fde04.md:631:## 8. Forced transport and the conditional periodic consumer
../fact_graph/facts/2c98210dc59fde04.md:685:## 9. The existing orthogonal loop, with both physical phases retained
../fact_graph/facts/2c98210dc59fde04.md:728:## 10. Complete local smooth-wall diagnostic
../fact_graph/facts/2c98210dc59fde04.md:851:## 11. Scope and the remaining consumer
../fact_graph/facts/2c98210dc59fde04.md:877:## intuition
../fact_graph/facts/e134fee5ad2d6fa8.md:10:## statement
../fact_graph/facts/e134fee5ad2d6fa8.md:92:## proof
../fact_graph/facts/e134fee5ad2d6fa8.md:93:# Orthogonal exposed-loop transport: candidate v2
../fact_graph/facts/e134fee5ad2d6fa8.md:99:## Exact scope and proposed result
../fact_graph/facts/e134fee5ad2d6fa8.md:183:## 1. Lawful jets, without a reflected physical field
../fact_graph/facts/e134fee5ad2d6fa8.md:212:## 2. Exact tube Laplacian and the leading two terms
../fact_graph/facts/e134fee5ad2d6fa8.md:267:## 3. The first resonant compatibility equation
../fact_graph/facts/e134fee5ad2d6fa8.md:345:## 4. Closed-loop, torsion-zero, and phase consequences
../fact_graph/facts/e134fee5ad2d6fa8.md:419:## 5. Finite boundary order needed by the application
../fact_graph/facts/e134fee5ad2d6fa8.md:498:## 6. Transfer interpretation and limitations
../fact_graph/facts/e134fee5ad2d6fa8.md:537:## 7. Why the geometric conditions are not angle identities
../fact_graph/facts/e134fee5ad2d6fa8.md:569:## Dependencies and source audit
../fact_graph/facts/e134fee5ad2d6fa8.md:591:# Standard PDE inputs consulted for the X candidates
../fact_graph/facts/e134fee5ad2d6fa8.md:660:## intuition
../expert_guidance/GUIDANCE.md:1:# CURRENT independent ten-hour activation20261014T075449Z
../expert_guidance/GUIDANCE.md:8:# CURRENT Stage11 sole twelve-hour authorization —2026-10-13
../expert_guidance/GUIDANCE.md:17:# CURRENT Stage08 override and control — 2026-10-13 05:09UTC
../expert_guidance/GUIDANCE.md:26:# CURRENT Stage08 direct human quota continuation
../expert_guidance/GUIDANCE.md:28:# HUMAN OVERRIDE: original30minute deadline CANCELLED
../expert_guidance/GUIDANCE.md:40:# Stage07 19:08 method adjustment
../expert_guidance/GUIDANCE.md:48:# CURRENT STAGE07 — explicit hard-task authorization
../expert_guidance/GUIDANCE.md:57:## Historical guidance preserved below
../expert_guidance/GUIDANCE.md:59:# Current explicitly authorized STAGE06 — 20261012T143736Z
../expert_guidance/GUIDANCE.md:73:# Current explicitly authorized STAGE05 — 20261012T061036Z
../expert_guidance/GUIDANCE.md:77:## Stage05 initial actual control06:45UTC
../expert_guidance/GUIDANCE.md:80:## Stage05 content decision, actual07:42UTC
../expert_guidance/GUIDANCE.md:83:## Current final mathematical decision — 08:04UTC
../expert_guidance/GUIDANCE.md:99:# Current human-authorized STAGE04 — 20261011T164627Z
../expert_guidance/GUIDANCE.md:101:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
../expert_guidance/GUIDANCE.md:155:## Current19:18UTC control update (supersedes earlier live statuses above)
../expert_guidance/GUIDANCE.md:163:# Historical stage03 guidance (preserved verbatim below)
../expert_guidance/GUIDANCE.md:165:# Current authorized foundations continuation — 20261011T061631Z
../expert_guidance/GUIDANCE.md:185:## Actual interruption state
../expert_guidance/GUIDANCE.md:188:## Account choice resolved — same-stage recovery
../expert_guidance/GUIDANCE.md:191:## Source correction received in resumed main, 2026-10-11
../expert_guidance/GUIDANCE.md:194:## Response-commutator caution, 2026-10-11T06:53Z
../expert_guidance/GUIDANCE.md:197:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
../expert_guidance/GUIDANCE.md:201:## Operator status steering07:32UTC
../expert_guidance/GUIDANCE.md:204:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
../expert_guidance/GUIDANCE.md:209:## Stage04 live19:43 allocation
../fact_graph/facts/352e15c5acb74e86.md:10:## statement
../fact_graph/facts/352e15c5acb74e86.md:11:# Finite-order twist-zero restriction and full first-successor residue exclusion
../fact_graph/facts/352e15c5acb74e86.md:163:## proof
../fact_graph/facts/352e15c5acb74e86.md:164:# Complete proof candidate for finite-order twist zeros
../fact_graph/facts/352e15c5acb74e86.md:179:## 1. Actual jet entrance and a least section germ
../fact_graph/facts/352e15c5acb74e86.md:230:## 2. Exact gauged tube operator
../fact_graph/facts/352e15c5acb74e86.md:284:## 3. All lower sections without division by the leading amplitude
../fact_graph/facts/352e15c5acb74e86.md:361:## 4. The complete smooth raw load and every resonant freedom
../fact_graph/facts/352e15c5acb74e86.md:453:## 5. Pointwise rational reduction on a punctured arc
../fact_graph/facts/352e15c5acb74e86.md:528:## 6. The entire tower and the flatness induction
../fact_graph/facts/352e15c5acb74e86.md:629:## 7. Legitimate reduction, exact order, and indicial arithmetic
../fact_graph/facts/352e15c5acb74e86.md:701:## 8. Full first successor, excess powers, and the necessary residue
../fact_graph/facts/352e15c5acb74e86.md:813:## 9. Two actual origins, including at a multiple zero
../fact_graph/facts/352e15c5acb74e86.md:845:## 10. Explicit simple-zero specialization and precise boundary of scope
../fact_graph/facts/352e15c5acb74e86.md:888:## intuition
../fact_graph/facts/13151e527ea18cb0.md:10:## statement
../fact_graph/facts/13151e527ea18cb0.md:11:# Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion
../fact_graph/facts/13151e527ea18cb0.md:19:## 1. Complete physical statement and notation
../fact_graph/facts/13151e527ea18cb0.md:259:## proof
../fact_graph/facts/13151e527ea18cb0.md:260:# Proof for the zero-twist successor and two-phase exclusions
../fact_graph/facts/13151e527ea18cb0.md:265:## 2. Actual own-fluid entrance and finite origins
../fact_graph/facts/13151e527ea18cb0.md:315:## 3. Exact zero-twist operator and the first two corrections
../fact_graph/facts/13151e527ea18cb0.md:378:## 4. Entire odd response and both fifth-order wall shifts
../fact_graph/facts/13151e527ea18cb0.md:463:## 5. Projection of the complete PDE source, including n=2
../fact_graph/facts/13151e527ea18cb0.md:526:## 6. All-degree collection and the scalar pencil
../fact_graph/facts/13151e527ea18cb0.md:600:## 7. Actual currents, free Z, and two different physical orders
../fact_graph/facts/13151e527ea18cb0.md:705:## 8. Complete own-fluid consumer for the explicit local exclusion
../fact_graph/facts/13151e527ea18cb0.md:735:### 8.1. Complete tower modulo flat coefficients
../fact_graph/facts/13151e527ea18cb0.md:782:### 8.2. Indicial coefficient and the two actual indices
../fact_graph/facts/13151e527ea18cb0.md:813:### 8.3. Finite sign tests and the straight-arc arithmetic
../fact_graph/facts/13151e527ea18cb0.md:867:### 8.4. Extension to a flat twist point, without declaring it an arc
../fact_graph/facts/13151e527ea18cb0.md:893:### 8.5. Whole-zero-loop energy consumer
../fact_graph/facts/13151e527ea18cb0.md:952:## 9. What the first row leaves free
../fact_graph/facts/13151e527ea18cb0.md:990:## 10. Identically zero first rows: a next whole row and the exact limit
../fact_graph/facts/13151e527ea18cb0.md:1070:## 11. Proof audit and status
../fact_graph/facts/13151e527ea18cb0.md:1103:## intuition

exec
/bin/bash -lc "sed -n '1,170p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.


codex
The cited facts provide the common fluid-side jets and finite boundary order needed for the opening steps. I’m now checking the singular ODE construction and the transport formulas, including the full lower-order sources used in the rank argument.
exec
/bin/bash -lc "sed -n '1,258p' ../fact_graph/facts/13151e527ea18cb0.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 13151e527ea18cb0
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion

Author: stage11r2b. Project cb-uniqueness-20261010t153933z.
Stage 20261014T075449Z, author round02 frozen candidate. Execution backend PHAROS.
Status **AUTHOR_UNVERIFIED**. No fact_submit is authorized in this round;
none has been made. This manuscript is a single proof candidate, not a
new accepted fact. General N/X/CB/SC remain independently OPEN.

## 1. Complete physical statement and notation

Fix arbitrary k>0 and d in S^2 before choosing the obstacles, and retain
only p(z)=exp(ik d dot z), with coefficient exactly one. For j=1,2 let D_j
be nonempty bounded open subsets of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundaries
Gamma_j and connected own exteriors G_j=R^3 minus closure(D_j).
Let U_j=p+s_j be their actual sound-soft fields, locally H^1 to their
walls, satisfying (Delta+k^2)U_j=0 in the WHOLE G_j, U_j=0 on the WHOLE
Gamma_j, with outgoing s_j. Set

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed orthogonal curve gamma. Take its arclength s, oriented by
T=gamma'=nu_1 cross nu_2, where nu_j points out of the corresponding
material and into its own fluid. Write e_1=nu_2, e_2=nu_1 and

    T'=x e_1+y e_2,
    e_1'=-xT+tau e_2,       e_2'=-yT-tau e_1.

The real smooth functions x,y are curvature components. In the actual tube

    Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s),

write the original wall graphs, with their Taylor factorials included, as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

Here d_1,d_2 are graph coefficients, distinct from the obstacles D_j.
All graph coefficients are real smooth functions of s. All higher wall
coefficients remain the actual ones. A prime means d/ds.

Choose a nonempty connected open arc I of gamma on which tau is
IDENTICALLY zero. No extension of this condition outside I is assumed.
Under F_1=F_2, fact e134fee5ad2d6fa8 forces

    delta=b+f=0 on I, hence f=-b.                         (1.1)

All formulas below concern this actual zero-twist arc and use (1.1).
Define the four real geometric coefficients

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+x a'-y e',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                           +(x y''+y x'')/8+5x'y'/24.     (1.2)

The letters C,D,B,V in (1.2) are scalar functions, not a curve, obstacle,
or physical field space. For every positive even integer n define

    L_n A =
      C A''+[C'+(n+2)D]A'
       +[(n+1)(n+3)B+(n+1)D'/2+V]A.                     (1.3)

No coefficient in (1.2) divides by tau, C, D, or a field amplitude.

Here are the candidate conclusions.

(a) Suppose a real or complex actual phase combination u has all transverse
Taylor sections below n identically zero on an open subarc and has
nonzero section W_n=A(s)H_n there, in the real positive gauge

    h=1-xX-yY, W=h^(1/2)u, H_r=Im(X+iY)^r,
    C_r=Re(X+iY)^r, H_0=0, C_0=1.

Then n is positive even and its FIRST COMPLETE degree n+4 compatibility
is exactly L_n A=0. Its unscaled angular residual is

    n(n+4)/[(n+1)(n+3)] L_n A.                          (1.4)

The arbitrary harmonic amplitude Z(s)H_(n+2) at the next even degree
contributes zero to this row ONLY after including its whole degree n+3
wall response. The arbitrary degree n+4 harmonic also remains free in
this row. Neither function is set to zero in the actual tower.

(b) For the original-source assertions in this part, apply (a) to the
ORIGINAL COMPLEX common jet of U_1,U_2, and take its actual amplitudes
A and Z. Put w=Im(conjugate(A)A'). The undivided current law is

    (Cw)'+(n+2)D w=0.                                  (1.5)

On a connected subarc J where C is nowhere zero,

    C(s)w(s) exp((n+2) integral_(s_*)^s D/C)=constant.    (1.6)

This allows w to be nonzero. It is a restriction on the spatial phase
of the actual leading source, not a claim of constant phase.

Let q_j=partial_(nu_j)U_j on each original wall. In the two graph
coordinates r used above, the leading longitudinal current is

    Im(conjugate(q_j)partial_s q_j)
       =n^2 w r^(2n-2)+O(r^(2n-1)),                   (1.7)

for both j. More precisely, writing P=-(A''+(k^2+K/4)A)/[4(n+1)],
the leading potentially nonzero transverse current coefficients are

    Im(conjugate(q_1)partial_r q_1)
       =[2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)),
    Im(conjugate(q_2)partial_r q_2)
       =[-2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)).                          (1.8)

In particular Z disappears from (1.3), but does NOT disappear from the
actual conormal phase currents. No unknown current is discarded.

(c) On any J where C is nowhere zero, the two actual real phases have
the following exhaustive leading alternatives. Either their leading
coefficient image has real dimension two at one common n, in which case
w is nowhere zero for the complex leading A; or one constant phase
rotation gives distinct finite even section origins n<m, with real
nonzero leading sections A_n H_n and A_m H_m, respectively.
The functions A_n,A_m may have zeros; nonzero means nonzero as sections.

For the latter alternative put Q=A_n A_m and
W_nm=A_n A_m'-A_m A_n'. The FULL mixed-current relation is

    (C W_nm)' + (n+m+4)D W_nm/2
      =-(m-n)/2 [(D Q)'+2(n+m+4)B Q].                  (1.9)

The forcing on the right is retained. On a wall, replace A_n,A_m by
their corresponding constant real conormal multipliers; the same
relation holds for the resulting product and determinant.

If instead C=0 identically and D is nowhere zero on J, every first
coefficient has a one-dimensional real solution space and the actual
phases have two distinct origins after constant phase elimination.
Setting E_0=V-B-D'/2, their determinant has the more explicit form

    W_nm=(m-n)/D [E_0/((n+2)(m+2))-B]Q.                (1.10)

No assumption of common orders, common nonvanishing amplitudes, or an
order that stays constant across singular points is made.

(d) Here is an explicit original-pair exclusion. Suppose a subarc J of I
has C=D=0 identically, and at some s_0 in J there is a sign epsilon in
{1,-1} such that

    epsilon B(s_0)>=0,
    epsilon[15B(s_0)+V(s_0)]>0.                        (1.11)

Then F_1 cannot equal F_2. This is an actual condition on the unchanged
geometry and the originally fixed k. No geometric modification or
realization of prescribed coefficients is used.

More generally, the following FINITE POINT conditions suffice; C and D
need not vanish identically on a neighborhood. At a point s_0 in I assume

    C(s_0)=C'(s_0)=D(s_0)=0,
    c_*=C''(s_0)/2, d_*=D'(s_0),
    b_*=B(s_0), v_*=V(s_0).                           (1.12)

For positive even n and nonnegative integer m set

    I_n(m)=c_* m(m+1)+(n+2)d_* m
            +(n+1)(n+3)b_*+(n+1)d_*/2+v_*,
    R_*={(n,m): n>=2 even, m>=0 integer, I_n(m)=0}.    (1.13)

Equality F_1=F_2 necessarily implies that R_* contains at least TWO
DISTINCT pairs. The index n is the first normal degree with a nonflat
tangential coefficient at s_0; it need not be the first nonzero section
germ. The two phases can share n and have different m. Neither lower
flat section germs nor their forced successors are deleted.

Here is a finite geometric sufficient condition for exclusion. Put
e_*=15b_*+3d_*/2+v_*. Suppose one sign epsilon satisfies

    epsilon c_*>=0, epsilon d_*>=0, epsilon b_*>=0,
    epsilon e_*>=0,                                  (1.14)

and either epsilon e_*>0, or all of

    e_*=0,
    epsilon(2c_*+4d_*)>0,
    epsilon(20b_*+d_*)>0.                             (1.15)

Then R_* has at most one pair, so F_1 cannot equal F_2.
Condition (1.11) is included by c_*=d_*=0 and epsilon e_*>0.

There is also a useful straight-arc specialization not requiring
epsilon d_*>=0. If x=y=0 on I and C(s_0)=C'(s_0)=0, then
d_*=-2c_*, v_*=0. The sufficient test

    epsilon c_*>=0, epsilon(b_*-c_*)>0                (1.16)

also excludes equality for every actual positive even origin.

At such a straight-arc point with c_*!=0, equality also necessarily
requires b_*/c_* to be a rational number at most one whose reduced
numerator and denominator are both odd (the numerator may be negative).
This arithmetic concerns a double zero of C inside the zero-twist
class, not a finite-order zero of tau.

For the general coefficients in (1.12), equality forces c_*,d_*,b_*
to be linearly dependent over Q. Indeed the two distinct indicial
equations eliminate v_* and leave a nonzero rational linear relation.
No such rational dependence is assumed for an arbitrary original pair.

Finally, (1.12)--(1.16) and the two-index necessity remain valid if the
zero-arc hypothesis is replaced by tau being FLAT at s_0: every
s-derivative of tau vanishes there. In this extension delta is flat
by accepted 352e15c5acb74e86. Only the indicial assertions and their
exclusions are extended. The exact interval equation (1.3) and its
interval current laws are NOT asserted where tau is nonzero.

(e) The row is not an identity on the zero-twist class: its coefficient
of the independently occurring fifth-wall difference is
(n+1)(n+3)(d_1-d_2)A. Special geometries can make the row identically zero.
Section 10 gives a fully evaluated next independent whole row in a
precise such subclass and states why no universal finite independent
row exists for every smooth zero-arc geometry.

(f) Here is a separate WHOLE-LOOP specialization. Assume, in addition,
that tau=0 on the entire original closed curve, not merely I. All
coefficients in (1.2) are then periodic. If one sign epsilon satisfies

    epsilon C>0 everywhere on the loop,
    epsilon B<=0 everywhere,
    epsilon H<=0 everywhere, H=15B+V-D'/2,
    at least one of B,H,D' is not identically zero,   (1.17)

then F_1 cannot equal F_2. This additional conclusion is not used to
extend an arbitrary zero arc around the whole loop. Under the three
sign conditions, the exact remaining first-row borderline is
B=H=D'=0 identically. Then V=0, D is constant and every positive
even n has a one-dimensional real periodic constant kernel for L_n.
No exclusion of that borderline by this first-row test is claimed.

All these conclusions are finite one-sided jet assertions. They assert
neither convergence of an infinite tower nor a Helmholtz extension into
material, equality in hidden fluid, extra observed incidence, removal of
resonant kernels, or general N/X/CB/SC uniqueness.


exec
/bin/bash -lc "sed -n '170,216p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.


exec
/bin/bash -lc "rg -ni 'do not cite|don.t cite|forbidden|prohibit|source correction|retract|citation' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '1,162p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
191:## Source correction received in resumed main, 2026-10-11

 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.


exec
/bin/bash -lc "sed -n '10,161p' ../fact_graph/facts/d7d67e80115d22f9.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '230,452p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual phase rank transfer at a genuine zero-twist endpoint

Author stage11r2b. Stage 20261014T075449Z, round05. PHAROS.
Whole native-review payload based on the complete frozen round02 object.
NECESSARY_CONSTRAINT / SCOPED_PHASE_RESTRICTION. Proof: PROOF.md.
Acceptance is determined only by the native terminal receipt and fact graph.
This endpoint statement is separate from accepted zero-arc fact 13151e527ea18cb0.

Fix arbitrary k>0 and d in S^2 and retain p(x)=exp(ik d dot x), with
coefficient one. For i=1,2 let D_i be nonempty bounded open obstacles
with path-connected materials, complete compact connected embedded
one-sided smooth walls Gamma_i, and connected own exteriors
G_i=R^3 minus closure(D_i). Their actual sound-soft fields U_i=p+s_i
are locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout G_i,
vanish on the whole Gamma_i, and have outgoing scattered fields s_i.
Use the complete complex FF4 convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Suppose F_1=F_2. Let E be the unbounded component of G_1 intersect G_2.
Assume the original walls meet orthogonally along a smooth embedded
closed curve gamma contained in Gamma_1 intersect Gamma_2 intersect
boundary(E). Orient its arclength t by T=nu_1 cross nu_2, with nu_i the
normal from material into its own fluid. Put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

At a chosen point t=0 use the actual tube
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). Write the walls as

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+O(r^4),
    f_2=e r^2+f r^3+O(r^4),
    delta=b+f, C=-2ae-b-ax+ey+xy/2.

The coefficients include their Taylor factorials; every higher actual
wall coefficient is retained in the proof. Assume tau=0 on I=(-eta,0)
and tau!=0 at points arbitrarily close to 0 on the positive side. Thus
0 is a genuine endpoint. The positive side may have a single adjacent
nonzero interval, infinitely many components, isolated zeros or
accumulating zero sets. Assume C(0)!=0 and shrink I so C is nonzero
there. No assumption is made on C away from this neighborhood.

The actual common exposed jets are named in the positive real gauge
W=(1-xX-yY)^(1/2)U. Write W_j for its degree-j homogeneous normal
section. For positive even j let z_j be the coefficient of
H_j=Im(X+iY)^j in the TOP harmonic part of W_j. This is a fixed finite
linear functional of the actual normal jet; it is defined smoothly
across all twist zeros. Let n be the least degree nonzero as a complex
section on I. Then n is positive even, W_j=0 for j<n on I, and
W_n=A H_n with A=z_n. Lower sections may be nonzero on the positive
side despite being flat at 0.

**Proposed endpoint restriction.** If Re A and Im A are independent real
functions on I, then w(0)=Im(conjugate(A(0))A'(0)) is nonzero. There is
a neighborhood of 0 with the following property. For any connected
component J of {tau!=0} on the positive side which either has 0 as
its endpoint or has BOTH endpoints in that neighborhood, and every
t_* in J, the finite actual matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2)

has real rank TWO. Its rank is independent of the interior point t_*.

Equivalently, take either original conormal source q_i=partial_(nu_i)U_i
in its graph coordinate r and write

    a_(i,ell)(t)=partial_r^ell q_i(t,0)/ell!.

Then the finite matrix with rows
(Re a_(i,j-1)(t_*),Im a_(i,j-1)(t_*)), j=2,4,...,n-2, has rank two.
All lower forced responses are included in the equivalence; the change
from z_j to these source coefficients is a real lower triangular matrix
with nonzero diagonal, reconstructed from the entire PDE and both wall
substitutions. This is a necessary condition on the actual source, not
an extra physical observation or a source prescription.

Consequently n=2 or n=4 cannot have two independent leading real phases
at such a genuine endpoint. For those two origins, A has one constant
complex phase on the connected regular-C zero arc. The other actual
real phase has a finite later normal origin after that constant phase
is eliminated; it has NOT been excluded. Thus this conclusion is a
scoped phase restriction, not a pair-uniqueness theorem.

For n=6 the required source condition is explicitly

    Delta_i(t)=Im(conjugate(a_(i,1)(t))a_(i,3)(t)) != 0

on every component under consideration. With all the original source
terms retained, these determinants satisfy

    Delta_2=-Delta_1,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i.

They are nevertheless flat at 0. Their nonzero values away from 0 do
not contradict finite boundary order of the higher whole field.

The complete finite transport is specified in PROOF.md
Sections 2--3. Its undivided rows are

    K_j{tau z_j'+[tau'/2+(j+1)delta]z_j}+F_j=0,
    K_j=j(j+2)/(j+1),

where F_j is evaluated by the full polynomial source and both exact
binomial wall substitutions, with every lower coordinate and forced
section retained. On each nonzero component this gives a real triangular
finite system for the two actual phase columns. Its homogeneous part
has diagonal -tau'/(2tau)-(j+1)delta/tau; all off-diagonal coefficients
are explicitly generated by that finite procedure. Endpoint limits are
taken only after adding the complete forced and homogeneous responses.
The entire first nontrivial F_4 is printed in proof Section 6.

For any surviving same-origin rank-two branch at n>=6, a further precise
norm consequence holds. Let J_i(t) be the lower source matrix just
defined and let E_0 have columns (Re z_n(0),(Re z_n)'(0)) and
(Im z_n(0),(Im z_n)'(0)). On the actual two-dimensional source image,
define T_i(t)[J_i(t)v]=E_0v for v in R^2. With the ordinary Euclidean
norms on these fixed finite-jet spaces, for every integer M>=0 one has

    ||T_i(t)|| >= c_M t^-M

on the relevant components sufficiently close to 0, for some c_M>0.
This follows from flatness of all lower source entries and invertibility
of E_0. It is a necessary growth cost, not a physical upper bound.

The proof also supplies an independent full own-fluid quotient argument
for the degree-two case. It factors both physical real phases by the
two actual wall defining functions, retains their conormal sources,
and derives 2tau R'=0 from the actual Helmholtz equations and symmetry
of the mixed Hessian. At higher multiplicity extra real nodal sheets
prevent the required quotient from being a smooth unit; their source
response is not discarded.

The blanket assertion that flat lower forcing divided by flat tau is
bounded is false at the auxiliary finite-operator level. Proof Section 7
gives an exact smooth construction satisfying the full first two tube
rows with C=1 on the zero arc and C(0)=1 (hence C nonzero near 0)
and a nonflat upper section, but F_4/tau unbounded.
It is neither a physical counterpair nor a realization of the infinite
tower or of the original scattering source.

Only accepted e134fee5ad2d6fa8, 352e15c5acb74e86 and 2c98210dc59fde04
are proposed mathematical predecessors. The regular second-order
zero-arc row is reconstructed internally from the accepted full raw row;
round01 is not adopted as a fact. No division by a possibly vanishing
physical amplitude, analytic wall, equality in hidden fluid, material
PDE extension, nonresonance, convexity, or changed incident field occurs.
The C(0)=0 class, two independent flat lower states at n>=6, later
distinct physical origins, and general N/X/CB/SC remain unresolved.


 succeeded in 0ms:
## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).


exec
/bin/bash -lc "sed -n '526,705p' ../fact_graph/facts/13151e527ea18cb0.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. All-degree collection and the scalar pencil

The table in Section 4 and (4.5) simplify before expanding derivatives.
Set

    B_geom=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2).

Then

    Sigma/n =
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
        +[-a R_x A+e R_y A]/(2M)
        -(b+L ae)H_op A/(2M).                        (6.1)

For explicit arithmetic, the b(a^2+e^2) coefficient is
(n^2+5n-2)/2+M(n+2)/2-LM=-3.
The ae(a^2+e^2) coefficient is
nM(n-1)/6-M^2(n+2)/2+L(n^2+3n-1)/3=-2.
The ag+ec coefficient is L-M=2. The remaining derivative terms are
exactly the last three summands in (6.1).

Insert (6.1) and J_n=n(Mae-b)A into (5.5). Dividing only by the nonzero
integer nr gives the COMPLETE unreduced expression

    R_n[A]/(nr)=
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
      -(b+L ae)H_op A/(2M)
      +[-a R_x A+e R_y A]/(2M)
      -H_op((Mae-b)A)/(2L)
      +[R_x(aA)-R_y(eA)]/(2L)+G_A/(2N).              (6.2)

Collect A'',A',A after multiplying by N. The three coefficients are

    A'':  -2ae-b-ax+ey+xy/2 = C,
    A':   M[2(ae)'+b'+x a'-y e']
                      -ax'+ey'+(xy)'/2 = C'+(n+2)D,
    A:    N[B_geom-a'e']+M D'/2+V.                  (6.3)

For the first line,
ae[1-L/(2M)-M/(2L)]=-2ae/N, and
-b/(2M)+b/(2L)=-b/N. The two R terms contribute
(-ax+ey)/N, and G_A contributes xy/(2N).
For the second line the product rule gives the printed coefficient
directly. The identity
C'+D=-ax'+ey'+(xy)'/2 then gives its alternative form.
For the last line, the second derivatives of ae combine to
(ae)''/L and those of b to b''/(2L); together with
(xa'-ye')'/(2L) they give D'/(2L). The remaining product-rule term
is -a'e'. The potential terms are

    -(2ae+b)V_0
       -[a(Kx+x'')-e(Ky+y'')]/4
       +Kxy/8+(xy''+yx'')/8+5x'y'/24,

which equal V in (1.2). This verifies every k^2, curvature and derivative
term without using a logarithmic derivative of A.

Equations (6.2)--(6.3) prove (1.4) for every positive even n, including
n=2. They are a written algebraic proof, independently of the computation
audit. With t=n+2, the same operator has the useful symmetric form

    L_n A=(C A')'+t[D A'+D'A/2]
                        +[t^2 B+V-B-D'/2]A.          (6.4)

On C!=0, put J(s)=integral D/C and A=exp(-tJ/2)Y. Product
differentiation gives

    L_n A=exp(-tJ/2)
      { (C Y')'+[t^2(B-D^2/(4C))+V-B-D'/2]Y }.        (6.5)

This is a local change of dependent variable, not a periodicity or
global boundary condition. It does not eliminate either solution of a
regular second-order equation.

## 7. Actual currents, free Z, and two different physical orders

For the original source formulas in this section, A and Z are the
coefficients of the ORIGINAL COMPLEX fields' common jet. Their real
phase projections are used separately only in the phase alternatives
and indicial arguments. Take Im(conjugate(A) times (1.3)). Since
Im(conjugate(A)A'')=w' and all coefficients are real, this gives
Cw'+[C'+(n+2)D]w=0. It proves (1.5) everywhere, including zeros of C.
Integration only where C!=0 proves (1.6).

To derive (1.7)--(1.8), use the exact zero-wall identities on wall 1:

    U_X=-f_(1,r)U_Y,       U_s=-f_(1,s)U_Y,
    q_1=sqrt(1+f_(1,r)^2+f_(1,s)^2/h^2) U_Y.

Because W=0 on the wall, U_Y=h^-1/2 W_Y there. The square-root/gauge
multiplier is real, with constant term one. Consequently for real
smooth functions u_1,v_1 (whose explicit values are irrelevant to an
imaginary determinant),

    q_1=nA r^(n-1)+u_1 A r^n
                 +[(n+2)Z+nP+v_1 A]r^(n+1)+O(r^(n+2)). (7.1)

There is no hidden A' in this coefficient: wall trace differentiation
has already incorporated the entire s component of the normal.
On wall 2 the corresponding exact formula uses U_X, with real positive
multiplier and constant term one. Since
partial_X H_n(0,r)=-n sigma r^(n-1) and
partial_X H_(n+2)(0,r)=(n+2)sigma r^(n+1),

    q_2=-n sigma A r^(n-1)+u_2 A r^n
           +[sigma((n+2)Z-nP)+v_2 A]r^(n+1)+O(r^(n+2)), (7.2)

with u_2,v_2 real. Taylor remainders here retain all fixed tangential
derivatives on compact subarcs.

For q=sum a_j r^j, the coefficient of its transverse current from
indices i<j is (j-i)Im(conjugate(a_i)a_j)r^(i+j-1).
The indices n-1,n have collinear complex coefficients, so contribute
zero. At indices n-1,n+1 insert (7.1),(7.2), and use

    Im(conjugate(A)P)=-w'/[4(n+1)].

This yields (1.8). The lowest longitudinal term is the square of
the real leading multiplier times w, giving (1.7).
In particular the sum of the two transverse coefficients is
-n^2 w'/(n+1), while their difference is
4n(n+2)Im(conjugate(A)Z). The original source retains the missing Z phase.

For the physical phase alternatives, work first on a connected regular
subarc C!=0 and choose the least complex section degree n for U.
The image of the real two-dimensional space mathcal P in its degree-n
amplitude functions has rank one or two. Every image solves the same
real second-order equation. For two such real solutions, the Wronskian
satisfies (1.5). Vanishing of the Wronskian at one point implies it
vanishes everywhere by (1.6). A nonzero solution's value and derivative
cannot both vanish at a point: write the equation as a first-order real
two-component system; an integral estimate on a small interval gives
uniqueness for zero initial data, and successive intervals give uniqueness
on J. Therefore zero Wronskian makes the two solutions constant real
multiples on J. This proves rank two is exactly w nowhere zero.

If the rank is one, choose one constant phase rotation making the whole
leading A real. Its imaginary physical phase is nonzero in its own
exterior by the fixed incident-plane argument. The accepted finite-order
result forces a finite next least section degree m>n on J. It is even and
its leading A_m satisfies the same derived row at m. This permits isolated
zeros of A_n or A_m and makes no crossing claim at C=0.

For two real leading amplitudes, subtract A_m L_n A_n from
A_n L_m A_m. Writing Q=A_n A_m and W_nm=A_n A_m'-A_m A_n',
the zeroth coefficient difference is

    E_m-E_n=(m-n)[(n+m+4)B+D'/2].

The first derivative terms split into
[(n+m+4)/2]D W_nm+[(m-n)/2]D Q'.
The resulting equality is exactly (1.9).
For the conormal amplitudes on either wall, the multipliers are
c_(1,l)=l and c_(2,l)=-l(-1)^(l/2), for l=n,m.
Multiplying both Q and W_nm by their product preserves (1.9).

These are the leading actual current coefficients after the phase rotation:

    kappa_(j,r)=(m-n)c_(j,n)c_(j,m)Q r^(n+m-3)
                                       +O(r^(n+m-2)),
    kappa_(j,s)=c_(j,n)c_(j,m)W_nm r^(n+m-2)
                                       +O(r^(n+m-1)). (7.3)

They hold also at zeros of the amplitudes as finite coefficient identities.
No nonzero-current assertion is made at a zero of their printed leading
product; later coefficients remain present there.

When C=0 identically and D!=0, the coefficient of A' in (1.3) is
(n+2)D, so the equation is a regular real first-order equation. A nonzero
solution is a nonzero real constant times a nowhere-zero real generator.
Thus the rank-one elimination and finite later phase apply. Its logarithmic
derivative is

    A_n'/A_n=-[(n+2)B+D'/2+(V-B-D'/2)/(n+2)]/D.

Subtracting the n and m formulas gives (1.10). This is not a reason to
delete the later phase: the transverse determinant in (7.3) is then
nowhere zero.

## 8. Complete own-fluid consumer for the explicit local exclusion

exec
/bin/bash -lc "sed -n '187,201p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC

exec
/bin/bash -lc "sed -n '10,315p' ../fact_graph/facts/c199c6b3b0cd3c89.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Paired endpoint adjoints and the complete localized-source radiation

Author stage11r2b, activation 20261014T075449Z, round08. PHAROS.
Whole native-review payload derived from the complete B06 version v02,
with the regular-C interval clarification G1. Acceptance is determined
only by the native terminal receipt and fact graph. Its conclusions are
a scoped adjoint limitation and necessary actual-source restrictions,
not a pair exclusion.

## 1. Original physical hypotheses

Fix k>0 and a unit vector d in R3 before choosing the obstacles, and retain
p(x)=exp(ik d dot x), with coefficient exactly one. For i=1,2 let D_i be
nonempty bounded open sets with path-connected materials, complete compact
connected embedded one-sided smooth boundaries Gamma_i, and connected own
exteriors G_i=R3 minus closure(D_i). Let U_i=p+s_i be their actual
sound-soft fields, smooth from their own fluids to their walls, with
(Delta+k^2)U_i=0 in the whole G_i, zero trace on the whole Gamma_i, and
outgoing s_i. Use FF4: s_i(r omega)=exp(ikr)F_i(omega)/(4pi r)+O(r^-2).
Assume F_1=F_2, and let E be the unbounded common-fluid component.

Let gamma be an exposed smooth closed orthogonal intersection curve in
Gamma_1 intersect Gamma_2 intersect boundary(E). Material-outward normals
are nu_i, arclength t is oriented by T=nu_1 cross nu_2, and

    e_1=nu_2, e_2=nu_1,
    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Here x,y,tau are real smooth functions. The actual tube is
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). The original walls have equations

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

All coefficients include Taylor factorials; every higher actual wall
coefficient is retained. Set delta=b+f, h=1-xX-yY, W=sqrt(h)U,
H_m=Im(X+iY)^m and C_m=Re(X+iY)^m. The common W is used only in the
local union of the two own fluids and in their common exposed jets.
The fourth local material sector is not filled with a PDE solution.

Assume tau=0 on I=(-eta,0), nonzero-twist points approach 0 from the
positive side, and

    C=-2ae-b-ax+ey+xy/2,                 C(0)!=0.

Choose eta>0 sufficiently small that C is nowhere zero on [-eta,0],
and fix I=(-eta,0) with this choice BEFORE defining n or imposing the
leading-phase independence below. Independence on a longer zero arc
containing zeros of C is not a substitute for this hypothesis on I.

Let n be the least nonzero complex normal section degree on I. Define
z_m as the top H_m coefficient of the actual degree-m section W_m in
the harmonic-free normal polynomial convention in the proof. Thus n is
positive even, W_n=A H_n on I, A=z_n, and all lower sections are flat
at 0. Suppose Re A and Im A are independent on I. Accepted
d7d67e80115d22f9 then gives n>=6 and

    w_0=Im(conj(A(0))A'(0)) !=0.

No adjacent nonzero interval is assumed. Infinitely many accumulating
components of {tau!=0} are allowed.

## 2. Complete finite paired adjoint

Put j=n+2, Z=z_j, zeta=(z_2,z_4,...,z_(n-2)),
K_m=m(m+2)/(m+1), and T_m=tau partial_t+tau'/2+(m+1)delta.
The finite prescription in proof Sections 2--3 defines complete smooth
differential loads F_n[zeta], G_n[zeta] and a real second-order operator
R_n=c_2 partial_t^2+c_1 partial_t+c_0, without any division by tau.
It retains every forced section and both full wall substitutions.
The exact actual rows are

    K_n T_n A+F_n[zeta]=0,
    R_n A+K_j T_j Z+G_n[zeta]=0.                    (S1)

This includes the explicit cosine-defect correction between the
first-wall representative and the averaged raw representative. In
particular no lower derivative hidden in that correction is removed.
At 0 the entire Taylor jet of R_n equals that of kappa_n L_n, where

    kappa_n=n(n+4)/[(n+1)(n+3)],
    D=2(ae)'+b'+xa'-ye',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(x^2+y^2)C/4-(2ae+b)k^2+(-ax''+ey'')/4
                              +(xy''+yx'')/8+5x'y'/24,
    L_n A=C A''+[C'+(n+2)D]A'
                 +[(n+1)(n+3)B+(n+1)D'/2+V]A.

For real smooth multipliers alpha,beta the A,Z part of the complete
Lagrange concomitant is

    B_n(alpha,beta;A,Z)=K_n tau alpha A+K_j tau beta Z
                  +c_2 beta A'+[c_1 beta-(c_2 beta)']A.          (S2)

All lower concomitants are the explicit finite integration-by-parts
sums in the proof. At 0 they vanish by actual lower-state flatness.
The formal adjoint of T_m is
T_m^*=-tau partial_t-tau'/2+(m+1)delta.

Consider any two smooth solutions of the homogeneous formal adjoint of
the COMPLETE finite system through (S1), including any of its earlier
lower rows. Let beta_0,beta_1 be their multipliers of the last row.
The endpoint rows on (A(0),A'(0)) furnished by their full concomitants
have determinant

    c_2(0)^2[beta_0(0)beta_1'(0)-beta_1(0)beta_0'(0)]=0.         (S3)

This conclusion also holds for any smooth two-row annihilation that
eliminates Z, whether or not the lower adjoint equations are solved.
It follows from T_j^*beta_b=0 and nonzero-twist points approaching 0.
It does not assume a polynomial bound for a singular inverse.

Conversely two regular solutions of R_n^*beta=0 can recover A(0),A'(0),
with the complete Z and lower-load integrals in proof (4.5). Thus the
nonzero endpoint determinant is retained by a forced adjoint identity.
For the two actual moment kernels themselves, proof (4.4a)--(4.4b)
constructs the regular inhomogeneous adjoints with zero right terminal
data. All lower-state and tau-weighted integrals in that construction
are flat in R, with polynomial cutoff bounds proved only for the
regular R_n adjoint. The nonflat moments remain in the left zero-arc
boundary concomitants, with the direct Z response and entire actual
higher-source tail retained. No singular inverse bound is inferred.
Its scalar current is exactly

    K_n tau w_A=-Im(conj(A)F_n),
    (c_2 w_A)'+(c_1-c_2')w_A
                 =-Im(conj(A)[K_j T_j Z+G_n]),
    w_A=Im(conj(A)A').                              (S4)

The differentiated curved-tube current and distributional source test
in proof Sections 5--6 include their full coefficient, annular, and
interface commutators. They reproduce these forced identities; they
do not supply a second homogeneous restriction on w_0.

The limitation in (S3) is only for this specified regular finite adjoint
elimination. No statement about all possible source comparisons or
about nonexistence of the endpoint branch is claimed.

## 3. Original moments and exact cutoff source

Let o=gamma(0), and use Cartesian coordinates (xi_1,xi_2,z) at o along
(e_1(0),e_2(0),T(0)). Choose a fixed smooth nonnegative radial function
chi, equal one on [0,1] and zero on [2,infinity). Put chi_R(x)=chi(|x-o|/R).
Let U_i^0 be the zero extension only into D_i, and put

    w=U_1^0-U_2^0,
    S=q_1 delta_Gamma1-q_2 delta_Gamma2,
    q_i=partial_(nu_i)U_i,
    S_R=chi_R S, S_R^out=(1-chi_R)S,
    f_R=2 grad chi_R dot grad w+(Delta chi_R)w.

All hidden-fluid values of w are retained. Exactly Lw=S and
L(chi_R w)=S_R+f_R, with L=Delta+k^2. These are distributional zero
extensions and do not assert a physical PDE in material.

For

    phi_0=cos(kz) Re(xi_1+i xi_2)^(n-1),
    phi_1=sin(kz) Re(xi_1+i xi_2)^(n-1)/k,
    Q_b=<S_R,phi_b>=-<f_R,phi_b>,
    I_n=int_R2 chi(sqrt(t^2+r^2))r^(2n-2)dt dr,
    J_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^(2n-2)dt dr,

the full original sources satisfy

    Q_0=n I_n A(0)R^(2n)+O(R^(2n+1)),
    Q_1=n J_n A'(0)R^(2n+2)+O(R^(2n+3)),
    Im(conj(Q_0)Q_1)=n^2 I_n J_n w_0 R^(4n+2)+O(R^(4n+3)).   (S5)

I_n,J_n are strictly positive. Proof Section 4 pairs the ENTIRE finite
source functionals with (S1), with the exact actual higher-source tail
displayed, so (S5) is not obtained by substituting a leading polynomial
for the complete source.

## 4. A different full-source comparison: two radiating channels

On the unit sphere with ordinary area measure define the fixed smooth
Herglotz densities

    g_0(theta)=3 theta_1/(4pi i k),
    g_1(theta)=-15 theta_1 theta_z/(4pi k^2),
    psi_b(x)=int_S2 g_b(theta) exp(ik theta dot(x-o))dtheta.

Both psi_b are real entire Helmholtz solutions, with
psi_0=xi_1+O(|x-o|^3), psi_1=z xi_1+O(|x-o|^4).
They are mathematical adjoints, not additional observed illuminations.
Put P_b=<S_R,psi_b> and define

    I_hat_n=int_R2 chi(sqrt(t^2+r^2))r^n dt dr>0,
    J_hat_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^n dt dr>0.

Then the COMPLETE paired source moments satisfy

    P_0=n I_hat_n A(0)R^(n+2)+O(R^(n+3)),
    P_1=n J_hat_n A'(0)R^(n+4)+O(R^(n+5)),
    Im(conj(P_0)P_1)=n^2 I_hat_n J_hat_n w_0 R^(2n+6)
                                                    +O(R^(2n+7)). (S6)

For each of the two actual real phases a=R,I, let S_R^a be the
corresponding real signed surface source and define its exact outgoing
potential and FF4 far field by

    V_R^a(x)=int Phi_k(x-y) dS_R^a(y),
    Phi_k(z)=exp(ik|z|)/(4pi|z|),
    F_R^a(omega)=int exp(-ik omega dot(y-o))dS_R^a(y).

The radiation Gram matrix is G_R=(int_S2 conj(F_R^a)F_R^b)_(a,b=R,I).
It is real symmetric. It includes both same-wall and both cross-wall
terms, and its entries also equal

    4pi sum_(i,l=1)^2 epsilon_i epsilon_l
      int_Gamma_i int_Gamma_l chi_R(x)chi_R(y)q_i^a(x)q_l^b(y)
                   sinc(k|x-y|)dS_y dS_x,            (S7)

where epsilon_1=1,epsilon_2=-1 and sinc(s)=sin(s)/s, sinc(0)=1.
No cross-wall term or critical source zero is omitted.

For all sufficiently small R, G_R is positive definite, and

    liminf_(R->0) det G_R/R^(4n+12)
       >=(16pi^2 k^6/45)n^4 I_hat_n^2 J_hat_n^2 w_0^2 >0,
    det G_R <= C_rad R^(4n+12).                      (S8)

Equivalently, the singular values of the real map
(v_R,v_I) -> v_R F_R^R+v_I F_R^I in L2(S2) satisfy

    c R^(n+2)<=s_max<=C R^(n+2),
    c R^(n+4)<=s_min<=C R^(n+4).                     (S9)

The constants depend on the fixed actual pair, k,chi and its smooth
jets, not on R. The proof explicitly retains the arbitrary n+2 response
when establishing the upper estimate for the phase with A(0)=0.

The entire complementary ORIGINAL source S_R^out radiates with far
fields -F_R^R,-F_R^I. The complete annular load f_R does so as well.
Consequently the local/complementary four-column radiation Gram matrix
is exactly [[G_R,-G_R],[-G_R,G_R]]. It has rank two, with the scales in
(S8)--(S9); the complementary source is not replaced by a remainder.

There is a stronger complete leading-coefficient statement. Put
sigma=(-1)^(n/2), v_normal=e_1(0)+sigma e_2(0), and
c_geo=(n+1)(sigma a(0)-e(0)). Rotate only the real phase basis so that
A(0)=a_*=|A(0)|>0, and write b_*=Im A'(0)=w_0/a_* in that basis.
For its imaginary phase, define the real scalar m_* and real vector p_*
by the actual source moment limits

    m_*=lim_(R->0) R^(-n-4)<S_R^I,1>,
    p_*=lim_(R->0) R^(-n-4)<S_R^I,x-o>.               (S10)

These limits exist; proof Appendix A gives finite coefficient-extraction
formulas retaining the entire n+2 response and every required wall term.
The two complete leading radiation profiles are

 F_R^R/R^(n+2) -> n a_* I_hat_n[c_geo-ik v_normal dot omega],
 F_R^I/R^(n+4) -> m_*-ik p_* dot omega
       -k^2 n b_* J_hat_n (T(0) dot omega)(v_normal dot omega), (S11)

uniformly on the sphere. Thus det G_R/R^(4n+12) has an actual limit,
not only a liminf. Its exact value is

 (4pi)^2 n^2 a_*^2 I_hat_n^2
  { (c_geo^2+2k^2/3)
       [m_*^2+(k^2/3)|p_*|^2+(2k^4/15)n^2 b_*^2 J_hat_n^2]
                   -[c_geo m_*+(k^2/3)v_normal dot p_*]^2 }. (S12)

In particular this limit is at least

 (32pi^2 k^4/15)n^4 I_hat_n^2 J_hat_n^2 w_0^2
                                      (c_geo^2+2k^2/3)>0. (S13)

The arbitrary successor and all other terms in m_*,p_* remain in the
nonnegative degree-zero/degree-one Gram contribution of (S12). They
cannot cancel the displayed degree-two spherical harmonic in (S11).
This is a restriction on the radiation of the complete actual source,
not a claim that the successor itself or its wall current vanishes.
More explicitly, writing z_*=Im Z(0) in that same phase basis, its
entire contribution to the second profile is

 (n+2)I_hat_(n+2) z_*
   [(n+3)(-sigma a(0)-e(0))-ik(e_1(0)-sigma e_2(0))dot omega]. (S14)

All Z'(0) terms at this order cancel by the displayed Taylor parity;
higher Z derivatives remain at higher orders. The exact determinant
(S12) is strictly convex in this actual successor scalar, as evaluated
in proof (A6), while the nonzero quadratic harmonic persists for every
value. This does not prescribe or optimize a physical source.

## 5. Scope and first unresolved implication

The new adjoint rank statement (S3) prevents a particular regular finite
elimination from observing the two endpoint coordinates. The alternative
(S6)--(S9) is a full-source radiation restriction with exact constants
and actual compensating sources. It does not give an upper bound from
the flat lower conormal state. A contradiction would still require an
independent o(R^(4n+12)) upper bound for this entire radiation determinant,
or another incompatible original-source condition. Such a bound is not
assumed or proved. Whole-field doubling is not used.

No physical counterpair, changed wall, extra measured data, analytic
boundary, removed resonance, or hidden-fluid equality occurs. General
N, X, CB and SC remain OPEN. This whole object's verification status
is determined only by its native terminal receipt and actual fact graph.


codex
I found a sign error in the displayed degree-five source: the \(H_1\) term from \(-2\beta_{\rm geo}\mathcal D(uH_2)\) contributes \(-2\tau\xi_2u\), but equation (8.3) prints a plus sign. This affects the stated order-four forcing and the later degree-six recipe. I’ll continue checking the remaining sections and references.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: John K. Hunter Notes on Partial Differential Equations Chapter 2 Theorem 2.10 Corollary 2.11 A twice continuously differentiable harmonic function on an open subset of Euclidean space is real analytic there. On a connected open set two harmonic functions with identical derivatives of every order at one interior point agree throughout the set. ...
web search: 
web search: 'Theorem 2.10'
web search: 
web search: '(4.34)'
web search: 
web search: 
codex
The external citations match the stated results and their uses here. The smooth singular ODE argument also checks out. The sign error remains decisive: it changes the printed \(F_4\) by \(-4a\tau\xi_2u\), so the complete-source formulas require correction before the whole submission can be accepted.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3102f5d697bdf803225a91bfcc89cd8c5500c2e1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
+    "critical_errors": [
+      {
+        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
+        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3102f5d697bdf803225a91bfcc89cd8c5500c2e1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
+    "critical_errors": [
+      {
+        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
+        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
    "critical_errors": [
      {
        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3102f5d697bdf803225a91bfcc89cd8c5500c2e1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
+    "critical_errors": [
+      {
+        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
+        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
+}

codex
{
  "verification_report": {
    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
    "critical_errors": [
      {
        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3102f5d697bdf803225a91bfcc89cd8c5500c2e1
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T154135Z_f8a5d0635839/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
+    "critical_errors": [
+      {
+        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
+        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
+}

tokens used
142,457
{
  "verification_report": {
    "summary": "Wrong as submitted. The sequential review found a sign error in the explicit degree-five section that propagates into the claimed complete order-four and degree-six sources. No separate defect was found in the smooth singular ODE construction or the endpoint rank arguments using the exact general recurrence. The cited internal facts support the stated entrances and contain no inherited P3 narrowing. After arXiv theorem searches, the external statements and their applicability were verified against [Hunter, Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), [Hunter, Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), and [Chandler-Wilde et al., Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf).",
    "critical_errors": [
      {
        "location": "Proof Section 8, equation (8.3), SminusH; propagation through (8.4) and Section 9, equations (9.1)-(9.3)",
        "issue": "The term +2 tau xi2 u in SminusH has the wrong sign. From (2.1), the contribution -2 beta_geo mathcal D(u H2) equals -2 beta_geo u' H2 + 4 tau beta_geo u C2. Since beta_geo=xi1 X+xi2 Y and Y C2=(H3-R2 H1)/2, its contribution to the R2 H1 coefficient is -xi1 u' - 2 tau xi2 u. Thus the correct expression is SminusH=-x F_H+y F_C-xi1 u'-2 tau xi2 u-(Kx+eta1)u/4, also matching equation (3.5) of cited fact 352e15c5acb74e86. The printed expression exceeds this by 4 tau xi2 u. Consequently the printed W5 exceeds the reconstructed section by (tau xi2 u/6)(R2^2 H1-H5), whose transverse Laplacian is 4 tau xi2 u R2 H1. It therefore fails its claimed degree-five PDE row. The printed Z1 differs by -(2/3)tau xi2 u, and the printed F4 differs from the correct residual by -4 a tau xi2 u. No hypothesis forces these terms to vanish on nonzero-twist components. Equations (9.1)-(9.3) explicitly reuse these sections and F4, so their asserted complete F6 and reduced transport coefficients must also be corrected. Flatness of this discrepancy at the endpoint does not validate the asserted exact positive-side identities."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace +2 tau xi2 u by -2 tau xi2 u in (8.3), and propagate the correction through P5, W5, Z1, Sigma and F4. In particular, F4_correct=F4_printed+4 a tau xi2 u, and b42_correct=b42_printed-(5/6)a xi2. Reconstruct the degree-six load and its reduced coefficients in (9.1)-(9.3) using the corrected sections, and check their agreement with the general finite recurrence (2.1)-(2.4). The structural scalar and rank arguments need not be discarded, but the full-source identities must be consistent before resubmission."
}
