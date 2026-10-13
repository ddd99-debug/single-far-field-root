# F1: signed pairing for the existing actual cosine-model field

Status: exploratory helper candidate, no native submission or acceptance.
First formula saved at the first natural derivation point on 2026-10-13.

Exact quantifiers and geometry: fix k,R>0, kappa=1/R, theta modulo
2pi, alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and their positive quarter-turns
w_i. Fix real a_1,a_2, epsilon!=0 and integer r>=1. The exact sheets
are t v_i+f_i(theta,t)w_i with

    f_1=a_1 t^4, f_2=a_2 t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta),
    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    mu(x)=sqrt(1/4+b(x+1)(x+2)).

As in the accepted exact-model domain, n is an existing positive
multiple of 3 with mu(n) a positive integer and
mu'(x)>=r/3+delta_slope for all x>=n, delta_slope>0.
Let V be ANY already existing nonzero jointly real-analytic complex
solution on a full-circle tube, with every actual transverse degree
below n zero, satisfying the complete PDE below and both entire local
sheet equations. The actual first nonzero degree q may exceed n; it is
not selected or altered. In a physical application U is the analytic
germ of the original common total field, obtained at its own analytic
wall portions by the accepted X25 entrance, with the specified actual
material/fluid sides and no other wall in the designated common-fluid
collar. No assertion covers a general nonanalytic wall or a different
crossing curve. The fixed original incident p remains coefficient one.

Use the exact X25 circle chart and put V=(1-kappa X)^(1/2)U.
The full equation is

    V_XX+V_YY+a(X)V_theta theta+c(X)V=0,
    a(X)=kappa^2/(1-kappa X)^2,
    c(X)=k^2+a(X)/4.

For any two EXISTING solutions V,W in the common real analytic collar,
with no projections or deletion of their lower Taylor coefficients,

    partial_X(bar W V_X-V bar W_X)
    +partial_Y(bar W V_Y-V bar W_Y)
    +partial_theta[a(X)(bar W V_theta-V bar W_theta)]=0.       (F1.1)

This follows by multiplying the V equation by bar W and subtracting V
times the conjugate W equation. Both coefficients are real and a does
not depend on theta. If both fields vanish on either actual sheet, the
normal flux there vanishes exactly, including its theta-normal component.
Thus the Green pairing on transverse cuts of the complete local sector
is conserved; its inner-cut limit is zero at the intersection circle.
This is a correlated signed identity for the actual full field. It is
not a positive norm bound and by itself does not imply V=0.

## 2. Exact angular Green balance, with the complete moving-wall metric

For clarity first choose the sector between the positive branches of
wall 1 and wall 2, oriented from v_1 to v_2. The same calculation on
another actual sector uses its outward normal signs and its actual
positive or negative t branches; no material-side change is made in a
physical use. This sector need not be asserted to be physical: the
accepted actual analytic germ exists in the whole sufficiently small
real tube. Physical use remains restricted to the designated fluid part.

Write gamma_i(theta,t)=t v_i+f_i(theta,t)w_i and define

    F_i(theta,X,Y)=w_i dot (X,Y)-f_i(theta,v_i dot (X,Y)),
    Q_i(theta,t)=(w_i dot grad_(X,Y)V)(theta,gamma_i(theta,t)),
    beta_i(theta,t)=1+(partial_t f_i)^2
                         +a(gamma_(i,X))(partial_theta f_i)^2.     (F1.2)

Here Q_i is an actual transverse directional derivative, not a freely
specified wall density. On a zero wall, differentiation of its full
trace gives

    grad_(theta,X,Y)V=Q_i grad_(theta,X,Y)F_i,
    V_theta=-f_(i,theta) Q_i.                                   (F1.3)

In coordinate volume dtheta dX dY let A=diag(a,1,1). For the outward
wall orientation s_i grad F_i/|grad F_i|, one has exactly

    (n dot A grad V)dS=s_i beta_i Q_i dtheta dt.                 (F1.4)

Indeed the area element is |grad F_i|dtheta dt. This retains the
theta-normal contribution a f_theta^2. In the chosen sector s_1=-1,
s_2=+1. All coefficients are real and beta_i>0.

Since P commutes with partial_theta, W=V_theta is a lawful PDE
partner, but its second-wall trace is the NONZERO expression (F1.3).
Let t_2(theta,rho)>0 be the solution of

    t_2^2+f_2(theta,t_2)^2=rho^2,

and let I(theta,rho) be the exact angular interval cut from the sector
by X^2+Y^2=rho^2. The divergence theorem applied to (F1.1), followed
by the inner-radius limit, gives

    M_V(rho):=2rho Re integral_T integral_(I(theta,rho))
                              bar(V_theta) V_rho dphi dtheta
       = integral_T integral_0^(t_2(theta,rho))
             g'(theta)t^5 beta_2(theta,t)|Q_2(theta,t)|^2 dt dtheta.
                                                                  (F1.5)

For a different sector the right side is the oriented sum of its wall
integrals. The first-wall term is zero because f_(1,theta)=0.
To identify the cut current with M_V, integrate the term
-V partial_theta bar(V_rho) by parts in theta over the moving interval.
The extra endpoint terms vanish because V=0 on BOTH actual endpoints.
The inner-cut term tends to zero since V vanishes to positive order
at the intersection circle. This is an exact identity for each small
rho, without a formal inverse, seed convergence, or residual deletion.

## 3. The first resonant row of the signed load

Let q be the ACTUAL first nonzero transverse degree and write

    V_q=A(theta)H_q, A=c_+ exp(i m theta)+c_- exp(-i m theta),
    m=mu(q), q in A_n, sigma_q=cos(q alpha).

The complete formal classification of accepted c3b12ad171482057 is
used only to identify this finite jet; both c_+ and c_- are kept.
Direct differentiation gives

    Q_2(theta,t)=q sigma_q A(theta)t^(q-1)+O(t^(q+1)),
    beta_2=1+O(t^6), t_2(theta,rho)=rho+O(rho^7).

Consequently the coefficient at the first possible degree is

    [rho^(2q+4)] M_V(rho)
          =q^2/(2q+4) integral_T g'(theta)|A(theta)|^2 dtheta=0.
                                                                  (F1.6)

The last zero is exact: g' has frequencies +/-r, whereas |A|^2 has
only 0,+/-2m. The slope hypothesis gives m>r, hence 2m!=r.
For example mu(q)>mu'(q)(q+1)>(r/3)(q+1)>=4r/3, using
mu(q)^2-b(q+1)(q+3/2)=b(q+1)/2+1/4>0.
Neither sign was dropped. No higher origin can change this first row.

## 4. Reflection-conjugation and the full phase-interference load

Define the anti-linear involution

    (J V)(theta,X,Y)=bar(V(-theta,X,Y)).                       (F1.7)

Because the coefficients of P are real and theta independent and
both exact walls are even in theta, J maps the COMPLETE actual
analytic two-wall kernel into itself. This acts on the existing
convergent germ. It does not require realizing a formal origin as an
analytic field, and no reflected field is asserted physical on an
original global exterior.

If J V=V, then |Q_2(theta,t)|^2 is even in theta. The functions beta_2
and t_2 are even, while g' is odd. Hence the full right side of (F1.5)
vanishes for every small rho, not just to first order:

    J V=V  implies  M_V(rho)=0.                              (F1.8)

Every nonzero actual kernel vector has a nonzero J-real component:

    V_R=(V+JV)/2, V_I=(V-JV)/(2i), V=V_R+i V_I,
    JV_R=V_R, JV_I=V_I.

Thus if the actual analytic kernel is nonzero, at least one NONZERO
actual analytic germ satisfies (F1.8). The standard angular Green
pairing therefore has no positive norm lower bound on that nonzero
local analytic kernel. If the kernel is zero this statement is vacuous.
This is conditional on a nonzero kernel and does NOT prove one exists.

There is also an exact row explanation preserving every origin/sign.
At each finite cutoff use the accepted full formal expansion
V=sum_a c_a V^a, a=(q,+/-). Each normalized column has real Fourier
coefficients in real transverse polynomial coordinates, because its
leading Fourier coefficient is real and the full recurrence has real
Fourier multipliers and real cosine convolutions. Hence J V^a=V^a
coefficientwise. Let Q_a be its full second-wall derivative series.
Define, coefficientwise in rho,

    H_ab(rho)=integral_T integral_0^(t_2(theta,rho))
                     g' t^5 beta_2 Q_a bar(Q_b) dt dtheta.

Each coefficient involves finitely many origins and known finite jets;
no convergence of an individual V^a is used. Reflection and conjugation
give

    H_ba=bar(H_ab)=-H_ab,  H_aa=0,
    H_ab=i K_ab,  K_ab real, K_ba=-K_ab,
    M_V=-2 sum_(a<b) K_ab Im(c_a bar(c_b)).                    (F1.9)

This identity is formal coefficientwise for the basis expansion, and
its sum equals the Taylor series of the exact convergent quantity
(F1.5) for the actual V. It is not an assertion that the displayed
infinite matrix series is absolutely summable as written. In
particular every diagonal seed contribution vanishes; the observable
retains only correlated relative-phase interference between seeds.

The first unpaid arrow is now sharper: obtain an original-source
constraint on the full interference form (F1.9), or construct a
different coercive pairing with its full commutator/source paid. The
first-order angular Green pairing alone cannot exclude the full local
kernel. For the original physical U the consumer remains exactly
(partial_R-Lambda_out)U=(partial_R-Lambda_out)p; J-real local
components are not automatically admissible global scattering fields.

## 5. A positive wall load and its complete bulk/cut compensation

The symmetry obstruction does not end the calculation. For a real
smooth periodic f define the actual finite differential field

    W_f=f V_theta+(f'/2)V.

Its ENTIRE equation and wall trace are

    P W_f=a[2f' V_theta theta+2f'' V_theta+(f'''/2)V],
    W_f|gamma_i=-f f_(i,theta) Q_i.                          (F1.10)

Thus this partner is forced unless f is constant. Apply the same Green
identity with this source retained, and integrate in theta. The terms
with f'' cancel by integration by parts; moving-wall endpoint terms
vanish because V=0. Define

    B_f(rho)=integral_(Omega_rho)
                    a[2f'|V_theta|^2-(f'''/2)|V|^2] dtheta dX dY,
    M_f(rho)=rho Re integral_T integral_(I(theta,rho))
                  [2f bar(V_theta)V_rho+f' V bar(V_rho)] dphi dtheta.

The exact identity, on the oriented positive-branch sector, is

    M_f(rho)-integral_T integral_0^t_2
                         f g't^5 beta_2 |Q_2|^2 dt dtheta=B_f(rho).
                                                                  (F1.11)

Take the concrete multiplier f=-g'. Since g''=-r^2g, this becomes

    Wpos_V(rho):=integral_T integral_0^t_2
                           (g')^2 t^5 beta_2 |Q_2|^2 dt dtheta
                =B_(-g')(rho)-M_(-g')(rho),                       (F1.12)
    B_(-g')(rho)=integral_(Omega_rho)
                    a g[2r^2|V_theta|^2+(r^4/2)|V|^2] dtheta dX dY.

The wall load is nonnegative and is strictly positive for every
nonzero actual kernel germ at sufficiently small rho. Both the bulk
term and the transverse cut are indispensable; W_f is not homogeneous.

More precisely, for the actual first row q,A above,

    C_q=pi q^2 epsilon^2 r^2 (|c_+|^2+|c_-|^2)/(2q+4)>0,
    Wpos_V(rho)=C_q rho^(2q+4)+O(rho^(2q+5)),
    B_(-g')(rho)=O(rho^(2q+5)),
    M_(-g')(rho)=-C_q rho^(2q+4)+O(rho^(2q+5)).                 (F1.13)

These are limits for the ONE existing convergent field; constants in
the remainders may depend on that field and its actual later seeds.
No common radius or all-seed convergence is asserted.

For the first line, use (F1.2) and the leading derivative in section 3.
Since m>r, the 0,+/-2r frequencies of (g')^2 do not meet the +/-2m
cross terms of |A|^2. Hence

    integral_T (g')^2|A|^2=pi epsilon^2 r^2(|c_+|^2+|c_-|^2).

For the bulk bound, through excess degree two the actual full field is

    V=A rho^q sin(q phi)(1+c_2 rho^2)+O(rho^(q+3)),
    c_2=-[k^2+kappa^2(1/4-m^2)]/[4(q+1)],

with c_2 real, by the complete PDE/wall recurrence. The same holds
after theta differentiation. The angular integrals of both g|A|^2
and g|A'|^2 vanish. Taylor expansion of a(X) through degree two changes
no theta frequency. Replacing the moving sector by its tangent sector
at these orders costs O(rho^(2q+5)), since its angles change by O(rho^3).
This proves the bulk estimate without discarding any later coefficient.

## 6. Independent finite-row reconstruction of the negative cut coefficient

The nonzero coefficient in (F1.13) can be checked without inferring it
from the Green balance. The ACTUAL degree-q+4 coefficient has the
cosine-forced harmonic part

    [V_(q+4)]_new cosine=-(eta q/zeta) g A H_(q+4).             (F1.14)

Here the rest has only the original +/-m angular frequencies. Formula
(F1.14) follows directly from the full wall equation: the degree-q+4
wall-2 source is -q cos(q alpha)g A; the first-wall source at this
frequency is zero; the PDE source at this degree contains no g.
Division by sin((q+4)alpha)=cos(q alpha)eta zeta gives (F1.14).
The possible free row q+3 has not entered this PDE or wall equation.
This is also the finite first-edge instance of accepted X25 (7.1)-(7.2).

Set c=-eta q/zeta, S=sin(q phi), T=sin((q+4)phi), h=|A|^2.
Use the two correlated terms V=A rho^q S+c g A rho^(q+4)T inside
the exact definition of M_f. Their degree-2q+4 cross contribution,
after theta integration, is

    -4c [integral_0^alpha S T dphi] integral_T f g' h dtheta.

To check all derivative terms, the theta integrand before integration
is exactly

    2c[(q+2)(f g h'+f' g h)+q f g' h]
      =2c(q+2)(f g h)'-4c f g' h.

For f=-g', and using q alpha in pi Z,

    integral_0^alpha S T dphi
       =(eta zeta/2)[1/4-1/(2q+4)]
       =eta zeta q/[4(2q+4)],

so the cross coefficient is

    -q^2/(2q+4) integral_T (g')^2|A|^2=-C_q.                 (F1.15)

Every other contribution at this total degree has only the original
carrier frequencies and vanishes under f or f'. Degree-q+2 paired
with itself is of that type. The free harmonic q+3 row contributes at
total degree 2q+3, but its transverse overlap with H_q is zero on
(0,alpha); its remaining same-carrier terms have zero angular integral.
There is no q+1 row. Moving-cut endpoint corrections begin beyond the
orders at issue; the full field is zero on the actual endpoints and
the leading harmonic is zero on the tangent endpoints. Thus (F1.15)
retains both signs, possible next resonant kernels, background potential,
and both intervening degree equations.

This gives a concrete positive first-row detector on the EXISTING field:

    lim_(rho->0) -rho^(-2q-4) M_(-g')(rho)=C_q>0.             (F1.16)

It is paid exactly by the cut, not a contradiction. The original-source
consumer would need an additional opposite inequality for this COMPLETE
bulk/cut quantity. Deleting that cut or calling W_f a homogeneous
two-wall field would create a false proof of kernel vanishing.

## 7. Actual sector orientation; no material sector is silently used

For the designated actual common-fluid sector let s_2=+/-1 be its
outward wall-2 normal sign relative to grad F_2, and let sigma_t=+/-1
be the sign of its wall-2 ray parameter t. Integrate that wall with
positive measure dt over [0,t_2] or [t_2,0], respectively. Put
delta=s_2 sigma_t and use the actual-sector multiplier f=-delta g'.
The complete sign-correct version of (F1.12) is then

    integral_T integral_(actual wall-2 segment)
            (g')^2 |t|^5 beta_2 |Q_2|^2 dt dtheta
       =delta B_(-g')^(sector)(rho)-M_(-delta g')^(sector)(rho).
                                                                  (F1.17)

The first-wall term remains exactly zero. Both possible tangent sector
openings, alpha and pi-alpha, have the actual q-th leading harmonic
zero on their endpoints. The bulk expansion still has zero angular
integral through total degree 2q+4. The positive coefficient C_q in
(F1.13) is unchanged, since |Q_2|^2 has leading factor
q^2|A|^2 |t|^(2q-2). Hence (F1.16), with M_(-delta g') on the actual
sector, holds without changing the specified material/fluid sides.
The direct overlap computation in section 6 checks one orientation;
the exact signed divergence identity proves all the orientations.

## 8. Candidate status and physical handoff

The integrated candidate is (F1.5), its full phase-interference form
(F1.9), and the positive load/cut identity (F1.17) with the strictly
positive leading coefficient (F1.13). It concerns ANY EXISTING nonzero
analytic two-wall field in the exact cosine model and never assumes
that separately normalized formal columns converge. All later origins
and both signs remain in its actual remainder. These calculations are
UNVERIFIED helper advice, not new accepted facts.

To F2/main: for an original actual field, the local source obstruction
to pursue is an inequality opposing

    lim_(rho->0) -rho^(-2q-4) M_(-delta g')^(sector)(rho)=C_q>0.

The exact bulk defect is delta times the integral of
a g(2r^2|V_theta|^2+r^4|V|^2/2). The finite multiplier field has this
nonzero PDE source; its transverse cut cannot be suppressed. A global
extension must retain these loads and the full inhomogeneous DtN
condition of the original coefficient-one plane wave. This last
source inequality is unpaid. The general analytic-kernel zero claim,
original-source incompatibility, and general X/CB/SC remain open.

## 9. Exact physical density and radial monotonicity of the local quantity

The positive local quantity has a direct physical-wall expression.
Put h=R-X=(1-kappa X)/kappa. On wall 2 the physical squared gradient
of its defining function is beta_2, and

    dS_phys=h sqrt(beta_2) dtheta dt,
    beta_2 |Q_2|^2=(1-kappa X)|partial_nu U|^2.

The normal in the last expression may be either unit orientation,
since only its modulus is used. Thus on the actual wall segment

    Wpos_V(rho)=kappa integral_(Gamma_2 segment)
        (g')^2 |t|^5 |partial_nu U|^2/sqrt(beta_2) dS_phys.   (F1.18)

For the axial Killing field K=partial_theta,
|K dot nu|=|g'| |t|^5/sqrt(beta_2), so equivalently the weight in
(F1.18) is |g'||K dot nu|. This uses the actual normal source of U;
it is not an arbitrary density test. The transformed full Green
pairing and bulk quantity are kappa times their physical counterparts,
because V=sqrt(1-kappa X)U and the multiplier acts only in theta.
The derivative of that transverse conjugating factor cancels from
the bilinear Green cut.

There is also exact radial monotonicity, with all loads retained.
For the endpoint t=t_2(theta,rho) on either signed branch,

    d/drho [delta B_(-g')-M_(-delta g')]
      =integral_T (g')^2 |t|^5 beta_2 |Q_2|^2
                        rho/|t+f_2 f_(2,t)| dtheta >=0.       (F1.19)

The denominator is nonzero for sufficiently small nonzero rho,
because f_2=O(t^4). This is the derivative of the complete wall
integral, using d|t|/drho=rho/|t+f_2 f_(2,t)|. Its leading value is
(2q+4)C_q rho^(2q+3)>0. The corrected cut has limit zero at the
intersection and increases immediately. This is a local monotonicity
identity, not a conserved positive quantity with zero outer value.
Extension beyond the model collar would require the full new wall and
volume terms; no unproved continuation through other walls is used.

## 10. What the finite row does and does not decide

The positive coefficient in (F1.16) depends only on the actual first
seed and the compulsory q+4 response; it cannot become a local
finite-jet contradiction. Indeed accepted c3b12ad171482057 supplies a
complete compatible formal column at each existing signed origin.
Every finite coefficient calculation above also applies to that
column, including its exact negative cut compensation. This observation
does not realize that column analytically. It identifies the type of
new input still needed: either a quantitative analytic-tail constraint
on an already existing field, or the full original physical source.
Merely declaring the signed cut zero after obtaining its explicit
negative coefficient is incompatible with the finite recurrence.

One further useful consistency check is the next order of the bulk.
In fact B_(-g')=O(rho^(2q+6)): the only potentially new angular terms
at degree 2q+5 are the q by q+3 harmonic cross terms, whose transverse
integral is zero because

    integral_(tangent sector) sin(q phi)sin((q+3)phi)dphi=0.

The nonharmonic q+3 terms have the original carrier frequencies and
their g-weighted angular integral vanishes. The theta dependence of
the actual moving angle first appears at order rho^4, whereas its
order-rho^3 shift is theta independent; at its endpoints the leading
harmonic vanishes. It therefore contributes nothing at degree 2q+5.
This refinement is not needed for (F1.13)–(F1.16), and does not change
the unpaid source arrow. It is recorded as an author check, not a
separate theorem or accepted fact.

Together with Q_2=q sigma_q A t^(q-1)+O(t^(q+1)), this also gives
Wpos=C_q rho^(2q+4)+O(rho^(2q+6)) and the refined actual-field limit

    -rho^(-2q-4) M_(-delta g')=C_q+O(rho^2).

This quantitative remainder is still for the one fixed actual germ;
it does not assert a uniform constant over all possible kernel vectors.
