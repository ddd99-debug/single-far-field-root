started_at_utc: 2026-10-12T07:45:34.565144+00:00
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
session id: 01a12f12-fd1c-7c12-be85-67507903fb33
--------
user
Run_id: 20261012T074534Z_0b95e15eca30. Statement: # Actual analytic entrance and the single-field short-arc obstruction

Fix real numbers k>0, R>0 and kappa=1/R, a point o in R^3, and an
orthonormal frame (e_x,e_y,a_axis). Let T=R/(2pi Z), with Lebesgue
measure dtheta and its ordinary complex L2 norm. Use the circle chart

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis

on a sufficiently small tube with R-X>0. Put z=X+iY and w=X-iY;
their complexifications are independent variables. Let alpha belong to
{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the positive
pi/2 rotation of v_i. Fix a_1,a_2 in R, epsilon in R\{0}, and r in
{1,2,...}. The two EXACT sheets in this chart, including their specified
one-sided material/fluid germs, are

    (X,Y)=t v_1+a_1 t^4 w_1,
    (X,Y)=t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

These are exact equations, with no further unspecified wall terms.
Put g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and

    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
    L=kappa^2(partial_theta^2+1/4).

Assume there is an EXISTING integer n in {3,6,9,...} with mu(n) a
positive integer, and a real delta>0 such that

    mu'(x)>=r/3+delta for every real x>=n.

All solutions considered in the analytic domain below have their actual
transverse Taylor coefficients zero in degrees less than n. This is a
hypothesis on the whole field, not a deletion of its lower degrees.
Define the set of existing origins

    A_n={q>=n:q in {3,6,9,...}, mu(q) is a positive integer}.

No infinitude of A_n is assumed. For d>=1 define
H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2. For a physical-coordinate
Helmholtz field U put V=(1-kappa X)^(1/2)U, using the branch equal
to one at X=0. Its full equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0.              (1)

Define the exact first-wall coordinate maps and inverse germs by

    Phi_+(xi)=xi+i a_1 xi^4, Phi_-(ups)=ups-i a_1 ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).

For a formal series F define the coefficientwise integration operator

    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t).

For one-axis data h(theta,xi) vanishing at xi=0 define the FULL
first-wall reconstruction

    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j
                          [h(theta,xi)-h(theta,ups)].          (2)

Here every theta derivative acts before any wall substitution. The
series is initially coefficientwise; the analytic bounds below give
its convergent meaning. Its exact second-wall arguments are

    xi_2(theta,t)=Psi_+(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)),
    ups_2(theta,t)=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g(theta)t^5)),
    Bwall h=(S h)(theta,xi_2(theta,t),ups_2(theta,t)).             (3)

Equivalently, put beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
Cwall h=h(theta,beta_wall(theta,xi)),
Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall(theta,xi)), and
Eop=I-Cwall-Jwall, where I is the identity operator. Then Eop h=0
means exactly Bwall h=0 on smaller analytic domains.

For R_0,tau>0 let X_(R_0,tau) be the complex Banach space of series

    h=sum_(p>=n,ell in Z) h_(p,ell) xi^p exp(i ell theta),
    h_(p,ell)=0 if |ell|>mu(p),
    ||h||_(R_0,tau)=sum |h_(p,ell)|R_0^p exp(tau|ell|)<infinity.

The same weighted coefficient norm for a series in two transverse
variables uses the sum of their exponents. Choose rho>0 such that

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1.

Define

    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),
    tau'=tau-Sigma_rho>0.

Choose s>0 satisfying

    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Let Y_(s,tau') be the FULL residual coefficient space of series
sum_(d>=0,ell in Z) b_(d,ell)t^d exp(i ell theta) with norm
sum |b_(d,ell)|s^d exp(tau'|ell|). No degree class or Fourier
frequency is removed. Define

    K=K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')),
    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                    (S h)(theta,Psi_+(X+iY),Psi_-(X-iY)).       (4)

Choose a connected small real meridian neighborhood N of (0,0) on
which (4) is jointly analytic with a positive angular strip, and a
nonempty open set V_0 subset N such that its product with ALL theta
lies in the specified common-fluid sector of the two original sheet
germs. In a physical application this sector must belong to the
unbounded common exterior component and no other original wall may
enter the collar. For B=(X,Y) in V_0 put T_B h=U_h(.,X,Y), and set

    M_h=closure_span^(L2(T)){T_B h:B in V_0},
    M=closure_span^(L2(T)){T_B h:B in V_0,h in K}.

All spans and scalar coefficients are complex.

The following is one integrated local theorem.

**Analytic domain and actual entrance.** Bwall is bounded with
||Bwall h||_(s,tau')<=C_rho||h||_(R_0,tau), and K is closed.
Equation (2) reconstructs the full analytic solution of the transformed
PDE with its first zero wall and first-axis value h; it also determines
the other pure axis and all mixed coefficients. Formula (4) identifies
K exactly with the analytic solutions in this input domain of the
full original equation (1) and both exact zero walls. Conversely every
analytic two-wall germ satisfying actual vanishing below n belongs to
some such K after positive radius and strip losses. This is a union
of analytic domains, not a common convergence claim for arbitrary
formal seed arrays.

Here is the physical entrance to that germ statement. Fix the original
arbitrary incident direction d_inc in S^2, and coefficient-one plane
p_inc(x)=exp(ik d_inc dot x). Suppose D_1,D_2 are nonempty bounded
open sets in R^3 with complete one-sided embedded C-infinity boundaries
Gamma_1,Gamma_2 and connected own exteriors
G_j=R^3\closure(D_j). They may in particular be CB obstacles, meaning
that each material is path connected and each complete boundary is
connected. Let U_j=p_inc+s_j be their actual sound-soft fields:
(Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is outgoing.
Use the full complex far fields in the convention
s_j(varrho omega)=exp(ik varrho)F_j(omega)/(4pi varrho)+O(varrho^(-2))
as varrho tends to infinity, omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Assume the complete complex far fields agree, and let U_1=U_2 on E
denote their common restriction. Suppose the circle Phi(T,0,0) is contained
in Gamma_1 intersect Gamma_2 intersect boundary(E), the local original
walls are exactly those printed above with their actual sides, and
the stated common-sector/no-other-wall condition holds. Finally suppose
the actual one-sided transverse jet of the conjugated field vanishes
below the printed n; n and the geometry must satisfy the same strict
slope assumptions, without altering that field.

Then U_1 and U_2 have a common nonzero analytic germ along the entire
circle, solving the PDE and both exact zero walls. Its first-axis
data belongs to one of the K just defined on sufficiently small
positive domains. This entrance uses analytic Dirichlet regularity
at each original analytic own-wall portion, not interior analyticity
alone. It asserts no analytic boundary for a general smooth CB pair
and no extension as a physical field inside material.

**Single-field finite-sum obstruction.** For EVERY admissible fixed
analytic domain above, EVERY such V_0, EVERY ONE fixed nonzero h in K,
EVERY angular arc I_arc with

    0<|I_arc|<=1/(100 exp(1)r),

and EVERY real C>=0, there are an integer J>=1, points B_1,...,B_J
in V_0 and complex scalars z_1,...,z_J such that

    F=sum_(j=1)^J z_j T_(B_j)h,
    ||F||_(L2(T))>C||F||_(L2(I_arc)).                            (5)

Thus restriction is not bounded below on M_h, already for the
meridian trace span of the SAME actual field. In particular, if
K is nonzero, no constant C_(I_arc) can give

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_(I_arc)||sum_(j=1)^J T_(B_j)h_j||_(L2(I_arc))         (6)

for ALL J, ALL h_j in this same K and ALL B_j in V_0, independently
of their number and coefficients. In (5) all h_j=z_j h are scalar
multiples of one unchanged h.

The proof retains both signed seed coordinates at every existing
q in A_n, every independent later kernel, both intervening nonresonant
degree equations and the complete PDE and wall source before its
degree/frequency extraction. It uses only finite absolute-frequency
projections of actual Taylor coefficients in M_h; their meridian
fields are not asserted to satisfy the nonrotating second wall.
No reflected physical field, independently realizable analytic seed,
or convergence of an individual normalized formal column is required.

This is an obstruction to the stated unrestricted common-trace-space
short-arc consumer, not to every possible relation retaining correlated
physical state. It proves neither K=0 nor K nonzero, no canonical
column divergence, and no original-plane-wave contradiction or general
N/X/CB/SC uniqueness theorem. For any other proposed physical consumer
the original source remains the complete identity, on an enclosing
sphere of radius R_ext about o,

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc,                    (7)

where Lambda_out is the exterior outgoing Helmholtz Dirichlet-to-Neumann
map on that sphere. Here U=p_inc+s is the actual total field outside
both obstacles, so (7) retains the whole outgoing response s. Axial
incidence d_inc parallel to a_axis is included: no nonaxial assumption,
zero rotational mean, or source separation is supplied by (5).

Native predecessors used: c3b12ad171482057, 652aba28e912217b,
acf7acdfa8c9fb8b. The external boundary input is the precise
homogeneous Dirichlet specialization of Costabel--Dauge--Nicaise,
2010, Theorem 2.7.1(i), stated and checked in the proof.
. Proof:
# Proof of actual analytic entrance and the single-field short-arc obstruction

This is one self-contained proof with native predecessors
c3b12ad171482057, 652aba28e912217b and acf7acdfa8c9fb8b. Its only
external regularity input is CDN2010, specified completely in section 2.
All edge, arithmetic, coefficient-span and concentration calculations below
are internal steps of this integrated argument. Notation in this proof
uses a_axis for the unit axial vector, a=a_1 for the scalar first-wall
coefficient, and Rop for the integration operator; these are distinct
from the circle radius R. The incident direction is d_inc; a subscript d
on V or H always denotes transverse degree.

## 1. Fixed physical and analytic scope

Fix the original k>0 and d_inc in S^2 and p_inc(x)=exp(ik d_inc.x), with coefficient one.
If this local model occurs at a physical matching pair, retain both original
obstacles, their complete own connected exteriors G_j, the actual fields
U_j=p_inc+s_j, every original wall and the outgoing condition on s_j only.
Equality of the complete far fields supplies equality of the actual fields
on the unbounded common component E;
the entire designated local common sector must belong to E. No other wall may
enter the small collar. No equality is asserted on a hidden component.

For completeness, the common-field implication uses no extra measurements.
Outside a sphere containing both obstacles put w_sc=s_1-s_2. It is outgoing
and, since its full far field is zero, w_sc=O(varrho^(-2)). For every
spherical harmonic Y_(ell,m), its radial coefficient
a_(ell,m)(varrho)=integral_(S^2)w_sc(o+varrho omega)
conjugate(Y_(ell,m)(omega))domega solves

    a''+2a'/varrho+[k^2-ell(ell+1)/varrho^2]a=0.

The outgoing condition selects a constant multiple of h_ell^(1)(k varrho),
where the spherical outgoing Hankel solution has asymptotic
(-i)^(ell+1)exp(ik varrho)/(k varrho)+O(varrho^(-2)); this follows also
by substituting exp(ik varrho)/varrho times a degree-ell polynomial in
1/varrho into this scalar ODE. The incoming solution violates the
Sommerfeld condition unless its coefficient is zero. The O(varrho^(-2))
bound forces the remaining outgoing coefficient to vanish for every
(ell,m). Completeness of spherical harmonics gives w_sc=0 outside the
sphere. Real-analytic continuation for the homogeneous Helmholtz equation
then gives w_sc=0 on connected E. The interior analytic estimate needed
for this continuation is the empty-boundary localization of (2.1) below.

The circle chart is

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis,
    kappa=1/R, z=X+iY, w=X-iY.

The two exact local sheets, with their actual one-sided fluid/material germs,
are t v_i+f_i(theta,t) w_i, where v_1=(1,0), v_2=(cos alpha,sin alpha),
w_i is v_i rotated by pi/2, alpha is pi/3 or 2pi/3, and

    f_1=a_1 t^4,
    f_2=a_2 t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta), epsilon != 0, r a positive integer.

Put eta=cos(3alpha), zeta=sin(alpha), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0, and mu(x)=sqrt(1/4+b(x+1)(x+2)).
Fix an existing n in 3N with mu(n) a positive integer and a delta>0 such
that mu'(x)>=r/3+delta for all x>=n. The exact domain below requires all
transverse coefficients below n to be zero. This requirement is not obtained
by throwing away a lower part of a physical field. A physical field enters
this particular domain only if its actual jet satisfies it. One may choose
its actual first degree as n only if that degree meets the printed slope
hypothesis. No new root, geometry, radius, incident wave or independent
physical source is chosen to force those hypotheses.

Write T=R/(2pi Z), use its ordinary Lebesgue L2 norm, and define

    A_n={q in {3,6,9,...}:q>=n and mu(q) is a positive integer},
    H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2, d>=1.

The letter q below is always an EXISTING origin degree in this set, never
a newly chosen physical parameter or source. All vector spaces are complex.

The conjugated field V=(1-kappa X)^(1/2)U satisfies

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    L=kappa^2(partial_theta^2+1/4).

This is the original Helmholtz equation in the chart, with an invertible
theta-independent multiplier. All coefficients and both entire walls remain.

## 2. The boundary entrance and its audited external input

The actual walls printed in section1 are real analytic, unlike the arbitrary
smooth walls of the main problem. Consequently an analytic elliptic Dirichlet
boundary regularity theorem is applicable locally to each U_j at its OWN
wall. Interior fluid analyticity alone is not this argument.

The primary carrying external source, with citation key CDN2010, is
Martin Costabel, Monique Dauge and Serge Nicaise,
*Corner Singularities and Analytic Regularity for Linear Elliptic Systems,
Part I: Smooth domains*, February2010, HAL hal-00453934, Theorem2.7.1(i),
including its complete proof and the local nested-estimate proof in §2.6.
Primary PDF: https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
The exact specialization used is this: let an analytic second-order elliptic
operator with Dirichlet trace act on a domain having an analytic boundary
portion Gamma. On bounded nested local domains Omega_i=U_i intersect Omega,
with closure(U_1) compactly contained in U_2 and their actual boundary
portion contained in Gamma, any H2 solution of Lu=0 with zero trace on
Gamma satisfies, for every integer s>=2,

    |u|_(H^s(Omega_1)) <= s! A^(s+1) ||u||_(H^1(Omega_2)).       (2.1)

A depends on the fixed operator and nested domains, not on u or s. The
source's analytic class, defined in §1.1.b through factorial Sobolev bounds,
gives analytic continuation across that boundary portion. Its general
theorem also permits analytic interior and boundary forcing; only the
homogeneous Dirichlet specialization just stated is used here.

For the current scalar operator -Delta-k^2 (or its two real components),
the principal symbol is |xi|^2, respectively |xi|^2 times the identity.
In orthonormal tangent and inward normal coordinates at the boundary point,
its decaying principal normal mode is C exp(-|xi'|t); Dirichlet trace
takes it bijectively to C and hence covers the operator in
Definition2.2.31. Dirichlet trace is an admissible boundary operator in
Notation2.2.20, with the order-zero projector equal to the identity and
no order-one boundary component. The
analytic flattening and its inverse preserve these properties. Thus every
hypothesis of (2.1) holds in the actual own-fluid collar; artificial boundary
pieces need carry no boundary condition. The standard actual smooth
sound-soft solution is in H2 there. This also shows that the extension
radius can be fixed by the local geometry and operator; the field enters
only its norm constant. No uniform radius for arbitrary unbounded formal
seed arrays follows.

Here is the rest of the entrance argument using (2.1).
At every point of the circle each U_j has an analytic extension to a real
neighborhood. The Helmholtz equation continues there because its analytic
left side vanishes in the original own-fluid open subset. The two extensions
agree on the true common-sector open subset, so their analytic germs agree.
Each extension therefore has both exact zero wall traces locally. Extensions
at neighboring circle points glue: they agree on their common own-fluid
open sets, then on the connected overlap after shrinking the charts. A finite
cover of the compact circle gives a single real-analytic germ along the whole
circle. Complexifying and shrinking gives a positive angular strip and a
positive polydisc in independent z,w on which V is holomorphic.

Cauchy estimates on a strictly smaller strip/polydisc give an absolutely
summable Taylor/Fourier norm. The actual Taylor coefficients satisfy the full
PDE/wall recurrence. Fact c3b12ad171482057 therefore gives the band
|ell|<=mu(p) in degree p, provided the actual h_<n=0 condition above holds.
No individual formal canonical column was declared convergent, subtracted as
an analytic field or independently realized. The analytic extension used in
this argument is a mathematical germ; it is not a physical value in material.

The physical entrance uses this actual common restriction on E, not
equality on any hidden component. Its germ is nonzero. Otherwise
U_1 is zero on a nonempty own-fluid open set and hence on the connected
G_1 by real-analytic continuation for Helmholtz. This would give
s_1=-p_inc on G_1, incompatible with the outgoing far-field decay
s_1=O(|x|^(-1)) and |p_inc(x)|=1 for real x. Interior analyticity follows
from the same estimate (2.1) localized in G_1 with empty actual boundary
portion; its boundary assumptions are then vacuous. It is not being
substituted for the own-wall entrance estimate.

## 3. Exact analytic domain, full S, and restored physical trace

Use fact 652aba28e912217b. Write a=a_1 and define

    Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups)).

The complete coefficient functions are

    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2),
    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t),
    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j[h(theta,xi)-h(theta,ups)].

The exact second wall is

    xi_2=Psi_+(exp(i alpha)(t+i a_2 t^4+i g t^5)),
    ups_2=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g t^5)),
    beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall),
    Eop=I-Cwall-Jwall.

Every angular derivative acts BEFORE evaluation. In particular Jwall retains
the derivatives of the full input and all cosine convolutions. The convenient
equivalent residual is Bwall h=(S h)(theta,xi_2,ups_2): Eop h=0 iff
Bwall h=0, via analytic invertible reparametrization of this same wall.

For positive R_0,tau set

    X_(R_0,tau)={h=sum_(p>=n,ell) h_(p,ell) xi^p exp(i ell theta):
      h_(p,ell)=0 for |ell|>mu(p),
      sum |h_(p,ell)| R_0^p exp(tau|ell|)<infinity}.

This is a closed subspace of the weighted coefficient l1 space. Choose rho>0
with 3rho<=R_0 and the smallness conditions of fact 652aba28e912217b. In its notation
these constants are

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),

with kappa(4rho+|a|(4rho)^4)<1, Sigma_rho<tau and
tau'=tau-Sigma_rho>0. Choose s>0 satisfying

    |a|rho^3<1/4,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.

Then Bwall maps X_(R_0,tau) boundedly into Y_(s,tau'), the FULL
Taylor/Fourier l1 residual space in t, with norm sum |b_(d,ell)|s^d
exp(tau'|ell|), and operator norm at most C_rho. No degree
character, bottom equation, later delay or Fourier component is projected
out of Y. Define the exact closed analytic kernel

    K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')).

It consists exactly of the first-axis data in this space whose complete S
reconstruction has both zero walls and the full PDE on smaller domains.
Conversely every analytic two-wall germ belongs to some such kernel after
fixed losses, if its actual lower-degree and slope conditions hold. The
germ statement is the union over positive choices of radii and strips; it
does NOT assign all germs one unproved common convergence radius.

Here is the bandwidth check for this converse. By the complete formal
classification in c3b12ad171482057, equivalently the bandwidth assertion
and analytic pure-data interface in acf7acdfa8c9fb8b, every original
degree-p coefficient has |ell|<=mu(p). Composition by Phi_+,Phi_-
raises degrees and changes no angular frequency. Thus degree d on the
first axis receives only degrees p<=d, so monotonicity of mu gives
|ell|<=mu(d). It preserves actual vanishing below n. Cauchy estimates
on smaller domains give a finite first-axis coefficient norm. Choosing
rho sufficiently small then makes Sigma_rho<tau and all printed
smallness conditions hold, after which a positive s exists. Uniqueness
of the full first-wall reconstruction in 652aba28e912217b identifies
this reconstructed field with the given actual germ.

The physical-coordinate formula, for z=X+iY,w=X-iY, is

    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                  (S h)(theta,Psi_+(z),Psi_-(w)).                 (3.1)

The theta in (3.1) is the original physical angular variable. No angular
coordinate change is used in this proof.

Choose a nonempty meridian open set V_0 inside the reconstruction domain
whose full theta product is actual common fluid, using the fixed exposed
sector and no-other-wall hypotheses. The trace is T_B h=U_h(.,B), B=(X,Y)
in V_0. All h in the chosen K are locally analytic Helmholtz solutions;
only the h supplied by section2 is claimed to be the original physical field.
The entire actual field is used, including every independent later formal
kernel coefficient and both signs. Formal Schur inverses need not be bounded
on X, and their boundedness is not used to define K.

No physical source has been removed by this definition. The present proof
uses the whole original PDE and wall recurrence, printed in section 7,
before excluding any term by degree and frequency. The input is the actual
whole homogeneous two-wall solution; no inherited lower coefficient is
reset. No character Schur inverse, right-row reduction or logarithmic change
is used. Both nonresonant characters appear explicitly in (7.1)-(7.2).

## 4. The span of physical traces retains all actual coefficient functions

For this fixed domain put

    M=closure_span^(L2(T)){T_B h:B in V_0,h in K_(R_0,tau)}.

This definition proves no observability property. It does, however, allow
one to test actual coefficient functions without independently realizing a
formal seed. If psi in M-perp, then

    (X,Y) -> integral_T U_h(theta,X,Y) conjugate(psi(theta)) dtheta

is real analytic on the connected small meridian neighborhood: joint
holomorphy and a uniform smaller strip justify the integral and all local
power series. It vanishes on V_0 and therefore throughout that neighborhood.
Every transverse Taylor coefficient of U_h is thus in M. The converse follows
by norm convergence of the Taylor series at every B in the smaller domain.

The same closed coefficient span results if U_h is replaced by V_h or W_h.
Multiplication by (1-kappa X)^(+/-1/2) and the two inverse transverse
substitutions are theta-independent, invertible and triangular in degree.
At each degree their coefficient maps are finite scalar linear combinations.
Thus every coefficient function of V_h and W_h belongs to M. This argument
uses the existing actual h, not analytic convergence of its formal seed
decomposition.

The same argument works with any ONE fixed h: if
M_h=closure_span{T_B h:B in V_0}, then M_h contains every transverse
coefficient of that field U_h and V_h. It uses no reflected field or
independent variation of a seed. We will prove the stronger failure of
the restriction lower bound already on M_h for every nonzero h.

## 5. An unavoidable actual sideband outside the old sparse resonance set

Let h be ANY nonzero element of the exact analytic kernel, and let q>=n be
the first nonzero degree of V_h. Fact c3b12ad171482057 gives q in A_n and

    V_q=F(theta) H_q(X,Y),
    F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(q),
    H_j=(z^j-w^j)/(2i),

where at least one c_sigma is nonzero. All degrees below q vanish. From
the same complete recurrence, V_(q+1)=0 and V_(q+2) has only the carrier
frequencies +/-m. The coefficients of the PDE are theta-independent.

For nu=sigma(m+r) with c_sigma !=0, inspect the coefficient at degree q+4.
The PDE right side there uses only degrees at most q+2, so its nu component
is zero. On wall1 the nu coefficient is zero: its sole possible leading
displacement cost is3, and V_(q+1)=0. On wall2 the only shifted contribution
at nu is the fifth-wall displacement of V_q:

    [exp(i nu theta)] [t^(q+4)] V_q(t v_2+f_2 w_2)
        =q cos(q alpha) (epsilon/2)c_sigma.

Repeated displacements cost at least6; a quartic displacement of
V_(q+1) vanishes. Neither V_(q+3) nor any later free kernel enters this
degree's PDE or wall source. Hence the exact homogeneous coefficient is

    [exp(i nu theta)] V_(q+4)
      =-q cos(q alpha)/(sin((q+4)alpha))
           (epsilon/2)c_sigma H_(q+4)
      =-q epsilon c_sigma/(2 eta zeta) H_(q+4) !=0.       (5.1)

There is no collision between the two signs in (5.1). Indeed the slope
condition at infinity gives sqrt(b)>=r/3+delta, and
m>=sqrt(b)*sqrt((q+1)(q+2))>r since q>=3. Thus the shifted carriers
sigma(m+r) are distinct from all other one-step shifts and carriers.

In particular the ACTUAL analytic Fourier-mode function at nu is nonzero
on some open part of V_0; otherwise analytic meridian continuation would
make (5.1) zero. The physical multiplier is invertible and theta-independent,
so the same is true for the physical U_h.

Define the old rotation-invariant resonance spectrum, with all positive
multiple-of-three degrees retained, by

    S_b={ell in Z:ell^2=1/4+b(j+1)(j+2), j in3N}.

Here H_(S_b) denotes the closed complex span in L2(T) of
exp(i ell theta) for ell in S_b.

Strict slope gives mu(q)<m+r<mu(q+3). There is no admissible multiple-of-
three degree between q and q+3. Monotonicity therefore gives nu notin S_b.
Consequently any nonzero actual kernel defeats the proposed relation
M subset H_(S_b), not merely a relation asserted for independent formal
columns. This is a limited but actual nonrotation obstruction.

The projected nu-mode is NOT a new two-wall kernel element. Its first degree
is either q+3 or q+4: earlier coefficients have only the carriers. If it is
q+3, its frequency has magnitude strictly below mu(q+3), contradicting the
first-resonance condition required for a nonzero two-wall field at that
degree. If it is q+4, the degree is not divisible by3, contradicting the
leading two-ray wall condition. Fourier projection still solves the PDE
and first wall, but it does not solve the nonrotating second wall.

The corresponding assertion for an absolute-frequency projection retains
both +/-nu and reaches the same conclusion. Membership of this block in
a common trace space does not authorize treating its meridian field as a
solution of the original two-wall boundary problem.

## 6. The required physical consumer and the limit of a single sideband

Equation(5.1) adds one compulsory sideband from the actual lowest degree.
It does not prove an arithmetic progression, arbitrarily long frequency
blocks, positive spectral density, failure of a finite-sum short-arc bound,
or nontriviality of K. In particular a finite enlargement of a sparse
spectrum can still have a short-arc estimate. A later free origin cannot be
set independently in the analytic category without additional proof.

An angular-Laplacian coefficient-span argument can put each absolute-frequency
block into M without putting its reconstructed meridian field into K, as
section5 demonstrates. The first-resonance classification of a two-wall
solution cannot be reapplied to these projected meridian fields. An all-order
actual block statement is needed. Sections7–10 prove such a statement and refute the
required lower bound, with no formal-column realization assumption.

For the intended safe-box consumer one still needs, for every suitable arc I,

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_I ||sum_(j=1)^J T_(B_j)h_j||_(L2(I)),          (6.1)

uniformly in J, all h_j in the exact kernel and all allowed B_j, followed by
analytic-on-I implies globally analytic representative in M. Closedness of
K or of M alone proves neither assertion. An adequate alternative finite
physical-state/DtN consumer has not been produced here.

Even in a setting where (6.1) and analytic recovery hold, a proposed
propagated physical relation must separate
the complete inhomogeneous original Cauchy data. On an enclosing sphere

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc.

Here R_ext is the radius of a sphere centered at o enclosing both obstacles,
and Lambda_out is its exterior outgoing Helmholtz Dirichlet-to-Neumann
map. This identity follows from U=p_inc+s and
partial_(R_ext)s=Lambda_out(s|sphere); the total field U is not assumed
outgoing. No response term may be discarded. The identity also holds for
axial incidence d_inc parallel to a_axis. A proper M, or the sideband
calculation alone, supplies no propagated zero rotational mean or other
complete source separation. No uniqueness conclusion is drawn.

## 7. New all-order outer-edge recurrence

This section is an internal calculation in the present integrated proof. Write
gamma=epsilon/2, and write Q=X^2+Y^2 to avoid confusing the transverse
quadratic polynomial with the fixed angular integer r.

Start with the COMPLETE recurrence of c3b12ad171482057. Set V_d=0
for d<n, and define the mixed-monomial inverse on degree-d-2 data by

    I_d(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)].

For d>=n let

    P_d=I_d[-k^2 V_(d-2)
            -sum_(h=0)^(d-n-2)(h+1)kappa^h X^h L V_(d-2-h)],
    b_(i,d)=-[t^d]sum_(e<d)V_e(theta,t v_i+f_i(theta,t)w_i),
    c_d=b_(1,d)-P_d(v_1).

An empty sum is zero. If sin(d alpha)!=0 the entire coefficient is

    V_d=P_d+c_d C_d
          +[b_(2,d)-P_d(v_2)-c_d cos(d alpha)]H_d/sin(d alpha).

If d is a positive multiple of three, its entire compatibility is

    b_(2,d)-cos(d alpha)b_(1,d)-P_d(v_2)
                                    +cos(d alpha)P_d(v_1)=0,
    V_d=P_d+c_d C_d+A_d H_d.

The periodic function A_d is fixed by the next resonant compatibility,
with its true periodic kernel retained when present. These finite formulas
keep every previous coefficient, every repeated wall displacement, every
potential coefficient and every angular convolution before the extraction
below. The normalized origin columns are used only as FORMAL coefficient
devices within this exact recurrence.

Fix ANY existing formal origin q in A_n and its positive carrier m=mu(q).
Use the accepted normalized complete formal column of fact c3b12ad171482057, but do
not assume it converges. For j>=0 put

    p_j=q+3j, nu_j=m+jr,
    tau_j=k^2+kappa^2(1/4-nu_j^2),
    t_j=kappa^2(mu(p_j)^2-nu_j^2).

Let u_j be the scalar coefficient of H_(p_j) at angular frequency nu_j
in degree p_j. Thus u_0=1; define u_j=0 for j<0. The cone separation gives
t_j>0 for j>=1. We will derive a recurrence retaining the full PDE and
wall equation, with no analytic inverse or angular zero-mode division.

For compactness write p=p_j. At the outer edge the three degrees have
exactly the following forms:

    [e^(i nu_j theta)] V_p       = u_j H_p,
    [e^(i nu_j theta)] V_(p+1)   = B_j H_(p+1),
    [e^(i nu_j theta)] V_(p+2)   = -tau_j u_j Q H_p/[4(p+1)]
                                  +C_j H_(p+2),                (7.1)

where

    B_j=-eta (p-3) gamma u_(j-1)/zeta,
    C_j=(p-2)(p-6) gamma^2 u_(j-2)/(2 zeta^2).           (7.2)

Proof of completeness of this extraction: the frequency bound in fact c3b12ad171482057
at degree d is at most m+r floor((d-q)/3). At resonant degree p all
nonharmonic and first-wall cosine terms come from lower degrees and have
offset at most j-1; this is also explicitly proved in that fact, proof§3.
Therefore only the harmonic amplitude can occur at this edge. At degree
p+1 its PDE source uses degrees <=p-1, all having offset <=j-1. Its first
wall source is zero at this edge. The second-wall source is the one
quintic displacement of u_(j-1)H_(p-3). Using

    cos((p-3)alpha)=eta cos(p alpha),
    sin((p+1)alpha)=zeta cos(p alpha)

gives the first formula in (7.2). No theta-independent quartic displacement
can reach offset j at this degree.

At degree p+2 the only PDE source at this frequency is -tau_j u_j H_p.
The displayed mixed particular solution has zero values on both tangent
rays. A quintic displacement of B_(j-1)H_(p-2) supplies the wall source.
Two quintic displacements of u_(j-2)H_(p-6) have coefficient zero because
the second normal derivative of H_(p-6) on the second ray is
-(p-6)(p-7)sin((p-6)alpha)=0. There are no other possible edge terms.
The identities cos(2alpha)=-1/2, sin(2alpha)=-eta zeta give
C_j=-eta(p-2)gamma B_(j-1)/(2zeta), which is (7.2).

Now impose the FULL degree-p+3 second-wall compatibility. Set
sigma_p=cos(p alpha). The PDE particular solution at frequency nu_j is

    -tau_j B_j Q H_(p+1)/[4(p+2)]
    -kappa L_j u_j {Q H_(p+1)/[4(p+2)]
                    +Q^2 H_(p-1)/[8(p+1)]},
    L_j=kappa^2(1/4-nu_j^2).

The first-wall cosine amplitude is -a_1 p u_j. Together with the single
quartic contribution a_2 p sigma_p u_j on wall2, the terms involving u_j
sum to -K_p t_j u_j, where

    K_p=sigma_p kappa zeta p/[8(p+1)(p+2)].

All remaining linear-in-gamma terms, including the k^2 potential and the
angular derivative at the previous frequency, sum to

    eta sigma_p gamma(p-3)/4
      {tau_j/(p+2)-tau_(j-1)/(p-2)} u_(j-1).            (7.3)

For clarity, the three cubic-in-gamma wall contributions before cancellation
are exactly

    -eta sigma_p gamma^3
       (p-1)(p-5)(p-9)/(4 zeta^2) u_(j-3),
    +eta sigma_p gamma^3
       (p-5)(p-6)(p-9)/2 u_(j-3),
    -eta sigma_p gamma^3
       (p-9)(p-10)(p-11)/6 u_(j-3).                    (7.4)

They arise, respectively, from one quintic displacement of the harmonic
C_(j-1) term, two quintic displacements of B_(j-2), and three quintic
displacements of u_(j-3). The first normal derivative of Q vanishes on
a ray, so the mixed previous particular solution is already exactly in
(7.3). Since zeta^2=3/4, the bracket after factoring
eta sigma_p gamma^3(p-9)u_(j-3) in (7.4) is

    -(p-1)(p-5)/3+(p-5)(p-6)/2-(p-10)(p-11)/6=-5.     (7.5)

This finite polynomial identity is the crucial signed cancellation. It
leaves a NONZERO coefficient; it is not an unsigned path estimate.

To check that no wall words are absent, start at degree p_i+s, with
s in {0,1,2}, and offset i-h from the carrier, where h>=0 is an integer.
Use A quintic and B quartic displacements. If v of the A cosine factors
choose their negative frequency, the final offset condition is
i-h+A-2v=j. The degree condition is 3i+s+4A+3B=3j+3. Eliminating i gives

    3h+6v+s+A+3B=3.                                  (7.7)

For an actual displaced source A+B>=1, this forces h=v=0. Its possibilities
are (s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0). These are precisely the
quartic term, (7.3), and (7.4). If A=B=0, one is evaluating the current
degree on the tangent ray, already retained in its full PDE particular
solution and harmonic terms. In particular its unknown H_(p+3) coefficient
at this frequency is retained but has zero value on BOTH tangent rays;
it cannot change this compatibility. Thus no interior cone contribution supplies
a missing displaced source. Replacing the right side of (7.7) by1 or2
also verifies the exhaustive source lists for (7.1)–(7.2). In the PDE only its constant potential at
degree p+1 and first curvature coefficient at degree p can reach this
edge. All higher exact potential coefficients fall strictly inside it.

Dividing the entire compatibility by K_p gives the exact recurrence

    t_j u_j = F_j u_(j-1)+G_j u_(j-3), j>=1,           (7.6)

    F_j=2 eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
          *{(p-2)tau_j-(p+2)tau_(j-1)},
    G_j=-40 eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p).

For j=1,2 the last term is absent under the zero-negative-index convention.
For j>=3, p-9=q+3(j-3)>0, so G_j !=0. The precise F_j may vanish and
its sign may change; no positivity of F_j or u_j is assumed.

There cannot be three consecutive zeros in (u_j)_(j>=0). If u_s=u_(s+1)
=u_(s+2)=0 for s>=1, use (7.6) at s+2>=3 to get u_(s-1)=0. Repeat
backward, contradicting u_0=1. A block starting at0 already contradicts
u_0=1. Thus among 0,...,J at least floor((J+1)/3) coefficients are nonzero.

## 8. Transfer of arbitrarily long edge packets to one ACTUAL convergent field

This is where actual and formal quantifiers must be kept distinct. Fix ANY
ONE nonzero h in K, with its ACTUAL complete seed coefficients c_(q,+),c_(q,-).
Call q occupied when this pair is nonzero. No symmetry of h is assumed and
neither signed coefficient is discarded. Since the PDE and both exact walls
are even in theta, reflection of the normalized positive FORMAL column is
the negative formal column by the cone uniqueness in fact c3b12ad171482057. Thus its
negative outer edge has the same scalar u_j in (7.6). This identifies formal
coefficients; it does not replace the physical field by a reflection.

If only finitely many q are occupied, choose the largest such q. For every
j>=0, at d=q+3j the positive edge frequency nu_j=mu(q)+jr receives no
contribution from any lower origin p<q. Indeed its entire cone obeys

    |ell|<=mu(p)+r(d-p)/3
          <mu(q)+r(d-q)/3=nu_j.                       (8.1)

The negative seed at the same q cannot reach the positive edge; the positive
seed cannot reach the negative edge. There are no nonzero higher seeds.
Consequently the ACTUAL degree-d absolute-frequency projection is exactly

    [V_d]_(|ell|=nu_j)=u_j H_d
       {c_(q,+)exp(i nu_j theta)+c_(q,-)exp(-i nu_j theta)}.     (8.3)

This is finite coefficient extraction in an already convergent field. No
convergence of a single normalized column was used.

If infinitely many q are occupied, the fixed admissible origin set A_n has
arbitrarily long gaps after every sufficiently large element. Here is a
complete arithmetic proof of the needed property. Write beta=sqrt(b).
The equality defining an admissible integer m has expansion

    m=beta(q+3/2)+O(1/q).

If beta is irrational and two admissible degrees arbitrarily far out have
bounded positive difference, pass to a subsequence with this integer
difference h fixed. The integer differences of their m-values are bounded
and have a fixed subsequence, while their limit is beta h, irrational.
This is impossible. If beta=s/t is rational in lowest positive terms, then

    (2tm-s(2q+3))(2tm+s(2q+3))=t^2-s^2.

For s!=t there are only finitely many integer factor pairs; for s=t=1,
2m=2q+3 is impossible. Thus an infinite A_n has gaps tending to infinity.

Given J, choose an occupied actual q so far out that no admissible origin
lies in (q,q+3J]. For 0<=j<=J no higher seed has yet entered, and (8.1)
again excludes EVERY lower seed, including every lower negative seed.
Hence the same actual-coefficient identity (8.3) holds on this whole packet.
The actual h is unchanged as J varies. It can contain arbitrarily many
later kernels and all of them remain present; their delayed entry, not
their removal, justifies the extraction.

In both cases, arbitrarily long packets of actual coefficient functions
contain at least floor((J+1)/3) nonzero frequencies from

    {m,m+r,...,m+Jr}.                                  (8.2)

The starting m may depend on J, which will not affect the recovery test.

## 9. Spectral projection of these actual COEFFICIENTS belongs to M

This argument is specific to the analytic kernel and finite Fourier
polynomial coefficients; it does not assume an invariant domain for an
unbounded angular operator. The needed finite-power statement is proved here.

By section4 every coefficient of V_d for our fixed h belongs to M_h. The original PDE
in homogeneous degrees says

    L V_d=-Delta_perp V_(d+2)-k^2 V_d
          -sum_(a=1)^d (a+1)kappa^a X^a L V_(d-a).      (9.1)

Induction on d proves that the coefficients of L V_d lie in M_h: the
first two terms in (9.1) use coefficient functions of V, and every term
in the sum has a smaller degree for its L factor. All degrees below n
vanish. For the next induction, suppose every coefficient of L^(j-1)V_d
is in M_h for ALL d. Apply L^(j-1) to (9.1), then induct on d. The
first two terms now use the known power j-1, including degree d+2;
the finite sum uses power j only at smaller degrees. This proves every
coefficient of L^j V_d is in M_h. Only finite sums and scalar linear
combinations are used. The theta-independent exact PDE coefficient is
essential here.

Each coefficient f(theta) of V_d has a finite Fourier support, by fact c3b12ad171482057.
For any absolute frequency nu in that support, polynomial interpolation
at the finitely many distinct eigenvalues kappa^2(1/4-lambda^2) of L on
this support constructs a polynomial P such that P(L)f is precisely its
|nu|-frequency projection. The just-proved finite powers imply P(L)f in M_h.
There is no passage of an unbounded operator through an arbitrary L2 limit.

Apply this to the coefficient of X^(d-1)Y in (8.3), whose coefficient in H_d
is the nonzero integer d. Put C_q=(|c_(q,+)|^2+|c_(q,-)|^2)^(1/2)>0 and define
A_q=c_(q,+)/C_q, B_q=c_(q,-)/C_q. Whenever u_j!=0, it follows that

    A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta) in M_h.         (9.2)

The SAME actual pair (A_q,B_q) applies to the entire packet, and
|A_q|^2+|B_q|^2=1. Division by d u_j C_q is allowed in this complex
linear space. These projected functions are angular members of M_h subset M,
not new solutions of the second-wall problem. The amplitudes are inherited
from the fixed actual field, not independently chosen to achieve a parity.

## 10. A direct failure of the required finite-sum short-arc lower bound

Fix any nonzero h in K as in section8. Let I be ANY angular arc of length

    0<L_I<=1/(100 exp(1) r).                            (10.1)

Write it in a lift as |theta-theta_0|<a, a=L_I/2. For arbitrarily large J,
let S_J subset {0,...,J} be the nonzero indices in the packet from section8,
N=|S_J|>=floor((J+1)/3), and K_J=floor((N-1)/2). Choose complex numbers
c_j, j in S_J, with sum |c_j|^2=1, satisfying

    sum_(j in S_J)c_j (i j r)^ell exp(+i j r theta_0)=0,
    sum_(j in S_J)c_j (i j r)^ell exp(-i j r theta_0)=0,
                       ell=0,...,K_J-1.               (10.2)

There are at most 2K_J<N linear equations, so such a vector exists. Define
P_J(theta)=sum c_j exp(i j r theta). Taylor's integral remainder at the two
centers +/-theta_0, with (10.2), gives for theta in I

    |P_J(theta)|, |P_J(-theta)|
       <=sqrt(N)(rJ a)^K_J/K_J!
       <=sqrt(N)(exp(1) rJ a/K_J)^K_J.                 (10.3)

The derivative estimate used here is simply
|P_J^(K_J)(theta)|<=sum |c_j|(rJ)^K_J<=sqrt(N)(rJ)^K_J
on the real line. The factorial lower bound K!>=(K/exp(1))^K follows by
integrating log x, so no concentration or density theorem is imported.

For J>=14, the integer lower bound on N gives
K_J>=floor((J-2)/6)>=(J-7)/6>=J/12.
By (10.1), exp(1)rJ a/K_J<=12/200<1/2. Let

    f_J(theta)=sum_(j in S_J)c_j
        {A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta)}.

Section9 gives f_J in M_h. The positive frequencies are distinct positive
integers and none equals a negative frequency. Orthogonality and
|A_q|^2+|B_q|^2=1 give ||f_J||_(L2(T))=sqrt(2pi). On I use

    f_J=A_q exp(i m theta)P_J(theta)
                       +B_q exp(-i m theta)P_J(-theta).

Since |A_q|+|B_q|<=sqrt(2), this proves

    ||f_J||_(L2(I))<=sqrt(2 L_I N) 2^(-K_J) ->0.        (10.4)

The moving carrier m has canceled from this upper bound. This is why no
uniform bound on the origin degrees or the packet locations was needed.

Therefore restriction M_h->L2(I), and hence M->L2(I), is NOT bounded below
for every I satisfying (10.1). In particular (6.1) cannot hold for all finite
sums of actual traces. If it held even on the algebraic span of traces of
this ONE h, continuity of both L2 norms would extend it to M_h, contradicting
(10.4). More concretely, approximate each f_J in L2(T) by a finite sum
sum_l z_l T_(B_l)h with error tending to zero. Its full norm stays away
from zero and its I norm tends to zero. For the formulation (6.1), write
this as sum_l T_(B_l)(z_l h); all z_l h belong to the SAME K by linearity.

This yields the following complete CONDITIONAL-ON-NONZERO-K conclusion:
for the exact analytic nonrotation model and strict slope hypotheses, the
common closed span of all physical traces of the full analytic two-wall
kernel cannot provide the uniform finite-sum short-arc recovery (6.1).
If K=0, the common-space route is vacuous and a physical entrance
would itself exclude that exact collar. This proof does not establish K=0
or construct any nonzero physical pair. It instead treats every possible
nonzero actual kernel element and disproves the required lower bound.

The result uses full original coordinates, both signs, all existing origins,
both nonresonant degree roles (the B_j and C_j lines), every later independent
kernel and the whole PDE/wall source before the justified edge extraction.
It does not conclude canonical column divergence, nor any general uniqueness
theorem. It gives no permission to discard the original outgoing response.

## 11. Exact conclusion, remaining decision and whole review scope

For clarity the quantified conclusion proved internally above is: for every
fixed exact model satisfying section1, every admissible fixed analytic domain
of section3 and every nonempty full-circle fluid meridian open set V_0 as
specified there, if K_(R_0,tau) contains a nonzero element, then for every
angular arc I with 0<|I|<=1/(100 exp(1)r) and every C<infinity, some finite
sum F=sum_(j=1)^J T_(B_j)h_j, with B_j in V_0 and h_j in that SAME K, obeys

    ||F||_(L2(T)) > C ||F||_(L2(I)).

More strongly, for ANY ONE fixed nonzero h in K the violating finite sum
can be chosen in span{T_B h:B in V_0}; in the displayed formulation all
h_j are scalar multiples of that fixed h. No reflected or parity-projected
physical field is required. Higher origin degrees selected
in the infinite-support case are its existing coefficients. Analyticity
is used to transfer actual Taylor coefficients into the closed trace span;
it is never concluded from the formal seed representation. The finite sums
approximating f_J may have poorly conditioned coefficients, which is allowed
because the proposed bound must be uniform over ALL finite sums. No bound
on those coefficients or on their number is assumed by the consumer.

Thus the proposed route "a nonzero full analytic kernel, then a common M
with all short-arc lower bounds, then propagation using those bounds" is blocked
under this exact cosine/slope model.
The conditional analytic-recovery theorem does not repair a lower bound
that fails. The original source-separation question remains necessary for
any other route. In particular a relation retaining additional correlated
physical state might evade this particular common-space obstruction; none
has been established in this probe. Nor has triviality of K been proved.

The only native premises of this proof are c3b12ad171482057,
652aba28e912217b and acf7acdfa8c9fb8b. The complete wall-source
recurrence, actual coefficient extraction and physical reconstruction
above retain the original state directly; no optional primed-coordinate
or transformed-forcing premise is needed. CDN2010 supplies precisely the
own-wall analytic entrance stated in section2. All other new steps are
proved internally. This concludes the theorem at its stated local scope.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts and boundary regularity theorem, and write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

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

exec
/bin/bash -lc 'cat ../fact_graph/facts/c3b12ad171482057.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof
# Complete formal construction and its growth estimate

## 1. Canonical transverse inversion and both wall equations

Use the notation of the statement. In independent complex polynomial
variables z=X+iY,w=X-iY, Delta_perp=4 partial_z partial_w. For a
homogeneous polynomial of degree d-2 define

  I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].                 (P1)

Then Delta_perp I_d is the identity, and I_d has no pure z^d or w^d
monomials. All homogeneous solutions of the prescribed Laplacian differ
from I_d of the right-hand side by u C_d+v H_d. This follows by applying
partial_z partial_w to the monomial expansion: its kernel consists of
the two pure monomials. This also fixes a convention for every free
harmonic amplitude.

We use the exact recurrence (9)--(11) of fact 9186596065d1c965:

  P_d=I_d[-k^2 V_{d-2}
        -sum_{h=0}^{d-n-2}(h+1)kappa^h X^h L V_{d-2-h}],    (P2)
  b_{i,d}=-[t^d]sum_{q<d}V_q(theta,t v_i+f_i(theta,t)w_i).  (P3)

Set c=b_{1,d}-P_d(v_1). If sin(d alpha)!=0, then

  V_d=P_d+c C_d+
      [b_{2,d}-P_d(v_2)-c cos(d alpha)]H_d/sin(d alpha).    (P4)

The absolute value of the sine is zeta at every such degree. If d is
a positive multiple of three, define W_d=P_d+c C_d. The compatibility
condition is

  R_d=b_{2,d}-cos(d alpha)b_{1,d}
       -P_d(v_2)+cos(d alpha)P_d(v_1)=0.                  (P5)

When it holds, V_d=W_d+A_d H_d, where A_d is an as yet undetermined
smooth periodic function. No kernel has been divided in (P4) or (P5).

## 2. The complete triangular block

Set V_d=0 for d<n and V_n=e^(im theta)H_n. The accepted recurrence
gives V_{n+1}=0, V_{n+2}=-(k^2+L)e^(im theta)(X^2+Y^2)H_n/[4(n+1)].
At degree n+3, (P5) is zero precisely because m^2=mu(n)^2.

Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
and compatibility at degree l has already been satisfied by the preceding
block. Calculate W_l by (P2)--(P5) and leave V_l=W_l+A_l H_l.
The coefficient V_{l+1} is independent of A_l: its PDE uses degrees
at most l-1, and every nonconstant wall substitution costs at least
three degrees. Calculate it by (P4). The coefficient V_{l+2} can be
calculated after A_l is fixed. Its variation is

  delta V_{l+2}=-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)].        (P6)

Indeed its changed wall values are zero, and this particular polynomial
also has zero values on both rays. Degree l+3 compatibility uses degrees
at most l+1 in the PDE and at most l in the wall values. Consequently
neither V_{l+2} nor any later free coefficient enters it.

Let sigma_l=cos(l alpha). Vary A_l alone, keeping lower coefficients
fixed. At degree l+3 the changed PDE right-hand side is
-2 kappa X(L A_l)H_l. Its canonical inverse is

  -kappa(L A_l)[(X^2+Y^2)H_{l+1}/(4(l+2))
            +(X^2+Y^2)^2 H_{l-1}/(8(l+1))].              (P7)

To verify (P7), use 2XH_l=H_{l+1}+(X^2+Y^2)H_{l-1} and
Delta_perp((X^2+Y^2)^a H_q)=4a(q+a)(X^2+Y^2)^(a-1)H_q.
At v_1 it is zero and at v_2 it is
-kappa sigma_l zeta l (L A_l)/[8(l+1)(l+2)]. The required wall
values vary by -l a_1 A_l and -l sigma_l a_2 A_l. Thus (P5) at l+3
changes by

  K_l T_l A_l,
  K_l=sigma_l kappa zeta l/[8(l+1)(l+2)].                (P8)

The fifth-wall term acts on V_l first at l+4. All higher powers of the
wall displacements cost still more. Let R_l^0 be the complete residual
(P5) at degree l+3 with A_l=0. Then its exact equation is

  K_l T_l A_l=-R_l^0.                                  (P9)

This defines R_l^0 by finite coefficient extraction and includes every
background, fifth-wall and nonlinear wall-substitution contribution.
It is not a prescribed independent forcing.

After solving (P9), fix V_l, compute V_{l+2}, and compute W_{l+3}.
The compatibility for W_{l+3} is now paid. This advances the induction
by three degrees. The described order verifies all PDE coefficients and
both complete formal wall identities, with no circular dependence.

## 3. Support induction and all actual kernels

Denote E_s={m+q r: |q|<=floor(s/3)}, for s>=0. All transverse inversions,
ray evaluations and theta derivatives preserve theta frequencies.

A contribution to a wall coefficient from V_{n+t} using p>=1 normal
displacements, of which a are fifth-wall factors, has degree
n+t+3p+a and shifts theta frequency by at most ar. Here 0<=a<=p;
on the first wall a=0. The binomial expansion of a homogeneous
polynomial gives exactly these possibilities and finitely many at each
degree, including mixed powers and repeated fifth coefficients.

If the final degree is n+s, the shift count from the leading m is at
most

  floor((s-3p-a)/3)+a=floor((s-a)/3)-p+a<=floor(s/3).      (P10)

At a resonant compatibility degree s=3j+3 it is at most j, because

  j+1-p-ceil(a/3)+a<=j.                                  (P11)

For a=0 this uses p>=1; for a>=1 use p>=a and ceil(a/3)>=1.
The PDE for degree l+3 uses coefficients of degree at most l+1,
which have shift count at most j. For W_l alone the count is at most
j-1, by the same calculation with s=3j. Formula (P4) consequently
also gives the required count for V_{l+1} before A_l has been fixed.
These observations prove inductively that the complete R_l^0 in (P9)
is supported in E_{3j}.

By integration of the derivative hypothesis,

  mu(l)>=m+rj+3delta j.

Every ell in E_{3j} satisfies |ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)
    >=3kappa^2 delta j mu(l)>0.                          (P12)

Define A_l at each ell in E_{3j} by (P9) and set all its other Fourier
coefficients to zero. If mu(l) is an integer, both of the actual periodic
zero modes +/-mu(l) lie outside E_{3j}. The residual there is zero by
(P10)--(P11), before either free amplitude is set to zero. Thus (P9)
is solved at every Fourier frequency. This proves existence.

For uniqueness within the cone, the first degree at which two normalized
solutions differ is harmonic and has degree l in 3N. It has form A_l H_l;
the lower coefficients of the difference are zero. Its next resonant
compatibility is T_l A_l=0 by (P8). Its support is in E_{l-n}, on
which (P12) is nonzero. Therefore A_l=0, a contradiction. Real coefficients
in all equations prove the assertion about complex conjugation.

## 4. A simultaneous coefficient majorant

Write u_d=||V_d||_{tau,m}. Evaluation on either unit ray and multiplication
by X have norm at most one in this norm. From (P1),

  ||I_d F||_{tau,m} <= ||F||_{tau,m}/[4(d-1)],            (P13)

since (a+1)(c+1)>=a+c+1=d-1. For coefficients already inside the cone,

  ||L V_q||_{tau,m}<=M_q u_q,
  M_q=kappa^2[(m+r floor((q-n)/3))^2+1/4].               (P14)

The centered Fourier weights obey convolution estimates: multiplication
by a periodic scalar g costs its uncentered weighted Fourier l1 norm.
In particular cos(r theta) costs exp(tau r).

Put A=max(|a_1|,|a_2|), E=|epsilon|exp(tau r),
chi(t)=A t^3+E t^4. For any nonnegative coefficient list u, define

  p_d[u]=[k^2 u_{d-2}
       +sum_{h=0}^{d-n-2}(h+1)kappa^h M_{d-2-h}u_{d-2-h}]
       /[4(d-1)],                                      (P15)
  b_d[u]=sum_{q=n}^{d-3}u_q sum_{p=1}^{q}
                  binom(q,p)[t^(d-q)]chi(t)^p.           (P16)

Terms with an index below n are zero. Then ||P_d||<=p_d[u] and
both required wall norms are <=b_d[u]. To see (P16), write each monomial
on a displaced ray as e^(i(a-c)phi)t^q(1+i f/t)^a(1-i f/t)^c.
The sum of absolute coefficients with p factors f/t is at most
sum_{h=0}^p binom(a,h)binom(c,p-h)=binom(q,p). This proves the bound
for all nonlinear substitutions, with no omitted derivatives of the
wall function. Tangential derivatives of its coefficient products are
already accounted for by (P14) at subsequent PDE steps.

There is a constant C_alpha such that the norm of (P4), or the norm of
W_d at a compatible resonant degree, is at most

  C_alpha(p_d[u]+b_d[u]).                               (P17)

For example C_alpha=4+4/zeta suffices by the explicit formula (P4).
At l=n+3j form the list u^0 using the already known coefficients,
u_l^0=||W_l||, u_{l+1}^0=||V_{l+1}||. The exact residual bound and
(P12) give

  ||A_l|| <= B_*/j (p_{l+3}[u^0]+b_{l+3}[u^0]),         (P18)

where B_* depends only on kappa,zeta,b,delta. In fact one can use
B_*=16/(kappa^3 zeta delta sqrt(b)): (P5) costs at most twice the
sum, |K_l|^-1=8(l+1)(l+2)/(kappa zeta l), and
mu(l)>=sqrt(b)(l+1). Equations (P15)--(P18) control all four operations
in one triangular positive majorant.

## 5. Closing a factorial bound

We give the coefficient estimate without replacing (P18) by a generic
spectral-gap slogan. Constants in this paragraph may increase, but depend
only on the fixed data and tau, not on n,s, or the large parameter B.
Put N=n+1. Since m=mu(n)<=C N and M_q<=C(q+1)^2, (P15) implies

  p_{n+s}[u] <= C N(s+1) sum_{h=2}^s C_0^h u_{n+s-h}.    (P19)

Here C_0>=1 absorbs kappa^(h-2)(h-1); the k^2 term is also included.
The estimate (n+s+1)^2/(n+s-1)<=C N(s+1) proves the claim.
Each wall summand in (P16) is bounded by

  u_{n+s-h} [N(s-h+1)]^p binom(p,a) A^(p-a)E^a/p!,
  h=3p+a, 0<=a<=p.                                    (P20)

We use n+s-h<=N(s-h+1). All summands for which s-h<0 are absent.

Suppose inductively that u_{n+t}<=B^t t! for the already fixed t<s.
Take B>=C N^2 with a sufficiently large constant C. For any h>=p and
t>=0,

  (t+1)^p t! <= (t+h)!.                                 (P21)

This follows by keeping the first p factors in the product
(t+h)!/t!, each of which is at least t+1. If at least one further
factor is available it gives the corresponding additional denominator.
Combining (P19)--(P21), summing the geometric h-series in (P19), and
summing the wall series by

  sum_{p>=1} [N(A+E)/B^3]^p/p!
           =exp(N(A+E)/B^3)-1,                          (P22)

gives p_{n+s}[u]/(B^s s!)<=C N/B^2 for s>=2 and
b_{n+s}[u]/(B^s s!)<=C N/B^3 once B>=2C_0 and
B^3>=N(A+E). The first estimate uses
(s+1)(s-h)!/s!<=3/2 for h>=2 and s>=h. Thus ordinary
nonresonant steps are bounded by B^s s! once C is enlarged.
Formula (P22) is an upper bound since the additional a powers of
B^-1 are at most one. Retaining spare factorial factors gives the
following sharper bounds
at a resonant step s=3j>=3:

  ||W_{n+s}|| <= C N B^(s-2)(s-1)!,
  ||V_{n+s+1}|| <= C N B^(s-1)s!.                        (P23)

For the second line every input has excess degree <=s-1; its h=2
PDE term is at most C N(s+2)B^(s-1)(s-1)!, which is <=3 C N
B^(s-1)s!. Every other PDE term has an additional factor C_0/B.
The first wall displacement there has h>=3, hence has at least one
additional factorial factor compared with this h=2 term. For the
first line use (s+1)(s-2)!<=2(s-1)! for s>=3. For completeness,
divide a wall summand in (P20) by N B^(s-2)(s-1)! and put t=s-h.
Since h-1>=p, (P21) bounds the factorial ratio by one. Summing leaves
at most

  (B^2/N)[exp(N(A+E)/B^3)-1]<=C/B.

The same displayed inequality with s replaced by s+1 bounds the wall
sum for the second line of (P23); its inputs have index at most s-2.
This proves (P23) for every displacement multiplicity.

Insert (P23) into the residual at excess degree s+3 with A_{n+s}=0.
For its PDE part, separate h=2, h=3, and h>=4 in (P19). The h=2 term
uses V_{n+s+1}; the h=3 term uses W_{n+s}; the remaining terms use
indices at most s-1. This gives

  p_{n+s+3}[u^0] <= C N^2 B^(s-1)(s+1)!.                (P24)

For the wall part, the p=1,a=0 term uses W_{n+s}, and p=1,a=1 uses
V_{n+s-1}. For p>=2 the input index is t=s+3-h<=s-3 and
h-3>=p. Apply (P21) with h replaced by h-3; the finite sum is
controlled as in (P22). Consequently

  b_{n+s+3}[u^0] <= C N^2 B^(s-1)s!.                     (P25)

More explicitly, divide a p>=2 summand by N^2 B^(s-1)s! and put
t=s+3-h. The factorial ratio (t+1)^p t!/(t+h-3)! is at most one,
because h-3>=p. The remaining sum is bounded by

  sum_{p>=2} N^(p-2)(A+E)^p B^(4-3p)/p!,

which is bounded by a fixed constant when B^3>=N(A+E) and B>=1.
The two p=1 terms have
the claimed bound directly from (P23) and the induction hypothesis.

Since j=s/3, (P18), (P24) and (P25) yield

  ||A_{n+s}|| <= C N^2 B^(s-1)s!.                        (P26)

The ratio (s+1)/s in this estimate is bounded by 4/3. By taking the
constant in B=C_tau N^2 large enough, the sum of (P23)'s first bound
and (P26) is at most B^s s!. After fixing A_{n+s}, the ordinary
estimate handles V_{n+s+2}. The previously calculated V_{n+s+1}
also satisfies the ordinary bound. The base cases are V_n of norm
one, V_{n+1}=0, and the displayed formula for V_{n+2}, bounded by
C N<=2B^2. This closes the induction.

The bound in the statement follows. Without the centered norm, the
holomorphic theta-strip bound carries the additional factor exp(tau m).
The factorial normalization has a radius at least 1/[C_tau(n+1)^2];
this is a radius for the factorially divided series, not for V.

## 6. Completeness of the formal seed family and a conditional divergence

The same delta works for every q>=n, because the derivative hypothesis
holds on the entire interval [n,infinity). Thus each admissible degree
q in A_n has both normalized formal seeds V^{q,+},V^{q,-}. Any array
of complex seed coefficients defines a formal solution by their sum:
at any fixed degree only the finitely many q not exceeding that degree
contribute, and every PDE or wall coefficient extraction is finite.

Conversely, let W be any full formal solution with smooth periodic
coefficients, vanishing below n. Its first nonzero degree q is harmonic
and zero on the two rays, so it is a positive multiple of three and its
coefficient is A(theta)H_q. The first compatibility, using (P8) with
all lower coefficients zero, says T_q A=0. Expanding a smooth periodic
function in Fourier series gives A=c_+e^(i mu(q)theta)+c_-e^(-i mu(q)theta),
and nonzero A is possible only for q in A_n. Subtract the corresponding
two normalized seeds. The remainder is another full formal solution
with larger first nonzero degree. Repeating in increasing transverse
degree gives the asserted coefficientwise representation. At each
finite degree this uses only finitely many subtractions.

It is also useful to identify the seed parameters directly. For p<q
in A_n, the cone of either seed V^{p,+/-} at degree q obeys

  |ell|<=mu(p)+r(q-p)/3<mu(q),

by integration of the common strict derivative bound. Therefore all
lower seeds have zero Fourier coefficients at +/-mu(q) in degree q.
The two new seeds have precisely e^(+/-i mu(q)theta)H_q at that degree.
This proves that the degree-q coefficients at these two Fourier modes
are exactly c_{q,+/-}H_q. It proves uniqueness and explicitly retains
both periodic kernel parameters at every later admissible degree.
No assertion about a free parameter was obtained by dropping nonzero
kernel forcing: lower-seed forcing avoids these frequencies by section 3.

Suppose now that A_n is infinite. Choose c_{n,+}=1, c_{q,+}=exp(q^2)
for q>n, and all negative seed coefficients zero. The resulting full
formal solution still has leading coefficient e^(im theta)H_n. Its
degree-q Fourier coefficient at mu(q), for q>n, is exactly exp(q^2)H_q.
On a unit transverse ray of angle phi this is exp(q^2)sin(q phi).
For any nonempty open interval I of such angles, sup_{phi in I}
|sin(q phi)|=1 for all sufficiently large q. Consequently

  sup_{theta in T,phi in I}|V_q(theta,cos(phi),sin(phi))|
    >=exp(q^2)

for all sufficiently large q in A_n, since a Fourier coefficient is
bounded by the supremum norm of its periodic function. For any rho>0
the homogeneous series terms rho^q V_q therefore do not tend uniformly
to zero on T times I. This rules out uniform normal-series convergence
on every positive-radius full-circle sector. It is a counterexample
only to automatic convergence of ALL compatible formal series when
infinitely many independent seed parameters are present. It says
nothing about convergence of any one normalized seed and constructs
no solution to the physical scattering problem.

If an actual holomorphic germ on an angular strip of width tau and
a complex transverse polydisc of radius rho has coefficient bound M,
Cauchy's integral estimate and the pure z^q coefficient H_q=(z^q-w^q)/(2i)
give the necessary seed bound |c_{q,+/-}|<=2M rho^(-q)exp(-tau mu(q))
on smaller closed strips/polydiscs. This bound is necessary, not shown
sufficient: sufficiency also needs analytic estimates for the normalized
seed functions uniformly in q. This observation identifies the extra
family norm that cannot be inferred from individual formal existence.

## 7. Scope and the formal conditional consequence

If the fixed data admit infinitely many n obeying the two printed
conditions, sections 1--3 give the complete formal jets needed in
assertion 5 of fact 9186596065d1c965. That verified conditional result
then excludes a single compact perturbation of its old sparse angular
space containing all coefficients of these formal jets. The arithmetic
infinitude is not proved here, and no instance is sought.

The growth bound has an s! factor. It provides no ordinary transverse
radius, even for one n, and no genuine open full-circle fluid sector.
Sections 1--5 neither establish nor disprove actual analytic convergence
of a normalized seed. Section 6 only proves the stated conditional
divergence for an unrestricted infinite formal sum.
In particular they cannot be used to invoke the actual-germ version of
the compact-space obstruction, a restriction-closed relation on fluid
boxes, or a unit-plane-wave source consumer. The diagnostic
n=3,b=3/80,r=1 is outside the slope hypothesis and is not settled here.

## intuition
The strict Fourier cone stays below every later resonant frequency. The full three-degree residual therefore determines each normalized seed without discarding any forced kernel. All genuine later kernels survive as independent seeds. A complete factorial majorant controls the coefficients but leaves analytic convergence of a normalized seed unresolved.

exec
/bin/bash -lc 'cat ../fact_graph/facts/652aba28e912217b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof
# Proof of the integrated first-wall and second-wall theorem

This is one self-contained author proof. Its only mathematical
predecessors are facts 9186596065d1c965 (complete coefficient recurrence)
and c3b12ad171482057 (the complete formal cone product and its gap).
No finding, operator note, historical audit, or author manuscript is
an accepted premise. All further algebra and estimates are proved
within the parts below. No external theorem is used.

The finite coefficient expansions are included in full because the
residual covariance and cubic cancellation depend on their complete
older sources. Equation numbers restart in each part. Internal names
Hcal, Scal, H_q for an operator, and H_q for a harmonic polynomial
are distinguished by their definitions in the relevant part; they
are respectively Hcal_q, Scal_q, and the polynomial H_q in the statement.

Proof organization:
- Parts A--C derive the complete residual blocks and ninth residual,
  including the explicit coefficient table and right reduction.
- Part D0 bounds the first row; Part D bounds all five shifts of the
  next row. Part E derives Chat=C+beta R and both reconstruction identities.
- Part F proves the coordinate maps, finite covariance, cubic cancellation,
  full first-wall integral estimate, exact scalar wall equation and return.
- Part G proves the unaveraged character Schur equivalence, joint indicial
  operator, all-order raw-row obstruction and complete signed criterion.
- Part H supplies a second handwritten derivation of the cubic coefficient.

All computations displayed here are finite algebra or written all-order
arguments. Historical finite software checks are not invoked as proof.
No estimate for the canonical columns is inferred from an upper bound
for a forward trace map. The statement's final limitation is part of
the theorem's scope.


# Part A. Exact finite residual extraction

## 1. Definitions and the complete finite state

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, theta in R/(2pi Z), and

    L=kappa^2(partial_theta^2+1/4), J=k^2+L,
    v1=(1,0), v2=(cos alpha,sin alpha), wi=rotation_pi/2(vi),
    f1=a1 t^4, f2=a2 t^4+g(theta)t^5,
    D=a2-eta a1=-kappa^3 zeta b/8, b>0.

The numbers a1,a2 are real constants; g is real smooth periodic. The prescribed
cosine model is obtained by g=epsilon cos(r theta). For the finite
algebra no strict slope, infinite resonance family, or existence of a
new seed is needed. Exact fourth/fifth walls are MODEL assumptions.
Put z=X+iY,w=X-iY,T=X^2+Y^2 and
C_d=(z^d+w^d)/2,H_d=(z^d-w^d)/(2i). All amplitudes below are the
coefficients of the SAME actual compatible formal jet V, not independent
loads. This includes the Taylor jet of any actual field satisfying this
local model; no germ or physical field is constructed here.

The PDE is Delta_perp V+k^2 V+(1-kappa X)^(-2)LV=0. For a finite list Z
put negative-degree terms equal to zero, and define

    b_(i,d)[Z]=-
      sum_{h>=1,0<=u<=h, j=d-3h-u>=0}
      binom(h,u)/h! a_i^(h-u) g_i^u (partial_wi^h Z_j)(vi),       (1)
    g1=0, g2=g,
    F_d[Z]=-J Z_(d-2)
      -sum_{h=1}^{d-2}(h+1)kappa^h X^h L Z_(d-2-h),              (2)
    I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)],
    P_d=I_d F_d, c_d=b_(1,d)-P_d(v1).

Every sum is finite and transverse derivatives of excessive order are
zero. In (1) the theta multiplication by g_i^u occurs AFTER transverse
differentiation. Both monomial exponents are kept by I_d. Formula (1)
follows by expanding (a_i t^4+g_i t^5)^h and the degree-j Taylor
polynomial at t vi: the resulting exponent is j-h+4h+u=j+3h+u.
Thus repeated quartic and fifth displacements and all mixtures occur.

For sin(d alpha)!=0 use

    Z_d=P_d+c_d C_d+
       [b_(2,d)-P_d(v2)-c_d cos(d alpha)]H_d/sin(d alpha).        (3)

For d in3N use Z_d=P_d+c_d C_d+A_d H_d and retain

    E_d[Z]=b_(2,d)-cos(d alpha)b_(1,d)
                      -P_d(v2)+cos(d alpha)P_d(v1).             (4)

The sign in (4) is required value MINUS particular value. A compatible
jet has E_d=0. This continuation solves the full PDE and the first wall
even if an intermediate E_d is not zero; it does not project the PDE
source. Consequently it is not the arbitrary-input projected inverse
refuted by fact f86e3c9327b099ee.

For q in3N write

    sigma_q=cos(q alpha), U_q=(q+1)(q+2), Q_q=(q+4)(q+5),
    lambda_q=-kappa^2 b U_q, T_q=L-lambda_q,
    K_q=sigma_q kappa zeta q/(8U_q).                            (5)

In particular |K_q|~kappa zeta/(8q); normalizing a residual costs
8U_q/(kappa zeta q), not a constant.

## 2. Direct off-compatibility check of the clean column

Switch on A_q=F, keeping all earlier coefficients and all other resonant
amplitudes fixed. By linearity its increment has zero coefficients below
q. No equation T_qF=0 is used in this section. Denote its coefficients
by B_j, where the actual degree is q+j and B_0=F H_q. Equations (1)--(4)
give

    B_1=0,
    B_2=-JF T H_q/[4(q+1)],
    B_3=-kappa LF[T H_(q+1)/4(q+2)+T^2 H_(q-1)/8(q+1)]
                                          -q a1 F C_(q+3),     (6)
    B_4=J^2F T^2 H_q/[32(q+1)(q+2)]
      -3kappa^2 LF[T H_(q+2)/16(q+3)+T^2 H_q/16(q+2)
                                      +T^3 H_(q-2)/48(q+1)]
      -kappa^2 q LF H_(q+4)/[8(q+1)(q+3)]
      -q gF H_(q+4)/(eta zeta).                               (7)

Each displayed nonharmonic term is the canonical I inverse: its two
complex exponents are positive. The formulas follow from

    2XH_j=H_(j+1)+T H_(j-1),
    Delta_perp(T^a H_j)=4a(j+a)T^(a-1)H_j.                     (8)

At q+3 the particular second-ray value is
-sigma_q kappa zeta q LF/(8U_q), the required difference is
-sigma_q q D F, and therefore E_(q+3)=K_q T_qF. This residual is retained.
At q+4 the first three terms of (7), including its harmonic correction,
have zero values at both rays. To check the second ray use
sin(2alpha)=-eta zeta and sin((q+4)alpha)=sigma_q eta zeta.
The g term has exactly the remaining value -q sigma_q gF. No value
at q+3 was set to zero in obtaining (7).

Degree q+5 cannot enter E_(q+6): (2) uses degree at most q+4, and (1)
costs at least three degrees. The q+6 source is exactly

    -J B_4-2kappa XL B_3-3kappa^2 X^2L B_2-5kappa^4 X^4L B_0.  (9)

The required boundary values are

    b1=-a1 t1(L)F,
    b2=-a2 sigma_q cos(alpha)t1(L)F
                                  +q sigma_q gJF/[4(q+1)],
    t1(L)=-kappa q(3q+5)L/(8U_q).                             (10)

Two quartic displacements of H_q give zero here because its second
normal derivative on either ray is zero. The C_(q+3) term also has
zero first normal derivative on both rays.

For the background of (9), the coefficients of
T H_(q+2),T^3 H_(q-2),H_(q+4),T^4 H_(q-4) are, respectively,

    u2=3kappa^2 LJ/[16(q+3)]+kappa^2 L^2/[4(q+2)]
                              +3kappa^2 LJ/[16(q+1)]-5kappa^4 L/4,
    u_2=kappa^2 LJ/[4(q+1)]+kappa^2 L^2/[8(q+1)]-5kappa^4 L/4,
    u4=kappa^2 q LJ/[8(q+1)(q+3)]-5kappa^4 L/16,
    u_4=-5kappa^4 L/16.

Here subscripts _2,_4 denote the negative offsets. Apply (8) to each.
The H_q part, including J^3F, has zero ray difference. The remaining
difference divided by sigma_q eta zeta is

    Z_q(L)=-u2/[8(q+4)]+u_2/[16(q+2)]
                          +u4/[4(q+5)]-u_4/[20(q+1)]
      =kappa^2 q L[-6k^2+2kappa^2(q^2+6q-7)-3L(q+7)]
                                                       /(128U_q Q_q). (11)

For example, before J=k^2+L is substituted, the coefficients after
division by kappa^2 L and multiplication by 128U_q Q_q are
-6q for J, -3q(q+5) for the additional L, and
2q(q^2+6q-7) for kappa^2. These three scalar equalities verify (11)
without substituting lambda_q for L. At q=3 the entire polynomial
T^4 H_-1 means -T^3 H_1; its canonical inverse is -T^4 H_1/80.
It is kept in the last term of (11). Negative-index harmonics are not
being introduced as standalone polynomials.

The C source in (9) has particular ray difference
-3sigma_q kappa q a1(3q+13)LF/(16Q_q). Combining with (10) gives
sigma_q R_q(L)F, where

    R_q(xi)=-kappa q(3q+5)(a1+eta a2/2)xi/(8U_q)
      -eta zeta kappa^2 q xi[-6k^2+2kappa^2(q^2+6q-7)-3xi(q+7)]
                                                       /(128U_q Q_q)
      +3kappa q a1(3q+13)xi/(16Q_q).                         (12)

If optional seventh wall constants were present one would add
-q(d2-d1). They are zero in the EXACT model under examination.

The complete fifth-wall residual is

    sigma_q q/4 [gJF/(q+1)-J(gF)/(q+5)].                     (13)

Indeed the changed harmonic term in (7) contributes the particular
value sigma_q q J(gF)/[4(q+5)] and (10) contributes the first term.
This checks operator ordering rather than promoting an on-eigenvalue
formula to a polynomial by guesswork.

Write R_q(xi)=r2_q xi^2+r1_q xi+r0_q and set

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    f_q=-8Q_q R_q(lambda_q)/[eta kappa zeta(q+3)],
    Hcal_q=f_q I+c_q([L,g]-4(k^2+lambda_q)g/(q+1)),
    Scal_q=-8Q_q[r2_q(L+lambda_q)+r1_q]/[eta kappa zeta(q+3)]
                                                  -4c_q g/(q+1). (14)

Here [L,g]=kappa^2(g''+2g' partial_theta), with theta derivatives.
Polynomial division of R_q(L) by L-lambda_q, and
J(gF)-gJF=[L,g]F, now give

    E_(q+6)[clean F]=-K_(q+3)(Hcal_q+Scal_q T_q)F.             (15)

The separate clean increment with leading B H_(q+3) contributes
K_(q+3)T_(q+3)B. Thus both clean responses, their signs, the q=3
endpoint, and the complement normalization in the exposed note are
confirmed. No correction to its formulas (1)--(20) was found at this
scope. They do not yet describe cancellation on all older columns.

## 3. The two actual rows and exactly what their transform cancels

Fix the actual coefficients below q. Continue them by (1)--(4), with
A_q=A_(q+3)=0, through degree q+4; call this list barV. In particular
barV_q=W_q need not vanish. Define

    R_q^0=E_(q+3)[barV], C_q^old=E_(q+6)[barV].               (16)

An entirely explicit full-list form of the second quantity is

    C_q^old=b_(2,q+6)[barV]-sigma_q b_(1,q+6)[barV]
      +D_(q+6)[J barV_(q+4)
       +sum_{h=1}^{q+4}(h+1)kappa^h X^hL barV_(q+4-h)],
    D_dF=(I_dF)(v2)-cos(d alpha)(I_dF)(v1).                  (17)

All terms of barV are computed by (1)--(3); this is a finite expression
in actual lower coefficients, not independently prescribed forcing.
Adding (15) and the independent next-amplitude response gives

    K_q T_q A_q+R_q^0=0,
    K_(q+3)[T_(q+3)A_(q+3)
                    -(Hcal_q+Scal_q T_q)A_q]+C_q^old=0.     (18)

In particular the normalized equations, with the 1/q factor retained,
are

    T_q A_q=-R_q^0/K_q,
    T_(q+3)A_(q+3)=Hcal_q A_q
                       -Scal_q R_q^0/K_q-C_q^old/K_(q+3).   (19)

Let Delta_q=6kappa^2b(q+3)=T_(q+3)-T_q and
Atilde_(q+3)=A_(q+3)-Scal_q A_q. Since

    T_(q+3)Scal_q=Scal_q T_q+[L,Scal_q]+Delta_q Scal_q,

the WHOLE term -Scal_q R_q^0/K_q, with every older source inside it,
cancels. The exact remaining equation is

    T_(q+3)Atilde_(q+3)=Pcal_q A_q-C_q^old/K_(q+3),
    Pcal_q=Hcal_q-[L,Scal_q]-Delta_q Scal_q.                 (20)

For explicit coefficients write

    Scal_q=-a_q L+s_q I-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    gamma_q=4c_q/(q+1),
    s_q=3a1 q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
     -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)]. (21)

Then

    Pcal_q=a_q Delta_q L+(f_q-Delta_q s_q)I
       +(c_q+gamma_q)[L,g]
       +gamma_q[Delta_q-(k^2+lambda_q)]g.                    (22)

Its coefficient of partial_theta^2 is exactly

    9kappa^5 b q(q+7)/[8(q+1)(q+2)] ->9kappa^5 b/8.          (23)

Equation (23) is correct as an operator on the displayed new amplitude.
It is not yet the principal operator of a fully reduced older state.
The next sections expand that state rather than setting (17) to zero.

## 4. Every older harmonic column, with its actual coefficient

For each p in3N define U_(d,p) as follows: it is zero for d<p,
U_(p,p)F=F H_p, and for d>p it is continued by (1)--(4), setting all
later resonant harmonic amplitudes to zero while RETAINING their
residuals. This is a definition by a finite matrix of differential
operators at each cutoff. It uses no division by a Fourier multiplier.
Since I has no pure monomials, the resonant convention is exactly the
same as that of the actual A_d. Induction on degree gives the identity

    V_d=sum_{p in3N,p<=d} U_(d,p)A_p.                        (24)

For r,p in3N with p<=r put M_(r,p)=E_(r+3)[U_(.,p)]. Then

    M_(r,r)=K_r T_r,
    M_(r,r-3)=-K_r(Hcal_(r-3)+Scal_(r-3)T_(r-3)),
    R_q^0=sum_{p<q}M_(q,p)A_p,
    C_q^old=sum_{p<q}M_(q+3,p)A_p.                          (25)

These are identities in the ACTUAL amplitudes. In particular the
nearest inherited column p=q-3 is not an arbitrary H_(q-3) load.
It obeys K_pT_pA_p=-R_p^0 with every still earlier column present.
Equations (24)--(25) also retain every later periodic kernel parameter.
Linearity is used to compute coefficients of a state, not to declare
those coefficients independently compatible fields.

When q=3 the older sums are empty, since all degrees below3 vanish.
For q>=6, put p=q-3; the previously unexpanded coefficient in (25) is

    M_(p+6,p)=sigma_p Ncal_p.                               (26)

The following complete finite formulas specify Ncal_p and exhibit its
first surviving parts. They apply for every p in3N, including p=3.

Let B_0,...,B_4 be (6)--(7) with q=p. Define, for any polynomial P,

    e_i(P)=P(vi), d_i^j(P)=(partial_wi^j P)(vi).

The next needed particular polynomials and boundary values are

    P5=I[-J B3-2kappa XL B2-4kappa^3 X^3 L B0],
    b_i5=-a_i d_i^1(B2),
    B5=P5+(b_15-e1(P5))C_(p+5)
           +[b_25-e2(P5)-cos((p+5)alpha)(b_15-e1(P5))]
                                                   H_(p+5)/sin((p+5)alpha),

    P6=I[-J B4-2kappa XL B3-3kappa^2 X^2 L B2
                                             -5kappa^4 X^4 L B0],
    b_i6=-a_i d_i^1(B3)-g_i d_i^1(B2),
    B6=P6+(b_16-e1(P6))C_(p+6),

    P7=I[-J B5-2kappa XL B4-3kappa^2 X^2 L B3
                         -4kappa^3 X^3 L B2-6kappa^5 X^5 L B0],
    b_i7=-a_i d_i^1(B4)-g_i d_i^1(B3),
    B7=P7+(b_17-e1(P7))C_(p+7)
           +[b_27-e2(P7)-cos((p+7)alpha)(b_17-e1(P7))]
                                                   H_(p+7)/sin((p+7)alpha). (27)

The subscripts on I are the output degrees p+5,p+6,p+7. The omitted
repeated-displacement terms in b_i6,b_i7 are exactly zero:
d_i^2(H_p)=0 and B1=0. No resonant residual was imposed when defining B6.
Now set

    F9=-J B7-2kappa XL B6-3kappa^2 X^2 L B5
       -4kappa^3 X^3 L B4-5kappa^4 X^4 L B3
       -6kappa^5 X^5 L B2-8kappa^7 X^7 L B0,
    b_i9=-a_i d_i^1(B6)-g_i d_i^1(B5)
          -a_i^2 d_i^2(B3)/2-a_i g_i d_i^2(B2)
          -a_i^3 d_i^3(B0)/6,
    sigma_p Ncal_p F=b_29-eta sigma_p b_19
                       -(I_(p+9)F9)(v2)+eta sigma_p(I_(p+9)F9)(v1). (28)

The factor is cos((p+9)alpha)=eta sigma_p, not sigma_p. In contrast,
cos((q+6)alpha)=sigma_q=eta sigma_p when q=p+3; the conventions agree.
The source (28) keeps curvature indices 0,1,2,3,4,5,7; index6 multiplies
B1=0. The boundary terms exhaust one displacement, two displacements
and three displacements. Two fifth displacements multiply B1=0. Thus
(27)--(28), combined with (6)--(7), are a complete explicit expansion
of the nearest actual inherited column, including all older radial and
harmonic contributions of that column. There is no unspecified source.

Further scalar expansion, direct principal-term proofs, the complete
compatible-state elimination, and finite reconstruction estimates are
continued in Parts B and C of this same proof.

# Part B. Complete scalar coefficient table

Here p is a positive multiple of three, t=k^2, P_j=p+j, and

    W=P1 P2 P3 P4 P5 P7 P8,
    R=P1 P2 P4 P5 P7 P8=W/P3,
    Z=P1 P2 P3 P7 P8,
    D=a2-eta a1, zeta=sqrt(3)/2, eta^2=1.

Multiplication by g is denoted by the letter g inside an operator word;
the rightmost letter acts first. Thus LgL means F -> L(g LF), and
L^2g means F -> L^2(gF). The NORMALIZED ninth residual is

    Ncal_p=B_p(L)+m20 L^2g+m11 LgL+m02 gL^2
                         +m10 Lg+m01 gL+m00 g,
    B_p(xi)=beta4 xi^4+beta3 xi^3+beta2 xi^2+beta1 xi+beta0.   (C1)

Its actual contribution is sigma_p Ncal_p A_p, with
sigma_p=cos(p alpha). The absence of g^2 follows from degree counting:
two fifth displacements cost eight degrees and can only act on B1=0
at relative degree9; no PDE step costs one degree. No term is deleted
using compatibility.

The six variable-wall coefficients are

    m20=-3eta kappa p/[32 P5 P7 P8],
    m11=-eta kappa p(3p+5)/[64 P1 P2 P8],
    m02=eta kappa p/[16 P1 P2],

    m10=eta kappa p[kappa^2 P4 P11-3t]/[32 P5 P7 P8]
                        +zeta p P4(2a1+eta a2)/[2P5 P8],

    m01=-eta kappa^3 p(p-2)P5/[32 P1 P2 P4]
          +eta kappa t p(p+27)/[64 P1 P2 P8]
          +zeta a1 p(p-5)P5/[6P1 P4]-eta zeta a2 pP5/[6P1],

    m00=zeta p t a1(p^4+19p^3+69p^2-181p-904)/[6P1 P4 P5 P8]
             -eta zeta p t a2(p^3+15p^2+90p+188)/[6P1 P5 P8]. (C2)

The background coefficients are the following. The long numerators
listed below are only scalar polynomials, not additional operators.

    beta4=-zeta kappa p(p^2+6p+11)/(3072 W),

    beta3=zeta kappa^3 p(3p^3+68p^2+540p+1045)/(1536 W)
                            +3t beta4+pD(p^2+11)/(384 Z),

    beta2=-zeta kappa^5 p(p^4+39p^3+337p^2+465p-626)/(512 W)
       +zeta kappa^3 t p(5p^2+93p+226)/(512 W)
       +kappa^2 p(eta a1 F21-a2 F22)/(768 W)
                            +3t^2 beta4+pDt(p^2+11)/(128 Z),

    beta1=zeta kappa^7 p(p^4+18p^3+67p^2-126p+328)/(512 R)
       -3zeta kappa^5 t p(p^2+9p-1)/(256 R)
       +eta kappa^4 a1 p F11/(128 W)
       -kappa^4 a2 pP7(p^3+18p^2+79p+82)/(128 P1 P2 P3 P4 P5)
       +9zeta kappa^3 t^2 p/(512 R)
       +kappa^2 t p(eta a1 F12-a2 F13)/(128 W)+t^3 beta4
       +eta zeta kappa a1 a2 p(p^2+9p+22)/(8P4 P5)
       -zeta kappa a2^2 pP3/(16P1)+pDt^2(p^2+11)/(128 Z),

    beta0=pDt^3(p^2+11)/(384 Z)
       +eta pP1 P8 a1^3/3-eta pP2 P3 a1 a2^2/2
                                          +p(p-2)(p-1)a2^3/6, (C3)

where

    F21=9p^5+11p^4+615p^3+13409p^2+61944p+79532,
    F22=9p^5+227p^4+2253p^3+9953p^2+16134p-64,
    F11=p^6-227p^5-4971p^4-38969p^3-139710p^2-227492p-132088,
    F12=p^4+249p^3+2821p^2+10299p+11830,
    F13=p^4+42p^3+337p^2+732p-104.                          (C4)

The same finite calculation can be verified without Cartesian expansion
or software. In (27)--(28) use, for h=p+e and r>=0,

    I(T^r H_h)=T^(r+1)H_h/[4(r+1)(h+r+1)],
    I(T^r C_h)=T^(r+1)C_h/[4(r+1)(h+r+1)],

    d_i^m(T^r H_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           sin(h phi_i+(m-2j)pi/2),
    d_i^m(T^r C_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           cos(h phi_i+(m-2j)pi/2),             (C5)

where phi1=0,phi2=alpha. The binomial in h is the finite falling
factorial polynomial. Formula (C5) follows by differentiating
(1+u^2)^r(1+iu)^h at u=0. The identities for 2XH_h and 2XC_h
then specify every operation in (27)--(28), and collecting the eleven
operator words gives (C2)--(C4). In particular, t appears only from
the scalar part of J; each L stays in its original position relative
to g throughout this collection.

For the lowest p endpoints, any negative h occurs only in an entire
polynomial T^rH_h or T^rC_h with r+h>=0. If h=-m<0 these mean

    T^r H_-m=-T^(r-m)H_m,
    T^r C_-m= T^(r-m)C_m.

Both inversion and (C5) agree with these polynomial identities. This
retains the p=3 endpoint and all its denominators; no negative-index
standalone harmonic is assumed.

Two short checks of the full collection are useful. Its full indicated
J^3 contribution is beta4 L J^3+pD(p^2+11)J^3/(384Z). At
kappa=t=0 the only degree-nine terms are three quartic displacements
of H_p and two quartic displacements of -p a1 C_(p+3), giving precisely
the three cubic wall terms in beta0. The principal terms and their
compatible-state reductions are proved in detail in the companion
Part C of this proof.

# Part C. Whole-state right reduction and reconstruction

## 1. Direct proof of the eighth-derivative inherited term

Set p=q-3. In the complete normalized ninth residual Ncal_p, the
coefficient of L^4 is

    beta4=-kappa zeta p(p^2+6p+11)
        /[3072(p+1)(p+2)(p+3)(p+4)(p+5)(p+7)(p+8)].          (29)

Here is a short derivation independent of any eigenvalue substitution.
To have four L factors at relative degree9, there must be four PDE
inversions, of total minimum cost8, and one additional curvature power.
No wall displacement can occur: even a quartic displacement costs three.
Thus only the first-order kappa perturbation of the straight-wall radial
chain can contribute. The zero-curvature chain is

    (-L)^a T^a H_p/[4^a a!(p+1)_a].                         (30)

In this angular principal calculation the scalar k^2 does not affect
L^4. At relative degree2a+1 the kappa part before the later H_(p+5)
and H_(p+7) wall corrections and their radial descendants are added is

    kappa(-L)^a[u_a T^a H_(p+1)+v_a T^(a+1)H_(p-1)].

Put u0=v0=0 and r_j=1/[4^j j!(p+1)_j]. Its exact recurrence is

    u_a=(u_(a-1)+r_(a-1))/[4a(p+a+1)],
    v_a=(v_(a-1)+r_(a-1))/[4(a+1)(p+a)].                   (31)

The values needed in the ray differences are

    u2=(2p+3)/[32(p+1)(p+2)(p+3)],
    v2=1/[32(p+1)(p+2)],
    u3=1/[128(p+1)(p+3)(p+4)],
    v3=1/[256(p+1)(p+2)(p+3)],
    u4-v4=p/[3072(p+1)(p+2)(p+3)(p+4)(p+5)].              (32)

The canonical resonant continuation at degree p+3 adds no H amplitude.
The nonresonant second-wall corrections at p+5 and p+7 are, respectively,
kappa(-L)^2 h5 H_(p+5) and kappa(-L)^3 h7 H_(p+7), with

    h5=p/[32(p+1)(p+2)(p+3)],
    h7=p/[256(p+1)(p+3)(p+4)(p+6)].                       (33)

For h7, the term h5 propagated once has ray sine -zeta, whereas
H_(p+1) and H_(p-1) have sines zeta and -zeta after division by sigma_p.
Hence h7=h5/[4(p+6)]-(u3-v3), which verifies (33).
At p+9 the required wall value has no L^4 part. Its particular ray
difference therefore contributes the negative of

    kappa zeta L^4[
       p/(3072(p+1)(p+2)(p+3)(p+4)(p+5))
       -h5/(32(p+6)(p+7))+h7/(4(p+8))].                    (34)

After multiplication by 3072 product_{j=1}^8(p+j), the numerator
inside the brackets is

    p[(p+6)(p+7)(p+8)-3(p+4)(p+5)(p+8)
                                      +3(p+2)(p+5)(p+7)]
      =p(p+6)(p^2+6p+11).

This proves (29), including every nonresonant harmonic correction.
It is nonzero for p>=3. Thus the transform in equation (20) of the first
file does NOT by itself remove the eighth angular derivative of the
nearest older amplitude. No independent-input instability is inferred.

## 2. Direct proof of all three highest fifth-wall words

The fifth-wall part starts with

    B4^g=-p gF H_(p+4)/(eta zeta).

The portions of B6 and B7 containing L(gF), before any compatibility
is used, are

    B6^(Lg)=p L(gF)T H_(p+4)/[4eta zeta(p+5)],
    B7^(Lg)=p kappa L(gF)/(eta zeta)*[
       T H_(p+5)/4(p+6)+T^2 H_(p+3)/8(p+5)
                                             +H_(p+7)/4(p+6)]. (35)

The last harmonic term is forced by the nonresonant second wall.
Insert (35) into -J B7-2kappa XL B6, apply I and take the ray difference.
The H_(p+3) term has zero sine, and the two remaining terms give

    m20=-3kappa p/[32eta(p+5)(p+7)(p+8)]                   (36)

as the coefficient of L^2g. Explicitly the scalar bracket before the
last sign is

    -(2p+11)/[32(p+5)(p+6)(p+7)]
                         +1/[16(p+6)(p+8)]
      =-3/[32(p+5)(p+7)(p+8)].

For LgL, only the p+7 required value -g d_2(B3) contributes at the
highest order under discussion. Its extra H_(p+7) coefficient is
-eta kappa p(3p+5)gLF/[16zeta(p+1)(p+2)]. Propagating it once by
-L and I, then taking minus the particular ray value, gives

    m11=-eta kappa p(3p+5)/[64(p+1)(p+2)(p+8)].             (37)

For gL^2, the relevant term is the required value -g d_2(B5).
Its scalar normal derivative is determined by (32)--(33):

    (p+1)u2+(p-1)v2+(p+5)h5=p/[8(p+1)(p+2)].

Since cos(alpha)=cos(5alpha)=-eta/2, the extra minus sign in the
required value yields

    m02=eta kappa p/[16(p+1)(p+2)].                        (38)

This verifies all angular-order-four fifth-wall words individually.
Their lower words, the background polynomial and all wall cubic
terms are explicitly retained in coefficients (C1)--(C4). There are
no higher words involving g at this degree because a fifth displacement
already consumes four of the nine available degrees.

## 3. Elimination on the WHOLE inherited compatible state

This step distinguishes a raw column from a state satisfying earlier
rows. All finite eliminations below use the actual full residuals.
There is no replacement T_pA_p=0 for a nonleading amplitude.

For each r in3N write its exact normalized row from (25) as

    T_r A_r=sum_{p<r} Braw_(r,p) A_p,
    Braw_(r,p)=-M_(r,p)/K_r.                               (39)

Every Braw is an explicitly specified finite differential operator,
using (1)--(4),(24). Its angular order is finite. Since
T_p=kappa^2 partial_theta^2+kappa^2/4-lambda_p has a nonzero constant
leading coefficient, any such operator P has a unique RIGHT division

    P=Q T_p+Rem_p(P), ord Rem_p(P)<=1.                     (40)

To construct the completely reduced row (39), process its amplitude
indices in decreasing order. At index p, divide its current operator
by T_p as in (40), retain the remainder on A_p, and replace Q T_pA_p
by Q times the ENTIRE already reduced row for A_p. Add these terms
to the strictly smaller indices. Each replacement lowers the index,
so this procedure terminates at every finite cutoff. It yields exact
operators Bred_(r,p), each of angular order at most one, such that

    T_r A_r=sum_{p<r} Bred_(r,p) A_p.                       (41)

This is a full elimination prescription, not an existence statement
about unspecified coefficients: start with (1)--(4),(24),(39), perform
polynomial right division by the printed constant operator T_p, and
add its quotient times all smaller-index entries of the previously
constructed rows. Equivalence follows by induction using the earlier
equations. Conversely, reversing these substitutions recovers (39).
No T_p inverse, spectral gap, kernel quotient or compatibility deletion
occurs. In particular every actual periodic zero mode is retained.

The high angular derivatives have therefore been eliminated from ALL
amplitudes on the right side of any fixed finite subsystem. This fact
alone gives no estimate for the coefficients of that subsystem as its
cutoff tends to infinity. Differentiation of variable coefficients in
Q times an earlier row creates higher derivatives of g.

The first nontrivial entries of this complete reduction are explicit:

    Bred_(p+3,p)=Hcal_p,
    Bred_(p+6,p+3)=Hcal_(p+3),
    Bred_(p+6,p)=Rem_p[-sigma_p Ncal_p/K_(p+6)
                                             +Scal_(p+3)Hcal_p]. (42)

These formulas hold for a general older compatible state. The quotient
in (42) is applied to the full row for A_p and contributes to every
still earlier amplitude, according to (40)--(41). Thus nothing has
been discarded when A_p is nonleading. If p is the actual least degree,
that earlier row is zero; only in this special case T_pA_p=0.

In particular, for the first three amplitudes of a GIVEN actual jet
whose least degree is p, the complete equations are

    T_p A_p=0,
    T_(p+3)A_(p+3)=Hcal_p A_p,
    T_(p+6)A_(p+6)=Hcal_(p+3)A_(p+3)+Bred_(p+6,p)A_p.

All periodic kernels of the second and third equations are retained.
The second amplitude is inhomogeneous even in this simplest actual
state. For a general q, (41) adds every still earlier actual amplitude;
the displayed three-row specialization is not substituted for that
general state and is not an assertion that a new seed exists.

For an explicit evaluation of (42), put nu_p=lambda_p/kappa^2-1/4 and
write Dtheta=partial_theta. The remainders needed for (C1) are

    Rem_p(L^j)=lambda_p^j,
    Rem_p(Lg)=lambda_p g+kappa^2 g''+2kappa^2 g' Dtheta,
    Rem_p(gL)=lambda_p g,
    Rem_p(gL^2)=lambda_p^2 g,
    Rem_p(LgL)=lambda_p^2 g+lambda_p kappa^2 g''
                                        +2lambda_p kappa^2 g' Dtheta,
    Rem_p(L^2g)=lambda_p^2 g+(6lambda_p kappa^2-kappa^4)g''
            +kappa^4 g''''+(4lambda_p kappa^2 g'+4kappa^4 g''')Dtheta.
                                                                    (43)

For the last identity expand L^2(gF) and use F''=nu_p F ONLY to compute
the algebraic remainder in (40). The missing quotient is then restored
through the full earlier row; this is not a homogeneous assumption.

Let h0=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g and
h1=2c_p kappa^2 g', so Hcal_p=h0+h1 Dtheta. With q=p+3, the other
remainder in (42) is

    Rem_p(Scal_q Hcal_p)=
      [(s_q-a_q lambda_p-gamma_q g)h0
                            -a_q kappa^2(h0''+2nu_p h1')]
     +[(s_q-a_q lambda_p-gamma_q g)h1
                            -a_q kappa^2(2h0'+h1'')]Dtheta.          (44)

Equations (C1)--(C4),(43)--(44) give the entire nearest inherited reduced
operator, including g^2 and gg' terms introduced by elimination, not
merely its principal coefficient. Equations (39)--(41) prescribe all
earlier entries and keep their actual sources.

## 4. The first surviving geometry-jet coefficient and reconstruction

In the transformed row (20), the contribution -C_q^old/K_(q+3) from
p=q-3 has, after its right division by T_p, the coefficient

    beta_tilde=3kappa^4 p/[4eta zeta(p+5)(p+6)]              (45)

on (g''''+4g'''Dtheta)A_p. It is obtained from (36) using

    K_(p+6)=sigma_p kappa zeta(p+6)/[8(p+7)(p+8)].

Other words in (C1) have at most two derivatives of g. If desired,
the remaining second derivative of A_q in Pcal_qA_q can also be
eliminated using its ENTIRE earlier row (41). This adds Hcal_pA_p
multiplied by a_q Delta_q to the nearest column, hence at most g'';
it does not change (45).

But the physical amplitude is A_(q+3)=Atilde_(q+3)+Scal_q A_q. In the
fully reduced physical row (42), the extra term Scal_q Hcal_p restores
the contribution -a_q c_p kappa^4(g''''+4g'''Dtheta)A_p. As

    a_(p+3)c_p=3p(p+10)/[8eta zeta(p+5)(p+6)],

the net coefficient for the ACTUAL amplitude A_(p+6) is

    beta_phys=-3kappa^4 p(p+8)/[8eta zeta(p+5)(p+6)]
                    ->-3kappa^4/(8eta zeta).               (46)

This nonzero coefficient is a concrete remaining part of the actual
earlier compatible state. It does not vanish under the previous
compatibility equation. For a nonleading p, all quotient contributions
go to smaller-index actual amplitudes; they cannot change the displayed
coefficient of A_p in the reduced triangular matrix. They may of course
cancel its VALUE for a particular field. No universal nonvanishing of
the total residual is asserted.

For g=epsilon cos(r theta), g''''=r^4g and g'''=-r^2g'. One must combine
(46) with all the other g and g' terms in (43)--(44). A nonzero
coefficient of a formal g jet does not by itself prove a nonzero Fourier
response at any special r or field. No arithmetic or root instance is
needed here.

## 5. Actual compatible background: two further high-degree cancellations

The scalar background also changes substantially when actual earlier
compatibility is kept. Define the exact rational functions

    Cnorm_p=-8(p+7)(p+8) B_p(lambda_p)
                                     /[kappa zeta(p+6)],
    Gphys_p=Cnorm_p+(s_(p+3)-a_(p+3)lambda_p)f_p.             (47)

The second is the g-independent coefficient of A_p in (42). Formulas
(C3)--(C4) are a complete closed expression for both functions.
They use D=-kappa^3 zeta b/8 and lambda_p=-kappa^2b(p+1)(p+2).

There is a particularly transparent cancellation in the highest
background words. Put cD=pD(p^2+11)/(384Z), with W,Z as in the coefficient
file. The part beta4 L J^3+cD J^3, evaluated on the right remainder, is

    (beta4 lambda_p+cD)(k^2+lambda_p)^3,
    beta4 lambda_p+cD=-3zeta kappa^3 b p(3p+11)/(512W).      (48)

To verify (48), multiply by 3072W/(zeta kappa^3 bp). The numerator is

    (p^2+6p+11)(p+1)(p+2)-(p^2+11)(p+4)(p+5)
        =-18(3p+11).

Thus a raw normalized O(p^5) term from L^4 does not survive on the
earlier compatible amplitude. This entire pair is only O(p^2) after
normalization. The remaining raw O(p^3) terms in B_p(lambda_p), which
would produce normalized p^4 growth, have the following coefficients:

    kappa^3 L^3 background:                 4D^3/3,
    kappa^2 (linear wall) L^2 background: -D^3,
    (quadratic wall) L plus cubic wall:   -D^3/3.

Their sum is zero. These coefficients follow from the leading
numerators of (C3); for the last entry the respective contributions
are D(a1^2-D^2)/2 and (D^3-3a1^2D)/6. This checks the second
cancellation on the WHOLE background at this inherited column.

The first remaining normalized coefficient, obtained from the next
terms of those same explicit rational expressions, is

    [p^2]B_p(lambda_p)=-6Da1^2-30eta a1D^2-2D^3
                                             -3kappa^3D^2/(16zeta).

Here [p^2] denotes the coefficient in the polynomial part at infinity;
the p^4 and p^3 coefficients have just canceled. Multiplying by
-8(p+7)(p+8)/[kappa zeta(p+6)] and using D=-kappa^3 zeta b/8 gives

    Cnorm_p=-3b kappa^2/128 *
       [256a1^2-160eta zeta a1 b kappa^3+b(b-1)kappa^6]p^3
                                                          +O(p^2),
    f_p=b kappa^2[kappa^3(b-1)/8-20eta zeta a1]p^2+O(p),
    s_(p+3)-a_(p+3)lambda_p=3kappa^3 b p/16+O(1).          (49)

The last two terms in the square bracket cancel against the leading
product in (47). The complete physical row therefore has

    Gphys_p=-6a1^2 b kappa^2 p^3+O(p^2).                   (50)

This is a nonzero cubic growth coefficient whenever a1!=0. It is an
exact coefficient statement about the reduced triangular system,
not a divergence estimate. Further correlations with A_(p+3), and
all older amplitudes, still enter the actual row.

For completeness, the next coefficient, including the case a1=0, is

    [p^2]Gphys_p=-b kappa^2/128 *[
       45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                                 +kappa^6 b(18b^2+b-62)]. (51)

In particular when a1=0 it is -b^2 kappa^8(18b^2+b-62)/128. If this
also vanishes, the exact expression (47), not an assumed generic
coefficient, must be used. No special parameter search is made.
All asymptotic constants here hold with k,kappa,a1,b fixed; they do
not claim uniformity in geometry.

## 6. Finite reconstruction estimates in the actual coefficient norm

Use the Fourier l1 norm for the scalar amplitudes, and the sum of its
values over z,w monomial coefficients for a homogeneous polynomial.
In this norm H_d,C_d,T^aH_d,T^aC_d have norm one whenever the displayed
entire polynomial is nonzero, and multiplication by X has norm at most
one. For an amplitude F supported in |ell|<=M put

    Lambda_M=kappa^2(M^2+1/4), J_M=k^2+Lambda_M.

Equations (6)--(7) give the explicit finite bounds

    ||B0||<=||F||,
    ||B2||<=J_M||F||/[4(q+1)],
    ||B3||<=[kappa Lambda_M(1/4(q+2)+1/8(q+1))+q|a1|]||F||,
    ||B4||<=[J_M^2/[32(q+1)(q+2)]
       +3kappa^2 Lambda_M(1/16(q+3)+1/16(q+2)+1/48(q+1))
       +kappa^2 q Lambda_M/[8(q+1)(q+3)]
                                      +q||g||/zeta]||F||. (52)

The fractions 1/4(q+2) etc in this display mean 1/[4(q+2)].
Every barV term, the actual A_(q+3)H_(q+3), and the later independent
harmonic coefficients must be added back. In particular

    V_q=barV_q+A_q H_q,
    V_(q+1)=barV_(q+1),
    V_(q+2)=barV_(q+2)+B2[A_q],
    V_(q+3)=barV_(q+3)+B3[A_q]+A_(q+3)H_(q+3),
    V_(q+4)=barV_(q+4)+B4[A_q].                             (53)

The subsequent two coefficients are reconstructed by the SAME full
recurrence, with the clean p+3 response and the new A_(q+6)H_(q+6)
retained; equivalently use the exact finite sum (24). There is no
projection of actual polynomials or slices in this reconstruction.
If the original physical chart coefficient is U rather than its
conjugate V, its finite jet reconstruction is also explicit:

    U_d=sum_{j=0}^d binom(2j,j)(kappa X)^j V_(d-j)/4^j,
    ||U_d||<=sum_{j=0}^d kappa^j ||V_(d-j)||.

This follows by the Taylor coefficients of (1-kappa X)^(-1/2). It is
a finite identity and does not assert convergence of the whole V jet.

The transformed amplitude obeys only

    ||A_(q+3)||<=||Atilde_(q+3)||
          +[a_q Lambda_M+|s_q|+|gamma_q| ||g||]||A_q||.     (54)

For M<=Cq and fixed geometry the bracket is O(q), with
a_q~3kappa/(16q). Hence (54) is not a uniform-in-q equivalence of
states. On an angular Fourier strip of width tau, a loss h>0 gives
instead

    ||Scal_q A||_(tau-h)
      <=[a_q kappa^2(1/4+4h^(-2))+|s_q|
                              +|gamma_q| ||g||_tau]||A||_tau. (55)

This follows from |ell|^2 exp(-h|ell|)<=4h^(-2). Iterating fixed strip
losses indefinitely is not authorized by this finite estimate.

The complete nearest older column also has a directly usable finite
bound. If g is supported in |ell|<=r, then

    ||Ncal_p A|| <= [sum_{j=0}^4 |beta_j| Lambda_M^j
       +||g|| sum_{i+j<=2}|m_ij| Lambda_(M+r)^i Lambda_M^j]||A||, (56)

where only the six pairs in (C2) occur. Division by |K_(p+6)| costs
8(p+7)(p+8)/[kappa zeta(p+6)]. For general smooth g, the same finite
statement uses the corresponding finitely many Fourier derivative
norms. Older columns are summed with their actual amplitudes as in
(25); no bound on their total size has been supplied here.

For the cosine model, bandwidth O(d) for the finite actual coefficient
state does not itself require the strict-slope condition. To see this,
retain all possible seed indices s in3N with mu(s)^2=1/4+b(s+1)(s+2)
an integer square. At degree d the support is contained in the union
of intervals

    |ell|<=mu(s)+r floor((d-s)/3), s<=d.                    (57)

This follows by the same degree bookkeeping as the accepted recurrence:
a wall term with h displacements, u fifth factors, comes from degree
j=d-3h-u and shifts frequency by at most ur. Its total excess is
bounded by floor((d-s)/3), since u-h-ceil(u/3)<=0. In the delayed
compatibility row d=l+3, every displacement has h>=1, and when u>=1
the same difference is at most -1; the quartic u=0 case also saves
one block. PDE terms have degree at most l+1 and no shift. The new
kernel of T_l has only the frequencies +/-mu(l), which are added as
new indices s=l, not deleted. Fourier coefficients outside the finite
forcing and this kernel are zero by the actual equation T_lA_l=forcing.
Thus induction proves (57), whenever that finite compatible jet exists.
For a truncated jet this assertion requires its relevant delayed
compatibility rows through degree d+3, not merely its wall equations
through d; a free A_d before that delayed row can be any smooth function.
Since mu(s)<=sqrt(b)(s+3/2)+sqrt(max(1-b,0))/2, the right side is
at most max(sqrt(b),r/3)d+O(1). This provides the frequency scale used
in (54), not a bound on the amplitudes and not a convergence theorem.

The exact radial chain with J restored is

    sum_{a>=0}(-1)^a J^a F T^aH_p/[4^a a!(p+1)_a].         (58)

The denominators in (30),(52),(58) retain both radial exponents. Equation
(58) solves only the Delta_perp+J part. Full curvature, every wall
composition and all free kernels remain in (1)--(4); no Goursat or
arbitrary-input G estimate has been substituted for them.

# Part D0. The complete first-row coefficient norm

Fix an existing origin(q,sigma). Write d_i=q+3i and use the centered
Fourier norm ||F||_(tau,center)=sum_ell|Fhat(ell)|
exp(tau|ell-sigma mu(q)|). In this part K_(i+1,i) denotes the
cone-restricted operator T_(d_(i+1))^(-1) Hcal_(d_i).
The accepted c3b12ad171482057 cone gap is at least
3kappa^2 delta sqrt(b)(i+1)(d_(i+1)+1), as in statement(20).

## 4. A coefficient estimate that closes on the first-neighbor strip

Write Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
lambda_p=-kappa^2b(p+1)(p+2),
c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1).
In this exact model the constant term of R_p(xi) is zero, so the full
background satisfies f_p=lambda_p s_p, where

    s_p=3a1 p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                 /[8(p+3)(p+1)(p+2)].

This identity follows by R_p(lambda)=lambda(r2_p lambda+r1_p);
it is not a homogeneous equation for a later amplitude. For p>=3 set

    S_*=27|a1|/zeta+(kappa/8)[k^2/3+kappa^2(
                  |b-1|+|18b-6|/3+(29b+7)/9)],
    M_b=sqrt(5b/4+1/64), E=|epsilon|exp(tau' r),
    H_*=(5/4)kappa^2 b S_*
       +(2kappa E/zeta)(r^2/4+2r M_b)
       +(8E/(kappa zeta))(k^2/16+5kappa^2 b/4),
    C1=H_*/[3kappa^2 delta sqrt(b)].

The elementary inequalities used here are

    |s_p|<=S_*, |c_p|<=2(p+1)/(kappa zeta),
    |gamma_p|<=8/(kappa zeta), mu(p)<=M_b(p+1).

For the first bound, (5p^2+30p+37)/[(p+1)(p+2)]<=9 for p>=3;
the remaining terms follow from p/(p+3)<=1 and p>=3.
In the Fourier norm centered at the seed frequency, multiplication by
g costs E. The full commutator costs
kappa^2 E[r^2+2r M_b(p+1)]. Consequently

    ||Hcal_p F||_(tau',center)<=H_*(p+1)^2||F||_(tau',center). (12)

This includes f_p and ALL fifth-wall terms. By that cone gap, the first-neighbor
edge p=d_i to d_(i+1) obeys

    ||K_(i+1,i)||<=C1(q+3i+1)/(i+1).                    (13)

Retaining this strip alone in the positive path sum gives coefficients
bounded by

    (3C1)^j ((q+1)/3)_j/j!.

Its radius-weighted sum is therefore at most

    (1-3C1 rho^3)^(-(q+1)/3), 3C1 rho^3<1.            (14)

This is exponential in q, so a fixed input-radius/strip margin can
absorb it. It proves that the familiar O(q) first transfer is NOT by
itself an obstruction: the origin-dependent j denominator is essential.
Equation (14) estimates a component of the full path sum. It is not
asserted for the complete system after omitting the other strips.

# Part D. The complete next cosine row

Use the notation of Parts A--C, p in3N, g=epsilon cos(r theta), and write
lambda=lambda_p, J=k^2+lambda, nu=lambda/kappa^2-1/4.
The input to the reduced operator is exp(iell theta); ell is NOT
replaced by +/-mu(p). Right division, not a homogeneous assumption,
has already reduced the amplitude derivative order to one.

Let zeta=sin(alpha), eta=cos(3alpha), P_j=p+j and

    c_p=2pP4/(kappa eta zeta P3), gamma_p=4c_p/P1,
    a_u=3kappa u(u+7)/[16(u+1)(u+2)(u+3)],
    f_p=lambda_p s_p.

The complete s_p is printed in the first-row estimate in Part D0 of this proof. Define the six
coefficients, with a2=eta a1-kappa^3 zeta b/8,

    m20=-3eta kappa p/(32P5 P7 P8),
    m11=-eta kappa p(3p+5)/(64P1 P2 P8),
    m02= eta kappa p/(16P1 P2),

    m10=eta kappa p[kappa^2 P4 P11-3k^2]/(32P5 P7 P8)
                       +zeta pP4(2a1+eta a2)/(2P5 P8),

    m01=-eta kappa^3 p(p-2)P5/(32P1 P2 P4)
       +eta kappa k^2p(p+27)/(64P1 P2 P8)
       +zeta a1p(p-5)P5/(6P1 P4)-eta zeta a2pP5/(6P1),

    m00=zeta p k^2a1(p^4+19p^3+69p^2-181p-904)/(6P1 P4 P5 P8)
       -eta zeta p k^2a2(p^3+15p^2+90p+188)/(6P1 P5 P8).       (C1)

They multiply L^2g,LgL,gL^2,Lg,gL,g respectively in the full Ncal_p.
The background B_p(lambda) is the polynomial in Part B(C3)--(C4),
and its exact finite extractor is Part A(27)--(28).

## Five exact Fourier shifts

Write Bred_(p+6,p) exp(iell theta)
=sum_(h=-2)^2 Z_(p,h)(ell) exp(i(ell+hr)theta).

The zero shift is

    Z_(p,0)(ell)=Gphys_p+
       8epsilon^2 pP7/(zeta^2 P6)
          [r^2+4k^2/(kappa^2P1)-4bP2],                         (C2)

where Gphys_p is the full rational expression in Part C(47).
There is no ell term in (C2). The two quadratic shifts are

    Z_(p,+/-2)(ell)=4epsilon^2 pP7/(zeta^2 P6)
         [r^2+4k^2/(kappa^2P1)-4bP2+/-2r ell].                 (C3)

For h=+/-1 put s=hr and define

    U_s=lambda-kappa^2s^2-2kappa^2s ell,
    W_s=lambda^2-(6lambda kappa^2-kappa^4)s^2+kappa^4s^4
                                +(-4lambda kappa^2s+4kappa^4s^3)ell,
    N_s=m20 W_s+(m11 lambda+m10)U_s
                                   +m02 lambda^2+m01 lambda+m00,
    u_s=-c_p kappa^2s^2-gamma_p J,
    v_s=2i c_p kappa^2s,
    S_s=(s_(p+3)-a_(p+3)lambda)(u_s+iell v_s)
      -a_(p+3)kappa^2[-s^2u_s+2i nu s v_s
                                  +iell(2i s u_s-s^2v_s)]
      -gamma_(p+3)f_p.

Then the complete linear shifts are

    Z_(p,h)(ell)=(epsilon/2)
          [-8P7 P8 N_s/(kappa zeta P6)+S_s], h=+/-1.           (C4)

These formulas preserve all six noncommuting words. To derive them,
apply the explicit right remainders

    Rem_p(Lg) -> U_s,
    Rem_p(LgL) -> lambda U_s,
    Rem_p(L^2g) -> W_s,
    Rem_p(gL) -> lambda, Rem_p(gL^2) -> lambda^2

to exp(iell theta), after stripping off the factor epsilon/2 and the
frequency shift. For Scal_(p+3) Hcal_p use h0+h1 d_theta and its
complete right-remainder formula(44). On the linear shift its two
coefficient functions become u_s exp(is theta), v_s exp(is theta),
which gives S_s. The term -gamma_(p+3) f_p is retained. The only
quadratic part is -gamma_(p+3)g Hcal_p^g; expanding g^2 and gg' gives
(C2)--(C3). Thus no g'', g''', g'''' or g^2 term has been omitted.

## A full-row norm with a singled-out cubic scalar term

Write Z_(p,h)(ell)=u_h(p)+ell v_h(p). Let D6(p)=P1 P2 P3 P4 P5 P6.
The exact expressions above have the following degree properties:

    D6[p] [u_0(p)+6a1^2 b kappa^2p^3] has degree <=8,
    v_0=0,
    D6[p] u_h(p) has degree <=8 and D6[p] v_h(p) degree <=7
                                               for h=+/-1,+/-2. (C5)

Here D6[p] means multiplication by D6(p). This is a statement about
explicit scalar polynomials, after a2 has its actual value. A compact
check of the highest surviving powers is the following table. For
h=+/-1 or +/-2 the two columns are [p^2]u_h and [p]v_h, respectively:

    h=+/-1:
      b epsilon kappa[2544a1-eta sqrt(3)kappa^3(39b+12r^2-14)]/24,
      -h epsilon kappa r[336a1-25eta sqrt(3)b kappa^3]/12;

    h=+/-2:
      -16b epsilon^2/zeta^2,
       4h epsilon^2r/zeta^2.                                (C6)

For h=0, the cubic coefficient is -6a1^2 b kappa^2, and its quadratic
coefficient is

    -b kappa^2[45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                         +kappa^6 b(18b^2+b-62)]/128
                         -32epsilon^2b/zeta^2.               (C7)

For checking (C5) without an asymptotic convention: multiply (C4) by
D6, insert (C1), lambda=-kappa^2bP1P2, and the printed s_p. Every
denominator in p cancels. The coefficients above degree8 in its
ell-constant part and degree7 in its ell-linear part are zero; the
top remaining coefficients are (C6). For h=0 this cancellation is
the background computation(48)--(51) plus the exact polynomial(C2).
For h=+/-2 it follows directly by multiplying(C3). These finite
polynomial identities, together with the full formulas(C1)--(C4),
specify the coefficient identities in written form for both eta signs.

Let U_h and V_h be the sums of absolute coefficients of the polynomials
in (C5), with the cubic scalar subtracted for h=0. These are explicit
finite constants in the fixed geometry, r,epsilon,k,kappa. Put

    M_b=sqrt(5b/4+1/64),
    B2=sum_(h=-2)^2 exp(tau'|h|r)[U_h+M_b V_h].              (C8)

Because D6(p)>=p^6 for p>=1, the constant and ell-linear remainders
are bounded by U_h p^2 and V_h p. For |ell|<=mu(p)<=M_b(p+1), this
gives the full operator estimate

    ||[Bred_(p+6,p)+6a1^2 b kappa^2p^3 I]F||_(tau',center)
           <=B2(p+1)^2||F||_(tau',center).                 (C9)

All FIVE shifts are included. This singles out the exact cubic scalar
family responsible for the absolute-path obstruction; it does not
claim that family is a lower bound on actual solutions.

When a1=0, define C2=B2/[3kappa^2 delta sqrt(b)] and use C1 from
Part D0. The positive path sum retaining the h=1 and h=2
INHERITED-DEGREE strips then has generating majorant

    exp{(q+1) integral_0^z
             (C1+C2t)/(1-3C1t-3C2t^2) dt},
                 3(C1 z+C2 z^2)<1.                       (C10)

The integral identity follows by multiplying the exact positive
recurrence by z^j: zU'=(C1z+C2z^2)[(q+1)U+3zU']. This yields an
exponential-in-q estimate for those two strips with the full cosine
model. It says nothing yet about degree gaps >=9 or reconstruction
of nonresonant pure coefficients. The uniform full canonical column
bound remains unproved even in this subcase.

# Part E. Correlated older loads and retained residual coordinates

For q a positive multiple of three, use L=kappa^2(d_theta^2+1/4),
lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q,
sigma_q=cos(q alpha), eta=cos(3alpha), zeta=sin(alpha), and

    K_q=sigma_q kappa zeta q/[8(q+1)(q+2)],
    Delta_q=lambda_q-lambda_(q+3)=6kappa^2 b(q+3),
    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    H_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g.

Here a_q is an operator coefficient and is unrelated to the constant
first-wall coefficient a1. The scalar s_q and f_q are the complete
finite-algebra expressions. R=R_q^0 and C=C_q^old are the exact residuals of
the same inherited state, not separately chosen loads. Write A=A_q,
B=A_(q+3), K=K_q, K+=K_(q+3). The two complete rows are

    T_q A=-R/K,
    T_(q+3)B=H_q A-S_q R/K-C/K+.

These include the entire earlier radial, harmonic, curvature and wall
composition state through the finite source extractor. For q=3 that
earlier sum is empty; for later q it is not replaced by zero.

## Reusing the actual first row

The prior transform Btilde=B-S_q A gives

    T_(q+3)Btilde=
      [a_q Delta_q L+(f_q-Delta_q s_q)
       +(c_q+gamma_q)[L,g]
       +gamma_q(Delta_q-k^2-lambda_q)g]A-C/K+.

Substitute the ACTUAL equation LA=lambda_q A-R/K. The result is

    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K+,

    Chat=C+beta_q R,
    beta_q=(K+/K)a_q Delta_q
      =eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)].

The ratio uses sigma_(q+3)=eta sigma_q, so both signs are retained.
The factor beta_q has limit eta 9kappa^3 b/8. The operation moves a
derivative into a correlated old residual; it does not annihilate it.
This proves the displayed source identity directly.

## Keeping the residual as a coordinate

Set alpha_q=a_q/K=3(q+7)/[2sigma_q zeta(q+3)] and Bhat=B-alpha_q R.
Since alpha_q is independent of theta,

    T_(q+3)Bhat=H_q A-Cbar/K+,
    Cbar=C+(K+/K)(s_q-gamma_q g-a_q lambda_(q+3))R.

Indeed S_q+a_q T_(q+3)=s_q-gamma_q g-a_q lambda_(q+3), so the
derivatives of R cancel exactly. The commutator remains inside H_q A.
For m_q=-a_q lambda_q+s_q-gamma_q g,

    Bhat=Btilde+m_q A,
    Cbar=Chat+(K+/K)m_q R.

The equality |alpha_q|<=5/(2zeta) follows from q>=3. For any scalar
norm, the sum-norm maps (B,R)<->(Bhat,R) therefore have norms at most
1+5/(2zeta), uniformly in q. This proves the displayed enlarged-pair reconstruction. It controls neither R nor Cbar nor
the other coefficients of V. In particular replacing R by zero would
invalidate the calculation for a general later amplitude.

At a weighted sequence level the same map remains bounded if B and
its paired R both carry the weight rho^(q+3). It still provides no
estimate from kernel inputs to that enlarged state. The full-cutoff
investigation below retains this unpaid map explicitly.

There is a useful conditional sequence bound once the actual amplitudes
are controlled. On the accepted strict-slope family the full degree-q
support has |ell|<=mu(q). Since R_q^0=-K_q T_q A_q, its multiplier obeys

    ||R_q^0||_tau<=C_R q ||A_q||_tau,
    C_R=kappa^3 zeta(b+1/80)/8, q>=3.                       (6)

Indeed |K_q| kappa^2 mu(q)^2
=kappa^3 zeta q[b+1/(4(q+1)(q+2))]/8, and
(q+1)(q+2)>=20. Thus for any s>rho>0,

    sum_q rho^(q+3)||R_q^0||_tau
      <=C_R rho^3/[exp(1)log(s/rho)]
                                *sum_q s^q||A_q||_tau.     (7)

For every q, q exp(-q log(s/rho))<=1/[exp(1)log(s/rho)]; summing
proves (7) with a constant independent of the cutoff. This pays one
fixed radius loss for the residual coordinate, conditional on an
analytic amplitude bound. It is not iterated at every row. The latter
amplitude bound from all kernel inputs, and all remaining pure
coefficients of V, are still unpaid. This neither treats R as free nor
declares it small; it quantifies its relation to the actual A state.

# Part F. Signed analytic coordinate and first-wall reduction

## 1. Fixed objects and the complete two-residual block

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in R/(2pi Z), and g(theta)=epsilon cos(r theta),
where epsilon is real and r is a positive integer. Let a=a1 and a2 be
real, D=a2-eta a<0, b=-8D/(kappa^3 zeta),
mu(x)=sqrt(1/4+b(x+1)(x+2)), and

    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p,
    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)].

All indices p,q in amplitude matrices are positive multiples of three.
The exact original transverse PDE and walls are

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i),
    phi_1=0, phi_2=alpha, f_1=a t^4, f_2=a2 t^4+g t^5.

The variables z,w are independent complex variables; on the real plane
they are X+iY,X-iY. Fix an EXISTING admissible origin
n in {3,6,9,...} with mu(n) a positive integer and the strict slope
mu'(x)>=r/3+delta, delta>0,
for all x>=n. Every later admissible kernel input of both signs stays
in the full product of fact c3b12ad171482057.

Write the pure part of a complete formal solution as

    H=pi V=sum_(d>=n)(h_d^+ z^d+h_d^- w^d),
    C_d=h_d^++h_d^-, A_d=i(h_d^+-h_d^-).

At resonant d, A_d is the canonical harmonic amplitude because the
mixed-monomial inverse has no pure terms. At nonresonant d these are
just defined pure coefficient functions. No constant is present since
n>=3. The notation C_d here denotes a coefficient, not the polynomial
(z^d+w^d)/2; write mathsf C_d=(z^d+w^d)/2 and
H_d=(z^d-w^d)/(2i) for the harmonic polynomials. For any series
F=sum f_(u,v,ell)z^u w^v exp(iell theta), the coefficient norm used
below is ||F||_(rho,tau)=sum |f_(u,v,ell)|rho^(u+v)exp(tau|ell|).
For a scalar theta function, ||.||_tau is its weighted Fourier l1 norm.
The same definitions apply in other displayed transverse variables.

For one actual residual block put A=A_q, B=A_(q+3),
R=R_q^0, C=C_q^old, with R and C extracted from the SAME complete
older polynomial list using both walls and the full PDE. The clean
column coefficients give

    T_q A=-R/K_q,
    T_(q+3) B=Hcal_q A-S_q R/K_q-C/K_(q+3),                (1)

where

    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
      -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                          /[8(q+3)(q+1)(q+2)].

These formulas, including their finite off-compatibility extraction,
are proved in Part A of this proof (1)--(19). They are proved in Parts A--E of this same proof.

On an origin cone at a later degree, write G_q for division by T_q
ONLY at its strictly positive cone multipliers. Substitution in (1),
BEFORE taking absolute values, gives the complete transfer

    B=-G_(q+3){(Hcal_q G_q+S_q)R/K_q+C/K_(q+3)}.          (2)

If a free homogeneous amplitude is present, its contribution to A and
G_(q+3)Hcal_q A is added explicitly; G_q is never applied at that zero
mode. Formula (2) displays the complete correlated pair (R,C), rather
than making them independent inputs. For a single origin column the
origin equation has R=0, T_q A=0 and A=e^(i sigma mu(q)theta),
sigma in {+1,-1}; no inverse at that origin is required.

Let Dcal=diag(T_p), and define the complete raw matrix Braw by the
finite clean response U_(d,p) from the accepted recurrence, with every
resonant harmonic amplitude except its initial A_p set to zero and
with resonant residuals RETAINED. Thus

    V_d=sum_(p<=d)U_(d,p)A_p,
    Eraw=(Dcal-Braw)A.

Descending right division and replacement of each quotient times
T_p A_p by its ENTIRE earlier residual gives Bred. If Q is the actual
strictly lower quotient matrix from those row operations, then

    Eraw=(I-Q)Ered, Ered=(Dcal-Bred)A.                   (3)

This follows by induction over each finite row operation and preserves
operator order. Hence raw forcing Fraw and reduced forcing Fred obey
Fraw=(I-Q)Fred. On future rows after a fixed origin is split off,

    (Dcal-Braw_+)^(-1)fraw
       =(Dcal-Bred_+)^(-1)fred,
    fraw=(I-Q_+)fred.                                  (4)

All inverses in (4) are finite triangular cone inverses. The origin
column is included in fraw and fred; any term proportional to its
residual is zero because T_q A_q=0. A norm bound for I-Q is not being
asserted. The identity does not allow one to keep fraw unchanged while
replacing Braw by Bred.

For two successive steps from an origin p, the complete signed
amplitude at p+6 is

    G_(p+6){Bred_(p+6,p)+Hcal_(p+3)G_(p+3)Hcal_p}A_p.    (5)

Indeed Braw_(p+3,p)=Hcal_p+S_p T_p. Substitution of the ENTIRE
p+3 equation in Braw_(p+6,p+3) supplies S_(p+3)Hcal_p and its
older-load companions. Right division modulo T_p supplies precisely
Bred_(p+6,p). This is the direct gap-six path plus the two gap-three
paths, with intermediate Fourier sums performed before the norm.
For a later actual A_p the terms containing T_p A_p become its full
older forcing; they are not set to zero.

## 2. An exact analytic change of the EXISTING walls

Define two one-variable polynomial maps and their inverse germs by

    Phi_+(xi)=xi+i a xi^4, Phi_-(upsilon)=upsilon-i a upsilon^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1).

Set W(theta,xi,upsilon)=V(theta,Phi_+(xi),Phi_-(upsilon)).
The first original wall becomes xi=upsilon=t EXACTLY. This is a change
of coordinates on the same wall, not a new seed or a=0 model.
The second original wall is retained in the exact parametrization

    xi_2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    upsilon_2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).     (6)

It has leading terms

    xi_2=e^(i alpha)[t+iD t^4+i g t^5]+O(t^7),
    upsilon_2=e^(-i alpha)[t-iD t^4-i g t^5]+O(t^7),

because e^(3i alpha)=eta. The O(t^7) terms are NOT dropped: (6)
defines them all, with every power of g and its Fourier shifts.

The chain rule gives the complete transformed PDE

    4 W_(xi upsilon)+[A(xi,upsilon)+B(xi,upsilon)L]W=0,   (7)
    J_Phi=Phi_+'(xi)Phi_-'(upsilon),
    A=k^2 J_Phi,
    B=J_Phi[1-kappa(Phi_+(xi)+Phi_-(upsilon))/2]^(-2).

There are no omitted theta derivatives of Phi: a is constant. In
particular neither B nor the complete second wall in (6) is the old
a=0 operator. Their higher coefficients keep all dependence on a.

Separate-variable substitution preserves the mixed ideal (zw): a
monomial with both exponents positive still has both positive. Thus

    pi W=h^+(theta,Phi_+(xi))+h^-(theta,Phi_-(upsilon)),  (8)

where h^+(theta,z)=sum h_d^+ z^d and similarly for h^-.
Both pure outputs are controlled; no bound on just their difference
is substituted for (8). At the full formal level the inverse is the
same separate-variable substitution by Psi_+,Psi_-.

For the coefficient l1 norm at transverse radius s and angular strip
tau, (8) and the full substitution satisfy, at every finite cutoff N,

    ||W_<=N||_(s,tau)<=||V_<=N||_(s+|a|s^4,tau),
    ||pi W_<=N||_(s,tau)<=||pi V_<=N||_(s+|a|s^4,tau).  (9)

This follows by binomial expansion and the Banach-algebra convolution
inequality; degree never decreases, so discarded higher coefficients
cannot contribute to the cutoff. The same proof handles each canonical
column separately, with no constant depending on its origin q.

For an explicit inverse bound, choose u>0 with |a|u^3<1/4 and
0<s<=u-|a|u^4. The inverse series have nonnegative absolute majorant
P(s) solving P=s+|a|P^4, with P(s)<=u. One can establish convergence
without assuming an inverse-series formula: start P_0=s and iterate
P_(j+1)=s+|a|P_j^4. These have nonnegative coefficients, increase
coefficientwise, and remain <=u at s by induction. Each coefficient
stabilizes to the unique formal fixed-point coefficient. Monotone
summation therefore yields the convergent fixed-point series with
norm <=u. The signed inverse equation Psi=z-(+/-i a)Psi^4 has
absolute coefficients bounded by this series. Consequently

    ||V_<=N||_(s,tau)<=||W_<=N||_(u,tau),
    ||pi V_<=N||_(s,tau)<=||pi W_<=N||_(u,tau).          (10)

The analytic inverse exists on these discs: its formal identity with
Phi becomes an identity of absolutely convergent series. Moreover
|Phi_+'-1|<=4|a|u^3<1 and likewise for Phi_- on the u-disc;
integrating the derivative along a segment proves injectivity there.
The real slice is preserved since Phi_- is the conjugate of Phi_+.

Equations (9)--(10) are fixed-radius, cutoff-independent estimates.
Thus the target bound for BOTH pure canonical columns holds after
some fixed positive radius loss in the original coordinates if and
only if it does in these transformed coordinates. The input kernel
weights R^q exp(tau mu(q)) are unchanged. This is an equivalence of
the estimates, not a proof that either holds.

The formal input array itself is unchanged: substitution has identity
linear part, changes transverse degree only by multiples of three,
and changes no theta frequency. Each accepted origin cone is preserved
both forwards and backwards. The Fourier modes +/-mu(q) at degree q
still receive no contribution from lower origins by strict separation.
Thus all independent kernel coordinates of both signs survive exactly.

## 3. Exact all-order signed binomial coefficients

Let tilde h_d^+,tilde h_d^- be the pure coefficients of W. Equation
(8) gives the finite formula

    tilde h_d^+ = sum_(p+3j=d) binom(p,j)(i a)^j h_p^+,
    tilde h_d^- = sum_(p+3j=d) binom(p,j)(-i a)^j h_p^- . (11)

Here p>=1,j>=0 and binom(p,j)=0 for j>p. The inverse formula is

    h_d^+ = sum_(p+3j=d) (p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^- = sum_(p+3j=d) (p/d)binom(d+j-1,j)( i a)^j tilde h_p^- . (12)

For completeness, for Phi(t)=t(1+c t^3) and Psi=Phi^(-1), the
coefficient identity follows by a formal residue substitution:

    [z^d]Psi(z)^p
      =Res_t t^p Phi'(t)Phi(t)^(-d-1)dt
      =(p/d)Res_t t^(p-1)Phi(t)^(-d)dt
      =(p/d)[t^(d-p)](1+c t^3)^(-d).

The middle equality is the fact that the residue of the derivative
of t^p Phi(t)^(-d) is zero. Expanding the negative integer power
gives (12). Formal residue substitution for a tangent-to-identity
series can be checked first on Laurent monomials: only exponent -1
has nonzero residue, and for other exponents the substituted form is
an exact derivative. Every required coefficient is a finite sum.

Hence (11) and (12) are mutual finite triangular inverses. Products
of individual quartic edges are not the coefficients of this inverse;
the binomial sums and their signs are essential. The radius bounds
(9)--(10) control these complete sums even though their individual
coefficients contain arbitrarily high powers of the starting degree.

## 4. The exact cancellation of the cubic gap-six term

Use the complete clean responses U_(d,p), including all mixed PDE
terms, to express the resonant amplitudes of W as

    tilde A=M A, M_(p,p)=I.

This is a finite lower triangular differential-operator matrix at each
cutoff. It is defined on the FULL coefficient state by (11); it is
not an arbitrary-load analytic inverse. The original clean p column
has pure coefficients C_p=0, A_p=F and

    C_(p+3)=-a p F, A_(p+3)=0.

The first equality at p+3 follows directly from the first wall:
the only shifted trace is a partial_Y(F H_p)=a p F. The PDE source
there is -2kappa X(LF)H_p, which is odd under Y->-Y. The canonical
mixed inverse I commutes with interchange z<->w, so its particular
solution is also odd in Y and has value zero at v1=(1,0). The first
wall therefore fixes its pure cosine coefficient at -a p F; the
particular solution itself has no pure terms. Formula (11) then gives

    M_(p+3,p)=0,
    M_(p+6,p)=m_p I, m_p=a^2 p(p+7)/2.                  (13)

Indeed the j=1 contribution to tilde A_(p+6) is
-a(p+3)C_(p+3)=a^2 p(p+3)F, and the j=2 contribution is
-a^2 binom(p,2)A_p. Their sum is exactly m_p F. No equation
T_p F=0 was used in deriving (13).

Transform both the amplitude state and its entire reduced residual:

    tilde A=M A, tilde E=M Ered, tilde F=M Fred,
    tilde E=(Dcal-Bstar)tilde A,
    Bstar=([Dcal,M]+M Bred)M^(-1).                     (14)

All matrices in (14) are finite at cutoff; products keep their order.
It follows simply by inserting A=M^(-1)tilde A. It is an ALL-ORDER
identity, including all older columns and all forcing transformations.
Together with (3), the original residual is

    Eraw=(I-Q)M^(-1)tilde E.                            (15)

Because the first off-diagonal of M is zero, (13)--(14) imply

    Bstar_(p+3,p)=Hcal_p,
    Bstar_(p+6,p)=Bred_(p+6,p)+m_p(T_(p+6)-T_p)
       =Bred_(p+6,p)+3a^2 kappa^2 b p(p+7)(2p+9)I.      (16)

The extra term containing T_p A_p is NOT discarded: it is already
in M Ered on the left of (14) and in M Fred for nonzero forcing.
This is why (16) is valid on every actual later state, not only at a
homogeneous origin. Treating it as a change of A alone would miss the
covariant old-source term m_p Ered_p.

The complete gap-six cosine row has five shifts -2r,-r,0,r,2r.
Its zero-shift scalar is

    Z_p=Gphys_p+8epsilon^2 p(p+7)/[zeta^2(p+6)]
         [r^2+4k^2/(kappa^2(p+1))-4b(p+2)],
    Gphys_p=-6a^2 b kappa^2 p^3+O(p^2).                (17)

Its complete nonzero shifts, not only their principal terms, are the
finite rational formulas in the this proof's
Part D of this proof (C1)--(C4); those derive from the full ninth
residual (27)--(28) and eleven words of finite-algebra. Equation (16) adds
only the displayed scalar zero shift. It retains all four other
shifts and all g terms. Since

    3a^2 kappa^2 b p(p+7)(2p+9)
      =a^2 kappa^2 b(6p^3+69p^2+189p),                 (18)

the ENTIRE cubic scalar in (17) cancels exactly. This identifies a
specific signed coordinate cancellation of the term underlying the
full-row factorial absolute-path subfamily. It does not supply an
actual-field lower bound or a full analytic estimate.

The all-order formula (14), rather than removing a1 from the model,
is essential: higher rows retain the transformed PDE and every term
of the second wall (6). Uniform bounds for those rows and for the
complete two-component pure transfer remain to be proved.

## 5. A full first-wall solution operator with a signed integral estimate

The straight first wall permits an all-order grouping of the two
diagonal integrals. This section proves the grouping and estimate
internally for the complete PDE and first wall.

For one theta frequency ell, let

    c_ell(xi,upsilon)=A(xi,upsilon)
                 +kappa^2(1/4-ell^2)B(xi,upsilon),
    (R F)(xi,upsilon)=1/4 int_(upsilon)^xi ds int_0^upsilon dt F(s,t).

Integrals are coefficientwise polynomial antiderivatives initially.
Given a pure function h(theta,xi) vanishing at xi=0, there is exactly
one formal solution of (7) with W(theta,xi,0)=h(theta,xi) and
W(theta,t,t)=0. It is

    S_ell h_ell=sum_(j>=0)(-R c_ell)^j
                                      [h_ell(xi)-h_ell(upsilon)]. (19)

Indeed integrating (7) gives W=h(xi)+k(upsilon)-I(c W).
The first wall implies k(upsilon)=-h(upsilon)+I(c W)(upsilon,upsilon).
Subtracting these integrals BEFORE absolute values gives exactly
W=h(xi)-h(upsilon)-R(c W). The operator R increases total degree
by two and multiplication by c does not decrease it, so the formal
solution is unique by induction. Conversely (19) has the specified
pure plus trace and diagonal trace; differentiating twice gives (7).
This explicitly determines the OTHER pure coefficient as well.

The following positivity argument controls the complete signed
integral, despite its moving lower limit. Put x=xi-upsilon,y=upsilon,
and F#(x,y)=F(x+y,y). For nonnegative integers A0,B0,

    (R[(xi-upsilon)^A0 upsilon^B0])#
      =sum_(v=0)^A0 binom(A0,v)(A0-v)!B0!
          *x^(v+1)y^(A0-v+B0+1)
                         /[4(v+1)(A0-v+B0+1)!].        (20)

To verify it, substitute s=y+u,t=v0 and expand
(u+y-v0)^A0. The integral in v0 is
int_0^y (y-v0)^(A0-v)v0^B0 dv0
 =(A0-v)!B0! y^(A0-v+B0+1)/(A0-v+B0+1)!.
This last equality follows by repeated integration by parts; it is
valid also when either exponent is zero. Integration of u^v gives
x^(v+1)/(v+1). All coefficients in (20) are nonnegative.

Consequently, in x,y coefficients, R is a positive operator, and
coefficientwise absolute values of each term of (19) are dominated
by iterating R against |c_ell#| and

    sum_(p>=1)|h_(p,ell)|[(x+y)^p-y^p].

Fix rho>0 so small that, with t0=4rho,

    kappa(t0+|a|t0^4)<1.

Set

    J_rho=(1+4|a|t0^3)^2,
    B_rho=[1-kappa(t0+|a|t0^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)].          (21)

At x-radius3rho,y-radius rho, xi=x+y has coefficient norm4rho
and upsilon=y has norm rho. The Banach-algebra bounds in (7) therefore
give ||c_ell#||_(3rho,rho)<=M_ell. In particular |c_ell#|(x,y)<=M_ell
whenever x,y>=0, x<=3rho,y<=rho.

Consider the real triangle 0<=upsilon<=xi<=3rho with upsilon<=rho.
Every point (s,t) in the integration rectangle defining R at a point
of this triangle remains in the same triangle. Since the coefficient
majorants in x,y and their integrals are nonnegative there, replacing
|c_ell#| by M_ell at EACH point bounds the j-fold iterate by
M_ell^j times the j-fold constant-coefficient operator. This is a
pointwise domination on that entire triangle, proved by induction
on j. It does not assert coefficientwise domination by a constant.

For the constant-coefficient operator, xi^p-upsilon^p is antisymmetric
under interchange of xi and upsilon. Its double integral over a square
is zero; its ordinary mixed double integral is still antisymmetric.
It follows at every iterate that R^j=I^j on this input. Thus

    R^j(xi^p-upsilon^p)
      =[xi^(p+j)upsilon^j-xi^j upsilon^(p+j)]
                                      /[4^j j!(p+1)_j]. (22)

Equation (22) also follows directly from the mixed-monomial inverse.
It is nonnegative on the triangle. Evaluate the preceding majorant
at xi=3rho,upsilon=rho, that is x=2rho,y=rho. Finally, substitution
x=xi-upsilon,y=upsilon bounds the coefficient norm at equal original
radii rho by the x,y coefficient norm at 2rho,rho. This proves

    ||S_ell h_ell||_rho
      <=sum_(p>=1)|h_(p,ell)|(3rho)^p
          sum_(j>=0)(3 M_ell rho^2/4)^j/[j!(p+1)_j].     (23)

Every step also applies to finite truncations. In that case extend
the finite input polynomial in (19), bound its full output, and keep
only output degrees <=N. Those degrees agree with the original formal
solution because R increases degree. No constant depends on N or p.

The two-factorial bound (p+1)_j>=j!, together with
binom(2j,j)<=4^j, implies

    sum_j X^j/[j!(p+1)_j]<=exp(2sqrt(X)).

Define

    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

The square-root triangle inequality in (21) gives, for tau>Sigma_rho,

    ||S h||_(rho,tau-Sigma_rho)
                        <=C_rho ||h||_(3rho,tau).       (24)

This is an all-frequency analytic first-wall solution estimate for
the FULL transformed coefficient. It bounds W, both pure outputs and
all mixed coefficients at once. Termwise derivatives are legitimate
on smaller polydiscs/strips by their geometric/exponential margins.
Its inverse on this solution space is restriction W->W(xi,0), whose
coefficient norm is at most one at a fixed radius and strip.

There is a sharper version on the actual degree-frequency bandwidth.
Suppose h vanishes below n and |ell|<=mu(p) in its coefficient of xi^p.
Put beta=sqrt(b), c_b=3beta/2+1/2 and

    chi1_rho=3rho^2 J_rho kappa^2 B_rho b/4,
    D1_(rho,n)=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]
                                                        +2chi1_rho.

Using (p+1)_j>=(p+1)^j in (23) gives an exponential of
3 M_ell rho^2/[4(p+1)]. On the printed bandwidth this is at most
D1_(rho,n)+chi1_rho p. Also mu(p)<=beta p+c_b. Hence for tau>=0,

    ||S h||_(rho,tau)
      <=exp(D1_(rho,n)+c_b tau)
                  ||h||_(3rho exp(chi1_rho+beta tau),0). (25)

Thus a single pure axis function controls the entire first-wall/PDE
solution after one fixed radius loss. This does not say that the
canonical axis functions selected by the SECOND wall obey such a bound.

## 6. One exact scalar second-wall equation and the remaining columns

Keep the full parametrization (6) and define

    Bwall h=(S h)(theta,xi_2(theta,t),upsilon_2(theta,t)). (26)

Equations (19),(6),(26) define this operator to ALL orders. In expanded
form its first term is h(theta,xi_2)-h(theta,upsilon_2), and its remaining
terms are the entire signed sum

    sum_(j>=1)(-R c)^j[h(xi)-h(upsilon)]
                               evaluated at (xi_2,upsilon_2). (27)

In (27) each theta derivative acts before evaluation on the wall;
evaluation then contributes the exact g-dependent Fourier convolution.
No g coefficient, quotient, older column or residual has been removed.
The equation Bwall h=0 is equivalent to the original full two-wall
formal system via W=S h and V=W(Psi_+(z),Psi_-(w)). In particular
its complete formal kernel, with origin cones, is still parametrized
by every accepted kernel coordinate of both signs. This is a scalar
trace equation, not replacement of the two physical walls by one wall.

It is also a bounded analytic trace map with explicit losses. With
tau'=tau-Sigma_rho>0, require |a|rho^3<1/4 and choose s>0 such that

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.     (28)

The inverse-composition majorant from section2 gives
||xi_2||_(s,tau'),||upsilon_2||_(s,tau')<=rho. Substituting in (24)
therefore yields

    ||Bwall h||_(s,tau')<=C_rho ||h||_(3rho,tau).         (29)

The kernel of this bounded map in that input Banach space is closed.
This is a statement about a space of analytic axis data, not a fixed
L2 angular restriction bound and not surjectivity of its canonical
kernel-coordinate map.

Here is the precise unbounded/unknown family left by this reduction.
For each EXISTING admissible q and sigma in {+1,-1}, let

    h^(q,sigma)(theta,xi)
      =sum_(d>=q) tilde h_(d;q,sigma)^+(theta) xi^d

be the plus pure trace of the transformed ACCEPTED formal canonical
column. Equivalently it is the unique origin-cone solution of
Bwall h=0 with leading coefficient e^(i sigma mu(q)theta)/(2i), using
the normalized convention e^(i sigma mu(q)theta)H_q for each sign.
If the negative column is defined literally as the complex conjugate
of the positive column, the same real-polynomial H_q convention gives
the same displayed plus coefficient. Both sign channels are retained.
Its explicit original-coordinate coefficients are

    tilde h_(d;q,sigma)^+
       =sum_(p+3j=d)binom(p,j)(i a)^j h_(p;q,sigma)^+ .  (30)

The remaining target is fixed s0,R>0, tau>=tau'>=0 and C<infinity
such that, independently of q,sigma,N,

    sum_(d=q)^N s0^d ||tilde h_(d;q,sigma)^+||_(tau')
                            <=C R^q exp(tau mu(q)).      (31)

The exact one-wall estimate (24), or (25) on the bandwidth, and the
two-sided composition bounds (9)--(10) turn (31), with a sufficiently
small final output radius, into the requested bound for BOTH original
pure coefficients and the complete PDE/chart reconstruction. Conversely
the requested two-pure bound implies (31) after the forward loss in (9).
Therefore (31) is an equivalent, completely specified remaining column
problem up to fixed radius/strip losses. Boundedness of Bwall itself
does not prove (31); a bound on its kernel parametrization is needed.

At the finite reduced-state level, the gap-three and gap-six rows of
Bstar can both be bounded by constants times (p+1)^2 with all cosine
shifts, using (16)--(18) and Part D's full-row coefficient
bound. For example, if B2 is its explicit coefficient-sum constant,
the second-row constant may be increased to

    B2star=B2+258 a^2 kappa^2 b,

since 69p^2+189p<=258(p+1)^2. Its complete origin-cone two-strip
positive majorant consequently has generating function

    exp{(q+1) int_0^z
               (C1+C2star t)/(1-3C1 t-3C2star t^2) dt},
    C2star=B2star/[3kappa^2 delta sqrt(b)],
    3(C1 z+C2star z^2)<1.                              (32)

Here C1 is the first-row constant defined in Part D0.
Multiplying the comparison recurrence by z^j gives
zU'=(C1z+C2star z^2)[(q+1)U+3zU'], which verifies (32).
This two-strip estimate now permits GENERAL a1, not only a1=0.
It is still not the full operator: the rows Bstar_(p+3h,p), h>=3,
and their signed interaction in (26)--(31) have no uniform bound here.
No conclusion about actual seed convergence or divergence follows.

## 8. The exact threefold wall return and a limit of conformal straightening

There is a second useful all-order form of the remaining signed
operator. For fixed theta let t=t(theta,xi) be the formal/analytic
inverse of xi_2(theta,t) in (6), and put

    beta_wall(theta,xi)=upsilon_2(theta,t(theta,xi)),
    lambda_rot=e^(-2i alpha),
    (Cwall h)(theta,xi)=h(theta,beta_wall(theta,xi)).

The inverse t exists because partial_t xi_2(theta,0)=e^(i alpha)
is nonzero. It can also be obtained by contraction of its analytic
remainder, uniformly on any fixed smaller theta strip; this is a
reparametrization of the same second wall. Let

    Jwall h=[R(c S h)](theta,xi,beta_wall(theta,xi)),

where c=A+B L acts before evaluation, with exactly the ordering in
(19). The boundary equation is

    (I-Cwall)h=Jwall h.                                  (33)

Multiplying this entire operator equation by I+Cwall+Cwall^2 gives

    h(theta,xi)-h(theta,F_wall(theta,xi))
             =(I+Cwall+Cwall^2)Jwall h,
    F_wall=beta_wall o beta_wall o beta_wall.             (34)

Every composition is at the SAME theta, and the order of Jwall versus
Cwall is as printed. They are not commuted through theta derivatives
or through g. Thus (34) retains the full forcing transform. It is a
necessary consequence of (33); (33), not (34) alone, is the exact
scalar equation used in section6. Averaging can lose the two other
rotation characters, so no converse of this implication is asserted.

The leading geometry can be computed without truncating the definition
of either operator. Inverting the leading expansion in (6) gives

    beta_wall(theta,xi)
       =lambda_rot xi-2i eta D lambda_rot xi^4
                                      -2i g(theta)xi^5+O(xi^7),
    F_wall(theta,xi)=xi-6i eta D xi^4+O(xi^7).             (35)

For the cubic-root multiplier, the degree-four coefficient in the
third iterate is three times the degree-four coefficient times
lambda_rot^2. The degree-five contribution is multiplied by the sum
of the three cubic roots of unity and is zero. There is no degree-six
coefficient in beta_wall, and nonlinear interaction of two degree-four
terms first occurs at degree seven. These facts prove both formulas
in (35). In particular D<0 makes this return map nonidentity for
EVERY theta, with the full cosine wall still present in higher terms.

As a direct check against the accepted first-resonance equation, take
h=h_q(theta)xi^q+O(xi^(q+1)), q a positive multiple of three, and
assume it is the first nonzero coefficient of a compatible formal
solution. In (34) its first possible return term is

    6i eta D q h_q xi^(q+3).

Through degree q+3, the coefficient c is k^2+L+kappa(xi+upsilon)L
and the seed is h_q(xi^q-upsilon^q). The constant-potential integral
has zero trace on upsilon=lambda_rot xi because lambda_rot^q=1.
The curvature part of its trace is

    kappa(lambda_rot-lambda_rot^2)q Lh_q
                                     /[8(q+1)(q+2)] xi^(q+3).

This follows by integrating the four monomials of
(xi+upsilon)(xi^q-upsilon^q): their denominators are
4(q+2),8(q+1),8(q+1),4(q+2). The diagonal integral is zero
by antisymmetry. Since lambda_rot-lambda_rot^2=2i eta zeta, applying
I+Cwall+Cwall^2 at this degree multiplies the coefficient by three.
The resulting equality is

    L h_q=8D(q+1)(q+2)/(kappa zeta) h_q=lambda_q h_q.     (36)

Terms h_(q+1),h_(q+2) of a first compatible column are zero or the
already determined lower-order PDE correction as specified by the
accepted recurrence; more directly the pure coefficients at q+1 and
q+2 are zero by that recurrence. They cannot supply a missing term
to the displayed first return calculation. Thus (36) is consistent
with, and does not replace, all the other character equations in (33).

Formula (35) also refutes a tempting further coordinate shortcut.
There is NO invertible holomorphic transverse change preserving the
straight real first wall that sends this exact second wall to its
straight ray. To prove this, any such plus-coordinate germ chi can
be taken with real coefficients because it maps the first real wall
to itself; its minus-coordinate germ is then the same chi. The second
wall condition would imply

    chi(beta_wall(xi))=lambda_rot chi(xi).

Iterating three times gives chi(F_wall(xi))=chi(xi), so invertibility
would force F_wall=identity, contradicting its nonzero fourth-order
coefficient in (35). A simultaneous straightening by a general real
analytic map is not excluded; it would introduce mixed coordinate
derivatives and would need new control of both pure outputs.

The exact surviving question can therefore also be phrased as control
of the canonical solutions of the analytic composition/integral
equation (33) with the nontrivial return (34)--(35). Analyticity of its
coefficients and the bounded forward trace (29) alone do not bound
that formal kernel. Neither the parabolic return nor the prior
unsigned factorial path is used to claim actual divergence.

# Part G. Complete character Schur operator and all-order obstruction

## 1. Exact objects and the question

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), a,a2,epsilon real, r a positive integer, and

    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)), lambda=e^(-2i alpha).

Thus lambda is a primitive cube root of unity. The original equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,

with the two entire wall germs

    (z1,w1)=(t+i a t^4,t-i a t^4),
    (z2,w2)=(e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5)).

All series below vanish at transverse degree zero. Define

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    c=A+B L,
    A=k^2 Phi_+'(x)Phi_-'(y),
    B=Phi_+'(x)Phi_-'(y)
                [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) int_y^x ds int_0^y dt F(s,t),
    S h=sum_(j>=0)(-R c)^j[h(x)-h(y)].                  (1)

Part F of this proof establishes formal uniqueness,
the analytic estimate and both pure-coordinate bounds for (1). In
particular S h is the full first-wall solution, not a projected PDE
inverse. Each L in (1) acts before a wall evaluation.

For the exact second wall put

    xi2(t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2(t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    beta=ups2 o xi2^(-1),
    E h=(S h)(theta,z,beta(theta,z))
       =h(theta,z)-h(theta,beta(theta,z))
                     -[R(c S h)](theta,z,beta(theta,z)). (2)

The inverse of xi2 exists because xi2'(0)=e^(i alpha). Compositions
are at fixed theta; no theta derivative is commuted past an evaluation.
These are complete analytic formulas. Their lowest expansion is

    beta=lambda z-2i eta D lambda z^4-2i g z^5+O(z^7).  (3)

Thus E is EXACTLY the operator I-Cwall-Jwall in first-wall, with the
first coordinate parametrizing the same second wall. No averaged
return equation or altered residual is substituted for it. A check
with the original linear parameter is included at the end of section5.

For any degree p, let Pi_c retain its powers z^p with p=c modulo3,
c=0,1,2. Write Pi_perp=Pi_1+Pi_2 and

    C0 h=h(theta,lambda z), A0=I-C0, F=A0-E,
    A_perp^(-1) z^p=(1-lambda^p)^(-1)z^p, p notin3Z.

Every positive-degree coefficient of F comes from an integral of
degree cost at least2 or a wall displacement of degree cost at least3.
Thus F raises degree by at least2. A_perp^(-1) is only applied on the
two indicated characters; its multipliers have absolute value1/sqrt3.

## 2. Exact elimination, including an arbitrary complete forcing

Define the degree-raising formal operators

    N=A_perp^(-1) Pi_perp F Pi_perp,
    Q=sum_(j>=0)N^j A_perp^(-1) Pi_perp F Pi_0,
    U=sum_(j>=0)N^j A_perp^(-1) Pi_perp,
    H=Pi_0+Q.                                           (4)

Every coefficient in (4) is a finite sum: N raises degree by at least2.
The sums are formal identities, not assertions of bounded analytic
inverses. The range of Q and U is the nonresonant character subspace.

For the complete inhomogeneous equation E h=f, put a0=Pi_0 h.
Its two nonresonant equations have the unique solution

    Pi_perp h=Q a0+U f, h=H a0+U f.                      (5)

Indeed projection of (A0-F)h=f gives

    (I-N)Pi_perp h=A_perp^(-1)Pi_perp(F a0+f),

which has the finite triangular inverse in (4). Its remaining
equation is exactly

    ScrE a0=Pi_0 f+Pi_0 F U f,
    ScrE=Pi_0 E H=-Pi_0 F H.                            (6)

Conversely (5)--(6) imply all three projections of E h=f, hence that
entire equation. This is a full Schur equivalence, not a necessary
averaged equation. In particular the term Pi_0 F U f cannot be
deleted when an inherited residual is present. No angular inverse
or actual periodic kernel is divided in this character elimination.

## 3. The leading joint Euler/angular indicial operator

Let p be a positive multiple of3 and let v(theta) be arbitrary.
The degree-(p+2) term of R(k^2+L)[v(x^p-y^p)] at y=lambda x is

    (k^2+L)v *lambda(1-lambda^p)z^(p+2)/[4(p+1)]=0.

The degree-(p+3) term of the wall part of E(v z^p) is
2i eta D p v z^(p+3). The degree-one coefficient of c is
kappa(x+y)L. Integrating its four monomials gives the trace

    kappa(lambda-lambda^2)p Lv/[8(p+1)(p+2)] z^(p+3)
      =i eta kappa zeta p Lv/[4(p+1)(p+2)] z^(p+3).

For clarity, the four denominators are 4(p+2),8(p+1),8(p+1),
4(p+2); the square integral is zero because its integrand is
antisymmetric. The fourth-degree terms of Phi do not enter c below
degree3. There is no degree-one integral term or second integral
below degree4. Therefore

    [z^(p+3)]E(vz^p)=-gind_p T_p v,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gind(D_z)^(-1) z^(-3) ScrE,
    gind(D_z)z^p=gind_p z^p.                          (8)

The division z^(-3) is legitimate because ScrE on a resonant input
raises degree at least3. Its diagonal is the JOINT operator

    T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2).

Thus write

    ScrT=T(D_z,L)-Bscr,
    (Bscr a0)_d=sum_(p<d, p,d in3N)Bscr_(d,p)a0_p.      (9)

Equations (1)--(4),(6),(8) are a finite coefficient prescription for
EVERY entry in (9). They keep the complete transformed potential,
the full cosine wall, and all inherited terms of both characters.

On z^p exp(i ell theta), the diagonal multiplier is

    kappa^2[1/4+b(p+1)(p+2)-ell^2].                    (10)

It is not a scalar polynomial in p independent of the angular operator.
The angular second derivative survives in (10) at leading order.

## 4. The complete cone and later kernel coordinates

Now impose exactly the strict-slope assumptions of accepted fact
c3b12ad171482057: an existing n in3N, mu(n) a positive integer,
and mu'(x)>=r/3+delta for x>=n with delta>0. Let q>=n be ANY existing
admissible degree, with either sign sigma in {+1,-1}.

Every theta frequency shift comes from a factor of g in a wall map.
Counting one g factor with degree cost4 is valid in the full inverse
maps in (2): the inverse-series equation preserves this grading.
The factors involving a and a2 cost multiples of3. Integrations cost
at least2; theta differentiation changes no frequency. Composing
finite entries in (4) adds these costs. Thus an entry of ScrE with
total gap3(h+1) has at most floor(3(h+1)/4)<=h factors of g.
It follows that Bscr_(p+3h,p) shifts frequency by at most hr, h>=1.
The entry of H from degree p to degree d shifts by at most
r floor((d-p)/4), which is within r floor((d-p)/3).

The actual canonical columns and their cone uniqueness can be invoked
directly from c3b12ad171482057, after the invertible coordinate and
character transformations proved above. At d_j=q+3j, the resonant
column a_j has frequencies

    Omega_j={sigma mu(q)+t r: t integer, |t|<=j}.

For j>=1 every denominator that is actually inverted obeys

    kappa^2(mu(d_j)^2-ell^2)
        >=3kappa^2 delta j mu(d_j)
        >=3kappa^2 delta sqrt(b) j(d_j+1), ell in Omega_j. (11)

At the origin there is no inverse: T_q annihilates the leading
coefficient exp(i sigma mu(q)theta)/(2i). At a later admissible degree,
the two periodic zero modes lie outside every lower origin's cone.
Their forcing is zero before a canonical column sets their amplitudes
to zero. In the complete formal family their two coefficients are
independent parameters. Equation (5) never deletes either of them.
Since H has identity resonant part and Phi has identity linear part,
those origin coefficients retain exactly the convention of the
accepted formal product, with the displayed factor1/(2i) for a pure
plus trace.

The proof of (11) is also immediate from the accepted hypothesis:
mu(d_j)>=mu(q)+rj+3delta j while |ell|<=mu(q)+rj. The second factor
of the difference of squares is at least mu(d_j). The dependence on
j, the distance from the selected origin, is retained throughout.

## 5. An all-order obstruction to a quadratic raw Schur-row majorant

This is an obstruction for the EXACT operator (9), not for its
individual solutions. Fix any integer ell once and for all. For every
integer h>=1, as p tends to infinity through positive multiples of3,
the coefficient of exp(i ell theta) in
Bscr_(p+3h,p) exp(i ell theta) satisfies

    [same frequency] Bscr_(p+3h,p)
       =-4(-2i eta D)^(h+1)/[i eta kappa zeta(h+1)!]
                          *p^(h+2)+O_(h,ell)(p^(h+1)). (12)

All parameters, including the actual epsilon,r,a,a2,k,kappa, are
fixed in this limit. The constant may depend on h and ell. In
particular (12) is NOT a bound uniform as h grows, and no exchange
of the h and p limits is used. Its leading coefficient is nonzero
because D<0. Both full wall and PDE sources are still present.

Here is a finite-word proof that controls the whole coefficient,
including every nonresonant feedback path. Fix a total gap e. At
this gap, all expansions of (1)--(4) contain finitely many words.
Every coefficient of a transverse analytic multiplier is independent
of p. Every wall substitution uses a power of a germ z times a unit;
choosing v nonconstant factors from that unit contributes a falling
factorial polynomial of degree at most v in p. Each chosen factor
costs at least3 degrees. Its cost is at least4 if it contains g.
Higher quartic inverse coefficients have cost at least6 and still
count as only one selected factor in this binomial expansion.

Every application of R costs at least2 degrees and introduces an
O(1/p) factor for a fixed gap and fixed input frequency. To check
this without a pointwise estimate, integrate a monomial x^u y^v:
R gives two monomials with common denominator4(u+1)(v+1).
Their total degree before integration is p+O_e(1), so
(u+1)(v+1)>=u+v+1>=p-O_e(1). This argument also covers the pure
term produced by the moving lower limit. The number of monomials
at fixed gap is bounded independently of p. At an intermediate
theta frequency only O_e(1) shifts of the fixed ell can have
occurred, so every L multiplier is O_(e,ell)(1). Theta derivatives
of wall coefficients introduce factors depending on e,r,ell, not p.
This proves the stated O(1/p) loss for each R in a finite word.

For a total gap3s, a word involving at least one R therefore has
at most floor((3s-2)/3)=s-1 selected wall factors and an additional
negative power of p. It is O_(s,ell)(p^(s-2)), or smaller. A
geometric word containing a g factor has at most s-1 selected
factors, because one factor costs at least4. A word containing a
higher-cost quartic unit coefficient likewise has at most s-1
factors unless some other portion of the word carries positive
degree; the bound only improves in that case.

It remains to exclude p^s contributions from Schur feedback. A
pure geometry operator built only from quartic coefficients preserves
degree modulo3. Thus a word passing from Pi_0 into Pi_perp and back
must contain either an integral, a g-dependent coefficient, or at
least two non-multiple-of3 degree increments. The first two cases
have already lost at least one power of p. In the last case, if
the increments are e_i with sum e_i=3s, then
sum_i floor(e_i/3)<=s-1. Each A_perp^(-1) is a fixed nonzero
character multiplier and adds no power of p. Hence EVERY Q-feedback
word in Pi_0 E H is O_(s,ell)(p^(s-1)). These estimates apply after
all operator products and theta derivatives are put in their actual
order. They do not discard any word.

The only possible p^s term of [z^(p+3s)]ScrE(z^p exp(i ell theta))
therefore comes from the direct geometry h(z)-h(beta), choosing s times
the first quartic coefficient in beta/(lambda z) from (3). Since
lambda^p=1, it is

    -binom(p,s)(-2i eta D)^s exp(i ell theta).

It equals -(-2i eta D)^s p^s/s!+O_s(p^(s-1)). This argument also
shows that the leading term has no
nonzero angular shift. Multiplying by -gind_(p+3(s-1))^(-1) as
in (8) gives the off-diagonal coefficient of ScrT

    4(-2i eta D)^s p^(s+1)/[i eta kappa zeta s!]
                                 +O_(s,ell)(p^s).

Set s=h+1. The sign change in (9) proves (12). No numerical asymptotics or
special parameter instance is used.

Consequently, for this exact raw Schur operator there are NO constants
B,A>0 for which, for every p in3N,h>=1 and all trigonometric F with
support |ell|<=mu(p),

    ||Bscr_(p+3h,p)F||_tau
                     <=B A^h(p+1)^2||F||_tau.           (13)

To prove the failure, fix any h>=1 and take F=exp(i ell theta)
with a single fixed ell, and let p grow. That input is in the printed
bandwidth for every sufficiently large p. The norm of the whole
output is at least its same-frequency coefficient times exp(tau|ell|).
The nonzero p^(h+2) term contradicts (13). This is an infinite
family of actual rows with increasing degree, not an extrapolation
from a finite number of strips. The test does not choose a new seed,
root or physical mode: one may keep ell=sigma mu(q) of ANY already
existing canonical origin fixed. It belongs to that origin's
reachable cone at every later resonant degree.

The conclusion does not say that these single-mode old states are
independently attainable by a compatible canonical column. It refutes
only the operator norm estimate (13) on the stated full cone spaces.
In particular (12) is not a lower bound for a canonical coefficient
and does not establish divergence of any seed.

For a useful residual-parameter check, set

    x_lin(z)=xi2(e^(-i alpha)z),
    y_lin(z)=ups2(e^(-i alpha)z),
    E_lin h=(S h)(theta,x_lin(z),y_lin(z)).

Then E_lin=C_(x_lin) E EXACTLY, where C_(x_lin) composes the entire
output, including any forcing, with x_lin. Both x_lin and its inverse
are analytic tangent-to-identity maps with fixed-radius composition
bounds. Their initial terms are

    x_lin=z+i eta D z^4+O(z^5),
    y_lin=lambda z-i eta D lambda z^4+O(z^5).

Repeat the same three-character elimination and normalization for
E_lin. At every gap6m, m>=1, its resulting Bscr_lin has

    [same frequency] Bscr_lin_(p+6m,p)
       =8(-1)^m D^(2m+1)p^(2m+2)/[kappa zeta(2m+1)!]
                                 +O_(m,ell)(p^(2m+1)). (12a)

The direct geometric highest term is now
binom(p,s)[(i eta D)^s-(-i eta D)^s]; it is nonzero for s=2m+1.
All the feedback bounds just proved are unchanged. Thus the raw
quadratic-row obstruction also survives the original LINEAR wall
parameter on an infinite family of gaps. Equations(12) and(12a)
are not equated: the full residual composition changes the operator
coefficients. Both leave the actual canonical kernel unchanged.

There is a further precise structural consequence. The normalized
ScrT itself cannot be represented as a finite sum

    sum_(u+v<=M) a_(u,v)(theta,z) D_z^u partial_theta^v,  (12b)

with a fixed finite M and coefficients analytic in z at zero (and
smooth in theta). To prove this, fix ell and compare a single output
Fourier coefficient at degree p+3h. In (12b) that coefficient is a
polynomial in p of degree at most M, because the z^(3h) coefficient
of each a_(u,v) is independent of p and partial_theta^v acts on the
fixed input frequency. Formula(12), for h+2>M, contradicts this.
The same conclusion holds if only powers of z^3 are used in the
coefficient functions. This rules out treating this exact Schur
operator as a finite-order analytic Fuchsian PDE without a further
operator transformation. It does not rule out such a transformation,
and supplies no information about its boundedness.

## 6. Why residual covariance still matters after Schur elimination

At every finite cutoff, each entry Bscr_(d,p) is a finite angular
differential operator. Right division by T_p gives

    P=Q_p T_p+Rem_p(P), order Rem_p(P)<=1,

because the leading coefficient of T_p in partial_theta is the
nonzero constant kappa^2. Descending substitution of Q_p times the
ENTIRE earlier equation gives a reduced triangular matrix Bscr_red.
Writing its actual quotient matrix as Z gives the exact identity

    (diag(T)-Bscr)a0=(I-Z)(diag(T)-Bscr_red)a0.          (14)

This identity follows from the finite row operations and can be
reversed. The forcing also transforms by I-Z. Neither Z nor its
inverse has been shown bounded on an analytic sequence space.
The high powers in (12) can move through (14) into correlated older
rows; (12) does not prove the same growth for Bscr_red.

There are now three distinct operations: first-wall coordinate change,
character Schur elimination, and residual row reduction. All are exact
formally. Only the first-wall coordinate change and the forward S map
currently have cutoff-independent analytic norm bounds. The raw
all-gap envelope(13) is false, whereas an appropriate fully reduced
envelope or a signed resolvent bound remains unproved.

## 7. The exact remaining signed column norm

For an existing origin(q,sigma), define on the accepted cones

    K_(j,i)=T_(q+3j)^(-1)Bscr_(q+3j,q+3i), 0<=i<j.

The inverse uses precisely (11). Let e_(q,sigma) have only its origin
coefficient exp(i sigma mu(q)theta)/(2i). At a finite cutoff the
complete plus-axis column is EXACTLY

    h^(q,sigma)=H (I-K)^(-1)e_(q,sigma).                (15)

The finite sum (I-K)^(-1 includes every inherited-degree path and
all intermediate Fourier indices. Its angular differential products
are ordered, and the two nonresonant character outputs in H remain.
There is no estimate of H on arbitrary resonant data in this proof.

With ||u||_tau=sum_ell|u_hat(ell)|exp(tau|ell|), the still-uncontrolled
bound is fixed s0,R>0, tau>=tau'>=0 and C<infinity such that

    sup_(q,sigma,N) [R^q exp(tau mu(q))]^(-1)
       sum_(d=q)^N s0^d
       ||[H(I-K)^(-1)e_(q,sigma)]_d||_(tau') <= C.       (16)

All suprema range only over EXISTING admissible q, both signs and
finite cutoffs. Equation(16) is exactly first-wall equation(31), now
with an explicit unaveraged all-character Schur representation. Its
validity would control both original pure traces and the full field
by the already proved first-wall synthesis and coordinate bounds.
Conversely those full pure bounds imply(16) after fixed radius loss.

The obstruction(12)--(13) explains why the diagonal spectrum plus
analyticity of the exact coefficients cannot close(16) by an unsigned
quadratic raw-row estimate. It does not settle(16), a reduced version
of(13), or actual-field convergence/divergence. A further all-order
signed cancellation or a bound for a genuinely adapted complete state
is the remaining requirement.

# Part H. Independent algebraic check inside this author proof

## Independent handwritten check of the a1-squared cubic coefficient

This checks the relevant part of this proof's finite background
formula without new computation. Put a=a1, a2=eta a+D,
D=-kappa^3 zeta b/8, P_j=p+j, U=P1 P2. In the complete ninth residual
B_p(lambda_p), the a^2 contribution in beta1 lambda_p is

    zeta kappa p lambda_p a^2
       [(p^2+9p+22)/(8P4 P5)-P3/(16P1)].

The a^2 contribution in beta0 is

    -D a^2 p(p^2+13p+10)/2.

The apparent a^3 coefficient vanishes exactly:
2P1 P8-3P2 P3+(p-2)(p-1)=0. No other beta coefficient has an a^2 term.
Substitute lambda_p=-kappa^2 b U, combine the two displayed a^2 terms,
and use p^2+9p+22=P4 P5+2. The exact result is

    [a^2]B_p(lambda_p)
      =zeta kappa^3 b p(p+1)/4 [3-P2/(P4 P5)].

Multiplication by -8P7 P8/(kappa zeta P6) gives

    -2kappa^2 b p(p+1)P7 P8/P6 [3-P2/(P4 P5)].

Its leading coefficient is -6kappa^2 b p^3, and its quadratic
coefficient is -58kappa^2 b p^2. The a^2 coefficient from the actual
reconstruction (s_(p+3)-a_(p+3)lambda_p) f_p is exactly

    -12kappa^2 b p(5p^2+30p+37)(5p^2+60p+172)/(P6 P4 P5).

It is O(p^2), with quadratic coefficient -300kappa^2 b. Thus the
whole a^2 scalar has cubic -6 and quadratic -358, agreeing with the
continuing complete-row formula(C7). The coordinate correction adds
6p^3+69p^2+189p and leaves quadratic -289, rather than setting the
whole background to zero. Constants/linear-a terms and all cosine
terms remain in the original full extractor and coefficient table;
no new finite computation was run or required for this check.

# Completion of the norm equivalence in the statement

The positive-degree full formal kernel is unchanged by the inverse
coordinate substitutions of Part F and by the exact character identities
of Part G. At an origin (q,sigma), the coefficient of the pure plus
axis is exp(i sigma mu(q)theta)/(2i). Lower origins cannot contribute
to either new periodic kernel frequency by fact c3b12ad171482057.
Thus Part G's formula (15) is the exact canonical column with this
normalization, including both later nonresonant pure components and
every signed inherited path.

If the bound in the statement's (21) holds, choose the output rho
small enough that Part F's (25) uses at most the available input
radius s0, with any smaller desired nonnegative output strip. It
bounds the entire W column. Apply the inverse composition bound
of Part F (10) to obtain the entire V column at a further fixed
positive radius. This also bounds both original pure axes.
Conversely a bound for both original pure columns gives the plus
trace of W by Part F (9). All radius and strip losses are chosen
once, independently of q,sigma and the finite cutoff. The same
argument applies when the starting output strip is zero, by using
the bandwidth version (25), not an invalid negative strip width.

For any finite array c_(q,sigma), the triangle inequality bounds
the output norm of the sum by the sum of the input weights times
the supremum of its normalized column norms. Testing one nonzero
input coordinate gives equality for the operator norm. Every
fixed output cutoff depends on only finitely many origins, so the
argument applies to the full coefficientwise product without
assuming A_n infinite or discarding either sign.

No uniform bound for that supremum has been established in this
proof. Part G disproves only its stated raw quadratic-row
sufficient estimate, and the first two transformed strips of
Part F do not bound the omitted higher gaps. All original
walls, PDE sources, angular equations and homogeneous kernels
remain present throughout.

## intuition
Straightening the existing first wall preserves both pure axes and reveals signed source covariance. A positive triangular integral controls the full first-wall solution. Exact three-character elimination identifies the remaining joint indicial operator and an all-order obstruction to quadratic raw-row majorants, while retaining the unresolved complete signed canonical-column norm.

exec
/bin/bash -lc 'cat ../fact_graph/facts/acf7acdfa8c9fb8b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: acf7acdfa8c9fb8b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

## proof
### A. Formal synthesis and exact all-order wall constraints

On every monomial 4 partial_z partial_w I is the identity. Each K_ell
raises BOTH exponents by at least one. Its j-th iterate raises total
degree at least 2j. Hence every coefficient in (1) is a finite sum,
with only finitely many angular derivatives of smooth coefficients.
The geometric-series identity gives V=H-I(c V), frequency by frequency.
The pure projection of the second term is zero. Applying 4partial_z
partial_w and using partial_z partial_w H=0 proves P V=0.
Conversely, integrating P V=0 gives V=pi V-I(c V); coefficient
induction gives the unique solution (1). No analytic convergence has
been invoked here.

For explicit coefficient use, write v_(a,b,ell) for the coefficient of
z^a w^b exp(iell theta). The pure coefficients are prescribed by H.
For A,B>=1 the mixed coefficients obey

 4AB v_(A,B,ell)=-k^2 v_(A-1,B-1,ell)
 -kappa^2(1/4-ell^2)
  *sum_(u=0)^(A-1)sum_(v=0)^(B-1)
   (u+v+1)binom(u+v,u)(kappa/2)^(u+v)
        v_(A-1-u,B-1-v,ell).                           (9)

The index v in these finite sums is an integer, while v with a tuple
subscript denotes the series coefficient. Formula (9) comes from
(1-t)^(-2)=sum_(h>=0)(h+1)t^h and the binomial expansion of (z+w)^h.
Each right-hand coefficient has smaller total degree.

For nonnegative integers a,b,p define

 E_(a,b,p)=i^p sum_(h=0)^p (-1)^(p-h)binom(a,h)binom(b,p-h),

with binomial coefficients zero outside their integer range. Put
v_(a,b)(theta)=sum_ell v_(a,b,ell)exp(iell theta). The COMPLETE
coefficient of t^N on wall i is

 sum_(a,b,p,u: a+b+3p+u=N, 0<=u<=p<=a+b)
  e^(i(a-b)phi_i) E_(a,b,p)binom(p,u)
             a_i^(p-u)g_i(theta)^u v_(a,b)(theta).       (10)

It must equal zero for every N>=0 and both i. The convention 0^0=1
in polynomial expansions is used. To verify (10), substitute the wall
in z^a w^b, factor t^(a+b), and expand
(1+i f_i/t)^a(1-i f_i/t)^b. The coefficient of (f_i/t)^p is E_(a,b,p),
and (f_i/t)^p=sum_(u=0)^p binom(p,u)a_i^(p-u)g_i^u t^(3p+u).
Every sum is finite at a fixed N. For i=2 the coefficient of exp(iell theta)
in g^u v_(a,b) is exactly

 (epsilon/2)^u sum_(h=0)^u binom(u,h)
                      v_(a,b,ell-(u-2h)r).

For i=1 only u=0 contributes. Thus (9)-(10) explicitly retain every
Fourier convolution, repeated wall displacement, and transverse order.
They are not equations with arbitrary independently prescribed forcing.

Because (9) is the same full PDE recursion, and (10) is the same full
wall extraction, their harmonic decomposition is exactly the triangular
system in fact c3b12ad171482057, proof (P2)-(P9). In particular its
resonant degree l+3 equation retains

 K_l T_l A_l=-R_l^0,
 K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)],
 T_l=kappa^2(partial_theta^2+mu(l)^2),

with the entire residual and all actual zero-mode compatibility equations.
This comparison uses the accepted fact in its stated strict-cone setting;
the general formal equivalence of (9)-(10) does not require that setting.

### B. The two-factorial estimate for the full variable coefficient

For a fixed frequency ell and rho<1/kappa, absolute coefficient summation
gives exactly

 ||(1-kappa(z+w)/2)^(-2)||_rho
   =sum_(h>=0)(h+1)(kappa rho)^h=A_rho.

Consequently ||c_ell||_rho<=M_ell, where
M_ell=k^2+kappa^2(ell^2+1/4)A_rho.

Consider a coefficient convolution path starting from z^a w^b and
using j factors of c_ell. Multiplication adds nonnegative exponents.
Before the h-th integration the exponents are at least a+h-1 and
b+h-1. The product of integration denominators is therefore at least
4^j(a+1)_j(b+1)_j, where (s)_j=s(s+1)...(s+j-1), with (s)_0=1.
Take absolute coefficients, sum over all j coefficient choices of c_ell,
and use their product l1 norm M_ell^j. This proves

 ||K_ell^j(z^a w^b)||_rho
 <=rho^(a+b)(M_ell rho^2/4)^j/[(a+1)_j(b+1)_j].       (11)

For arbitrary H_ell, since each rising factorial is at least j!,

 ||K_ell^j H_ell||_rho
 <=(M_ell rho^2)^j ||H_ell||_rho/[4^j(j!)^2].          (12)

The inequality binom(2j,j)<=4^j gives
sum_(j>=0) x^(2j)/[4^j(j!)^2]<=cosh(x)<=exp(x).
Also, by squaring or the triangle inequality for square roots of
nonnegative sums,

 rho sqrt(M_ell)<=k rho+sigma_rho/2+sigma_rho|ell|.

Sum (12) first in j, then in ell after multiplying by
exp((tau-sigma_rho)|ell|). This proves (2).

For each fixed ell the series converges absolutely at rho and satisfies
its integrated equation. Summing in ell is absolutely convergent by (2).
On any smaller theta strip multiplication of coefficients by ell or
ell^2 is bounded by a constant times the lost exponential margin; on
any smaller transverse polydisc the factors a,b,ab from derivatives
are bounded by the lost geometric margin. This justifies all first
and second derivatives term by term and the original PDE, without
interchanging any nonconvergent differentiated series. Multiplication
by c is analytic because kappa rho<1.

If V is already holomorphic along the full compact circle, select a
smaller uniform strip and polydisc on which it is bounded. Cauchy
coefficient formulas give geometric Taylor bounds and exponential
Fourier bounds from still larger radii and strip width. Their sums are
finite after a further reduction. The coefficient projection pi has
norm at most one. Hence pi V is analytic in this sense. Conversely,
finite pure-data norm at some positive radii and strip implies (2) at
a smaller rho for which sigma_rho is less than that strip width.
This proves the germ equivalence, including existence of positive
output margins.

The coefficient norm is a Banach algebra: convolution and
exp(tau|ell_1+ell_2|)<=exp(tau|ell_1|)exp(tau|ell_2|) give the norm
product inequality by absolute summation. At (s,tau'), each of z_i,w_i
has norm at most the corresponding left side of (3), because
||cos(r theta)||_(tau')=exp(r tau'). Thus the substituted monomial has
norm at most rho^(a+b). Summing proves (4). The wall maps are linear
and bounded in H for fixed geometry; their common kernel is closed.
Absolute convergence and (9)-(10) prove both analytic and formal
kernel equivalences. Composing first and differentiating later on
smaller domains is legitimate by the same margin estimates. No
Cauchy theorem for a two-wall boundary-value problem is being assumed.

### C. Reachable bandwidth from the accepted complete classification

Use fact c3b12ad171482057 with exactly the hypotheses in assertion 3.
It represents every compatible formal series above n as a
coefficientwise sum of both normalized seeds starting at admissible
orders q>=n. The degree d coefficient of a seed starting at q<=d is
supported at frequencies satisfying

 |ell|<=mu(q)+r floor((d-q)/3)
       <=mu(q)+(r/3)(d-q)
       <=mu(d)-delta(d-q)<=mu(d).

The penultimate inequality is the integral of the printed derivative
hypothesis over [q,d]. Only finitely many q contribute at any given d.
This proves (5), for arbitrary seed arrays and both independent complex
sign channels. Projection to pure monomials cannot enlarge support.
No seed is assumed to converge in this argument.

To improve synthesis on this support, start with a pure monomial of
degree q>=n. In (11) its denominators are j!(q+1)_j. Since
(q+1)_j>=(q+1)^j, absolute summation in j now gives

 sum_j ||K_ell^j z^q||_rho
 <=rho^q exp(M_ell rho^2/[4(q+1)]),                     (13)

and the identical bound for w^q. On |ell|<=mu(q),

 M_ell rho^2/[4(q+1)]
 <=k^2 rho^2/[4(q+1)]
   +sigma_rho^2[1/(8(q+1))+b(q+2)/4]
 <=D_(rho,n)+chi_rho q.                               (14)

Furthermore mu(q)^2=b(q+3/2)^2+(1-b)/4 implies
mu(q)<=beta q+c_b. Multiplying (13) by exp(tau|ell|), using (14),
and summing over all pure degrees and frequencies proves (6).
The argument is uniform for every partial sum of the input data and
all integrations. Its infinite limit follows from the finite right
side. In particular H needs only a finite norm at tau=0. This stronger
estimate is obtained from the correlated degree/frequency support of
the reachable data; it is not available for arbitrary analytic zero-wall
loads in the different projected inverse of the round10 counterexample.

### D. Elementary arc interpolation and full-circle analytic lifting

We prove the needed interpolation inequality explicitly. Let
p(theta)=sum_(ell=-N)^N p_ell exp(iell theta) be any trigonometric
polynomial of degree N>=1. Rotate J to start at theta_0 and take
m+1 points theta_j=theta_0+j L/m, j=0,...,m, where m=2N.
The polynomial P(z)=sum_(ell=-N)^N p_ell z^(ell+N) has degree at most m,
and |P(exp(i theta))|=|p(theta)| on the real circle.

For distinct j,h, since |theta_j-theta_h|<=L<=pi,

 |exp(i theta_j)-exp(i theta_h)|
 =2sin(|j-h|L/(2m))>=(2L/(pi m))|j-h|.

Lagrange interpolation at these distinct nodes yields, for |z|=1,

 |P(z)|<=sup_J|p| sum_(j=0)^m
   2^m/[(2L/(pi m))^m j!(m-j)!]
 =sup_J|p| (pi m/L)^m 2^m/m!
 <=sup_J|p| (2pi exp(1)/L)^m.                          (15)

For the last inequality, log(m!)=sum_(h=1)^m log h is at least
integral_1^m log t dt=m log m-m+1, so m!>=(m/exp(1))^m.
Every Fourier coefficient is the normalized integral of p against a
unit-modulus exponential. Hence

 sum |p_ell|<=(2N+1) A_J^(2N) sup_J |p|.               (16)

For N=0 the same inequality holds with both factors equal to one.
No theorem on restriction of an infinite angular space is invoked.

Apply (16) to h_d^+ and h_d^- with N=floor(mu(d)). By (5), these
are trigonometric polynomials even if the complete formal series
itself diverges. Their combined coefficient l1 norm h_d satisfies

 h_d<=M A_J^(2c_b)(2beta d+2c_b+1)(Q_J/R)^d.           (17)

Here A_J>1, N<=beta d+c_b, and (7) was used. Thus for any t<R/Q_J,
putting y=Q_J t/R gives

 ||H||_(t,0)<=M A_J^(2c_b)y^n
 [(2beta n+2c_b+1)/(1-y)+2beta y/(1-y)^2].             (18)

This follows by summing the geometric series and its derivative for
d>=n. Choose t=rho exp(chi_rho+beta tau) and combine (18) with (6).
This proves (8). For any fixed finite tau>0, chi_rho tends to zero
as rho tends to zero, so x<1 is possible. The series therefore
represents a joint holomorphic PDE germ on the entire circle and has
both complete wall traces by the formal/analytic equivalence already
proved.

A bounded pure-data holomorphic representative on an arc and a
transverse polydisc of radius R_0 gives, by the one-variable Cauchy
coefficient formula, (7) for a smaller closed arc and any R<R_0,
with a finite M. A bounded full PDE representative gives the same
bound for its axis restrictions and hence pure coefficients. The
constructed global germ has the identical Taylor coefficients there;
uniqueness of convergent power series proves equality on their common
polydisc. Finally two analytic fields agreeing on a nonempty open
subset of a connected common fluid sector agree throughout that sector:
the set of points with a zero germ of their difference is nonempty,
open, and relatively closed, the last assertion following from the
convergent Taylor series at any limit point. Connectedness completes
this elementary analytic identity argument. This statement uses only
the specified common sector and never crosses an unavailable fluid
branch.

### E. Positive-measure interpolation and the convergence dichotomy

Let E be compact, lie in an interval [a,a+pi], and have positive measure
L_E. Its distribution function F(t)=|E intersect [a,t]| is continuous
and satisfies |F(t)-F(s)|<=|t-s|. For each m>=1 choose m+1 points
theta_j in E with F(theta_j)=j L_E/m, j=0,...,m. For j=0,m use an
endpoint of E; for intermediate j continuity gives a point, and if it
lies in a complementary interval choose an endpoint of that interval.
The closedness of E ensures those chosen endpoints lie in E. These
points obey theta_h-theta_j>=(h-j)L_E/m whenever h>j.

Use these nodes instead of equally spaced nodes in (15). Their chord
separations are at least (2L_E/(pi m))|h-j| because they lie in a
semicircle. The entire calculation (15)-(16) remains valid with L_E
in place of L and sup_E in place of sup_J. With (7) over E, the
calculations (17)-(18) and (8) follow without any further change.

For the pointwise assertion set

 E_j={theta in T: |h_d^+(theta)|+|h_d^-(theta)|<=j^(d+1)
                         for every integer d>=n}, j=1,2,... .

Each E_j is closed, because every coefficient is a continuous
trigonometric polynomial and the displayed condition is a countable
intersection of closed conditions. Furthermore C(H)=union_(j>=1)E_j.
One inclusion follows by comparison with a geometric series. For the
other, positive radii of both scalar series give an exponential bound
on their coefficients; increase a positive integer j to dominate that
bound and all finitely many initial coefficients. The sum then obeys
j^(d+1) at every d. This also proves measurability.

If C(H) has positive measure, some E_j has positive measure. Cover the
circle by two closed semicircles and intersect E_j with one having
positive measure. This produces a compact E of the required form,
on which (7) holds with M=2j and R=1/j: each of the two
suprema is at most j^(d+1), so their sum is at most 2j^(d+1). The measurable-set version
of (8) gives the full-circle analytic germ. Conversely a full-circle
analytic germ gives uniform exponential bounds for its pure coefficients
at all real angles by Cauchy's formula, so C(H)=T. These two implications
establish the dichotomy.

## intuition
Double integration raises both characteristic exponents, permitting full analytic PDE synthesis. The exact wall kernel then inherits degree-linear angular bandwidth from the verified full formal classification. Interpolation on a positive-measure angular set converts pointwise convergence into exponential coefficient control and therefore a joint full-circle analytic germ, with explicit radius loss.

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

exec
/bin/bash -lc 'rg --files /home/ddd/src/Pharos/agents/contracts .agents -g verifier.md -g SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/verifier.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "rg -n '"'^##|''^###|Do not cite|withdrawn'"' ../fact_graph/facts/c3b12ad171482057.md ../fact_graph/facts/652aba28e912217b.md ../fact_graph/facts/acf7acdfa8c9fb8b.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:5:## Stage05 initial actual control06:45UTC
../expert_guidance/GUIDANCE.md:8:## Stage05 content decision, actual07:42UTC
../expert_guidance/GUIDANCE.md:16:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
../expert_guidance/GUIDANCE.md:70:## Current19:18UTC control update (supersedes earlier live statuses above)
../expert_guidance/GUIDANCE.md:86:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
../expert_guidance/GUIDANCE.md:100:## Actual interruption state
../expert_guidance/GUIDANCE.md:103:## Account choice resolved — same-stage recovery
../expert_guidance/GUIDANCE.md:106:## Source correction received in resumed main, 2026-10-11
../expert_guidance/GUIDANCE.md:109:## Response-commutator caution, 2026-10-11T06:53Z
../expert_guidance/GUIDANCE.md:112:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
../expert_guidance/GUIDANCE.md:116:## Operator status steering07:32UTC
../expert_guidance/GUIDANCE.md:119:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
../expert_guidance/GUIDANCE.md:124:## Stage04 live19:43 allocation
../fact_graph/facts/c3b12ad171482057.md:10:## statement
../fact_graph/facts/c3b12ad171482057.md:123:## proof
../fact_graph/facts/c3b12ad171482057.md:126:## 1. Canonical transverse inversion and both wall equations
../fact_graph/facts/c3b12ad171482057.md:162:## 2. The complete triangular block
../fact_graph/facts/c3b12ad171482057.md:215:## 3. Support induction and all actual kernels
../fact_graph/facts/c3b12ad171482057.md:266:## 4. A simultaneous coefficient majorant
../fact_graph/facts/c3b12ad171482057.md:318:## 5. Closing a factorial bound
../fact_graph/facts/c3b12ad171482057.md:421:## 6. Completeness of the formal seed family and a conditional divergence
../fact_graph/facts/c3b12ad171482057.md:486:## 7. Scope and the formal conditional consequence
../fact_graph/facts/c3b12ad171482057.md:505:## intuition
../fact_graph/facts/acf7acdfa8c9fb8b.md:10:## statement
../fact_graph/facts/acf7acdfa8c9fb8b.md:178:## proof
../fact_graph/facts/acf7acdfa8c9fb8b.md:179:### A. Formal synthesis and exact all-order wall constraints
../fact_graph/facts/acf7acdfa8c9fb8b.md:247:### B. The two-factorial estimate for the full variable coefficient
../fact_graph/facts/acf7acdfa8c9fb8b.md:317:### C. Reachable bandwidth from the accepted complete classification
../fact_graph/facts/acf7acdfa8c9fb8b.md:359:### D. Elementary arc interpolation and full-circle analytic lifting
../fact_graph/facts/acf7acdfa8c9fb8b.md:426:### E. Positive-measure interpolation and the convergence dichotomy
../fact_graph/facts/acf7acdfa8c9fb8b.md:467:## intuition
../fact_graph/facts/652aba28e912217b.md:10:## statement
../fact_graph/facts/652aba28e912217b.md:338:## proof
../fact_graph/facts/652aba28e912217b.md:375:## 1. Definitions and the complete finite state
../fact_graph/facts/652aba28e912217b.md:439:## 2. Direct off-compatibility check of the clean column
../fact_graph/facts/652aba28e912217b.md:556:## 3. The two actual rows and exactly what their transform cancels
../fact_graph/facts/652aba28e912217b.md:620:## 4. Every older harmonic column, with its actual coefficient
../fact_graph/facts/652aba28e912217b.md:819:## 1. Direct proof of the eighth-derivative inherited term
../fact_graph/facts/652aba28e912217b.md:884:## 2. Direct proof of all three highest fifth-wall words
../fact_graph/facts/652aba28e912217b.md:934:## 3. Elimination on the WHOLE inherited compatible state
../fact_graph/facts/652aba28e912217b.md:1035:## 4. The first surviving geometry-jet coefficient and reconstruction
../fact_graph/facts/652aba28e912217b.md:1077:## 5. Actual compatible background: two further high-degree cancellations
../fact_graph/facts/652aba28e912217b.md:1154:## 6. Finite reconstruction estimates in the actual coefficient norm
../fact_graph/facts/652aba28e912217b.md:1270:## 4. A coefficient estimate that closes on the first-neighbor strip
../fact_graph/facts/652aba28e912217b.md:1361:## Five exact Fourier shifts
../fact_graph/facts/652aba28e912217b.md:1413:## A full-row norm with a singled-out cubic scalar term
../fact_graph/facts/652aba28e912217b.md:1512:## Reusing the actual first row
../fact_graph/facts/652aba28e912217b.md:1537:## Keeping the residual as a coordinate
../fact_graph/facts/652aba28e912217b.md:1588:## 1. Fixed objects and the complete two-residual block
../fact_graph/facts/652aba28e912217b.md:1706:## 2. An exact analytic change of the EXISTING walls
../fact_graph/facts/652aba28e912217b.md:1795:## 3. Exact all-order signed binomial coefficients
../fact_graph/facts/652aba28e912217b.md:1829:## 4. The exact cancellation of the cubic gap-six term
../fact_graph/facts/652aba28e912217b.md:1911:## 5. A full first-wall solution operator with a signed integral estimate
../fact_graph/facts/652aba28e912217b.md:2053:## 6. One exact scalar second-wall equation and the remaining columns
../fact_graph/facts/652aba28e912217b.md:2148:## 8. The exact threefold wall return and a limit of conformal straightening
../fact_graph/facts/652aba28e912217b.md:2256:## 1. Exact objects and the question
../fact_graph/facts/652aba28e912217b.md:2323:## 2. Exact elimination, including an arbitrary complete forcing
../fact_graph/facts/652aba28e912217b.md:2357:## 3. The leading joint Euler/angular indicial operator
../fact_graph/facts/652aba28e912217b.md:2412:## 4. The complete cone and later kernel coordinates
../fact_graph/facts/652aba28e912217b.md:2459:## 5. An all-order obstruction to a quadratic raw Schur-row majorant
../fact_graph/facts/652aba28e912217b.md:2611:## 6. Why residual covariance still matters after Schur elimination
../fact_graph/facts/652aba28e912217b.md:2638:## 7. The exact remaining signed column norm
../fact_graph/facts/652aba28e912217b.md:2678:## Independent handwritten check of the a1-squared cubic coefficient
../fact_graph/facts/652aba28e912217b.md:2756:## intuition

codex
The arXiv theorem search did not find the cited boundary result. I’m checking the authors’ primary PDF next, alongside the native facts supporting the analytic reconstruction and formal frequency bounds.
web search: 
exec
/bin/bash -lc "sed -n '1,266p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof
# Complete formal construction and its growth estimate

## 1. Canonical transverse inversion and both wall equations

Use the notation of the statement. In independent complex polynomial
variables z=X+iY,w=X-iY, Delta_perp=4 partial_z partial_w. For a
homogeneous polynomial of degree d-2 define

  I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].                 (P1)

Then Delta_perp I_d is the identity, and I_d has no pure z^d or w^d
monomials. All homogeneous solutions of the prescribed Laplacian differ
from I_d of the right-hand side by u C_d+v H_d. This follows by applying
partial_z partial_w to the monomial expansion: its kernel consists of
the two pure monomials. This also fixes a convention for every free
harmonic amplitude.

We use the exact recurrence (9)--(11) of fact 9186596065d1c965:

  P_d=I_d[-k^2 V_{d-2}
        -sum_{h=0}^{d-n-2}(h+1)kappa^h X^h L V_{d-2-h}],    (P2)
  b_{i,d}=-[t^d]sum_{q<d}V_q(theta,t v_i+f_i(theta,t)w_i).  (P3)

Set c=b_{1,d}-P_d(v_1). If sin(d alpha)!=0, then

  V_d=P_d+c C_d+
      [b_{2,d}-P_d(v_2)-c cos(d alpha)]H_d/sin(d alpha).    (P4)

The absolute value of the sine is zeta at every such degree. If d is
a positive multiple of three, define W_d=P_d+c C_d. The compatibility
condition is

  R_d=b_{2,d}-cos(d alpha)b_{1,d}
       -P_d(v_2)+cos(d alpha)P_d(v_1)=0.                  (P5)

When it holds, V_d=W_d+A_d H_d, where A_d is an as yet undetermined
smooth periodic function. No kernel has been divided in (P4) or (P5).

## 2. The complete triangular block

Set V_d=0 for d<n and V_n=e^(im theta)H_n. The accepted recurrence
gives V_{n+1}=0, V_{n+2}=-(k^2+L)e^(im theta)(X^2+Y^2)H_n/[4(n+1)].
At degree n+3, (P5) is zero precisely because m^2=mu(n)^2.

Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
and compatibility at degree l has already been satisfied by the preceding
block. Calculate W_l by (P2)--(P5) and leave V_l=W_l+A_l H_l.
The coefficient V_{l+1} is independent of A_l: its PDE uses degrees
at most l-1, and every nonconstant wall substitution costs at least
three degrees. Calculate it by (P4). The coefficient V_{l+2} can be
calculated after A_l is fixed. Its variation is

  delta V_{l+2}=-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)].        (P6)

Indeed its changed wall values are zero, and this particular polynomial
also has zero values on both rays. Degree l+3 compatibility uses degrees
at most l+1 in the PDE and at most l in the wall values. Consequently
neither V_{l+2} nor any later free coefficient enters it.

Let sigma_l=cos(l alpha). Vary A_l alone, keeping lower coefficients
fixed. At degree l+3 the changed PDE right-hand side is
-2 kappa X(L A_l)H_l. Its canonical inverse is

  -kappa(L A_l)[(X^2+Y^2)H_{l+1}/(4(l+2))
            +(X^2+Y^2)^2 H_{l-1}/(8(l+1))].              (P7)

To verify (P7), use 2XH_l=H_{l+1}+(X^2+Y^2)H_{l-1} and
Delta_perp((X^2+Y^2)^a H_q)=4a(q+a)(X^2+Y^2)^(a-1)H_q.
At v_1 it is zero and at v_2 it is
-kappa sigma_l zeta l (L A_l)/[8(l+1)(l+2)]. The required wall
values vary by -l a_1 A_l and -l sigma_l a_2 A_l. Thus (P5) at l+3
changes by

  K_l T_l A_l,
  K_l=sigma_l kappa zeta l/[8(l+1)(l+2)].                (P8)

The fifth-wall term acts on V_l first at l+4. All higher powers of the
wall displacements cost still more. Let R_l^0 be the complete residual
(P5) at degree l+3 with A_l=0. Then its exact equation is

  K_l T_l A_l=-R_l^0.                                  (P9)

This defines R_l^0 by finite coefficient extraction and includes every
background, fifth-wall and nonlinear wall-substitution contribution.
It is not a prescribed independent forcing.

After solving (P9), fix V_l, compute V_{l+2}, and compute W_{l+3}.
The compatibility for W_{l+3} is now paid. This advances the induction
by three degrees. The described order verifies all PDE coefficients and
both complete formal wall identities, with no circular dependence.

## 3. Support induction and all actual kernels

Denote E_s={m+q r: |q|<=floor(s/3)}, for s>=0. All transverse inversions,
ray evaluations and theta derivatives preserve theta frequencies.

A contribution to a wall coefficient from V_{n+t} using p>=1 normal
displacements, of which a are fifth-wall factors, has degree
n+t+3p+a and shifts theta frequency by at most ar. Here 0<=a<=p;
on the first wall a=0. The binomial expansion of a homogeneous
polynomial gives exactly these possibilities and finitely many at each
degree, including mixed powers and repeated fifth coefficients.

If the final degree is n+s, the shift count from the leading m is at
most

  floor((s-3p-a)/3)+a=floor((s-a)/3)-p+a<=floor(s/3).      (P10)

At a resonant compatibility degree s=3j+3 it is at most j, because

  j+1-p-ceil(a/3)+a<=j.                                  (P11)

For a=0 this uses p>=1; for a>=1 use p>=a and ceil(a/3)>=1.
The PDE for degree l+3 uses coefficients of degree at most l+1,
which have shift count at most j. For W_l alone the count is at most
j-1, by the same calculation with s=3j. Formula (P4) consequently
also gives the required count for V_{l+1} before A_l has been fixed.
These observations prove inductively that the complete R_l^0 in (P9)
is supported in E_{3j}.

By integration of the derivative hypothesis,

  mu(l)>=m+rj+3delta j.

Every ell in E_{3j} satisfies |ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)
    >=3kappa^2 delta j mu(l)>0.                          (P12)

Define A_l at each ell in E_{3j} by (P9) and set all its other Fourier
coefficients to zero. If mu(l) is an integer, both of the actual periodic
zero modes +/-mu(l) lie outside E_{3j}. The residual there is zero by
(P10)--(P11), before either free amplitude is set to zero. Thus (P9)
is solved at every Fourier frequency. This proves existence.

For uniqueness within the cone, the first degree at which two normalized
solutions differ is harmonic and has degree l in 3N. It has form A_l H_l;
the lower coefficients of the difference are zero. Its next resonant
compatibility is T_l A_l=0 by (P8). Its support is in E_{l-n}, on
which (P12) is nonzero. Therefore A_l=0, a contradiction. Real coefficients
in all equations prove the assertion about complex conjugation.

## 4. A simultaneous coefficient majorant

web search: Costabel Dauge Nicaise 2010 Theorem 2.7.1 analytic second-order elliptic operator Dirichlet boundary H2 homogeneous solution factorial Sobolev estimates analytic boundary
web search: 
exec
/bin/bash -lc "sed -n '421,505p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. Completeness of the formal seed family and a conditional divergence

The same delta works for every q>=n, because the derivative hypothesis
holds on the entire interval [n,infinity). Thus each admissible degree
q in A_n has both normalized formal seeds V^{q,+},V^{q,-}. Any array
of complex seed coefficients defines a formal solution by their sum:
at any fixed degree only the finitely many q not exceeding that degree
contribute, and every PDE or wall coefficient extraction is finite.

Conversely, let W be any full formal solution with smooth periodic
coefficients, vanishing below n. Its first nonzero degree q is harmonic
and zero on the two rays, so it is a positive multiple of three and its
coefficient is A(theta)H_q. The first compatibility, using (P8) with
all lower coefficients zero, says T_q A=0. Expanding a smooth periodic
function in Fourier series gives A=c_+e^(i mu(q)theta)+c_-e^(-i mu(q)theta),
and nonzero A is possible only for q in A_n. Subtract the corresponding
two normalized seeds. The remainder is another full formal solution
with larger first nonzero degree. Repeating in increasing transverse
degree gives the asserted coefficientwise representation. At each
finite degree this uses only finitely many subtractions.

It is also useful to identify the seed parameters directly. For p<q
in A_n, the cone of either seed V^{p,+/-} at degree q obeys

  |ell|<=mu(p)+r(q-p)/3<mu(q),

by integration of the common strict derivative bound. Therefore all
lower seeds have zero Fourier coefficients at +/-mu(q) in degree q.
The two new seeds have precisely e^(+/-i mu(q)theta)H_q at that degree.
This proves that the degree-q coefficients at these two Fourier modes
are exactly c_{q,+/-}H_q. It proves uniqueness and explicitly retains
both periodic kernel parameters at every later admissible degree.
No assertion about a free parameter was obtained by dropping nonzero
kernel forcing: lower-seed forcing avoids these frequencies by section 3.

Suppose now that A_n is infinite. Choose c_{n,+}=1, c_{q,+}=exp(q^2)
for q>n, and all negative seed coefficients zero. The resulting full
formal solution still has leading coefficient e^(im theta)H_n. Its
degree-q Fourier coefficient at mu(q), for q>n, is exactly exp(q^2)H_q.
On a unit transverse ray of angle phi this is exp(q^2)sin(q phi).
For any nonempty open interval I of such angles, sup_{phi in I}
|sin(q phi)|=1 for all sufficiently large q. Consequently

  sup_{theta in T,phi in I}|V_q(theta,cos(phi),sin(phi))|
    >=exp(q^2)

for all sufficiently large q in A_n, since a Fourier coefficient is
bounded by the supremum norm of its periodic function. For any rho>0
the homogeneous series terms rho^q V_q therefore do not tend uniformly
to zero on T times I. This rules out uniform normal-series convergence
on every positive-radius full-circle sector. It is a counterexample
only to automatic convergence of ALL compatible formal series when
infinitely many independent seed parameters are present. It says
nothing about convergence of any one normalized seed and constructs
no solution to the physical scattering problem.

If an actual holomorphic germ on an angular strip of width tau and
a complex transverse polydisc of radius rho has coefficient bound M,
Cauchy's integral estimate and the pure z^q coefficient H_q=(z^q-w^q)/(2i)
give the necessary seed bound |c_{q,+/-}|<=2M rho^(-q)exp(-tau mu(q))
on smaller closed strips/polydiscs. This bound is necessary, not shown
sufficient: sufficiency also needs analytic estimates for the normalized
seed functions uniformly in q. This observation identifies the extra
family norm that cannot be inferred from individual formal existence.

## 7. Scope and the formal conditional consequence

If the fixed data admit infinitely many n obeying the two printed
conditions, sections 1--3 give the complete formal jets needed in
assertion 5 of fact 9186596065d1c965. That verified conditional result
then excludes a single compact perturbation of its old sparse angular
space containing all coefficients of these formal jets. The arithmetic
infinitude is not proved here, and no instance is sought.

The growth bound has an s! factor. It provides no ordinary transverse
radius, even for one n, and no genuine open full-circle fluid sector.
Sections 1--5 neither establish nor disprove actual analytic convergence
of a normalized seed. Section 6 only proves the stated conditional
divergence for an unrestricted infinite formal sum.
In particular they cannot be used to invoke the actual-germ version of
the compact-space obstruction, a restriction-closed relation on fluid
boxes, or a unit-plane-wave source consumer. The diagnostic
n=3,b=3/80,r=1 is outside the slope hypothesis and is not settled here.

## intuition

 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)


web search: 'Theorem 2.7.1'
web search: 
exec
/bin/bash -lc "sed -n '200,338p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof

exec
/bin/bash -lc "sed -n '1,178p' ../fact_graph/facts/acf7acdfa8c9fb8b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: acf7acdfa8c9fb8b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

## proof

web search: 
web search: 
exec
/bin/bash -lc "sed -n '1911,2053p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 5. A full first-wall solution operator with a signed integral estimate

The straight first wall permits an all-order grouping of the two
diagonal integrals. This section proves the grouping and estimate
internally for the complete PDE and first wall.

For one theta frequency ell, let

    c_ell(xi,upsilon)=A(xi,upsilon)
                 +kappa^2(1/4-ell^2)B(xi,upsilon),
    (R F)(xi,upsilon)=1/4 int_(upsilon)^xi ds int_0^upsilon dt F(s,t).

Integrals are coefficientwise polynomial antiderivatives initially.
Given a pure function h(theta,xi) vanishing at xi=0, there is exactly
one formal solution of (7) with W(theta,xi,0)=h(theta,xi) and
W(theta,t,t)=0. It is

    S_ell h_ell=sum_(j>=0)(-R c_ell)^j
                                      [h_ell(xi)-h_ell(upsilon)]. (19)

Indeed integrating (7) gives W=h(xi)+k(upsilon)-I(c W).
The first wall implies k(upsilon)=-h(upsilon)+I(c W)(upsilon,upsilon).
Subtracting these integrals BEFORE absolute values gives exactly
W=h(xi)-h(upsilon)-R(c W). The operator R increases total degree
by two and multiplication by c does not decrease it, so the formal
solution is unique by induction. Conversely (19) has the specified
pure plus trace and diagonal trace; differentiating twice gives (7).
This explicitly determines the OTHER pure coefficient as well.

The following positivity argument controls the complete signed
integral, despite its moving lower limit. Put x=xi-upsilon,y=upsilon,
and F#(x,y)=F(x+y,y). For nonnegative integers A0,B0,

    (R[(xi-upsilon)^A0 upsilon^B0])#
      =sum_(v=0)^A0 binom(A0,v)(A0-v)!B0!
          *x^(v+1)y^(A0-v+B0+1)
                         /[4(v+1)(A0-v+B0+1)!].        (20)

To verify it, substitute s=y+u,t=v0 and expand
(u+y-v0)^A0. The integral in v0 is
int_0^y (y-v0)^(A0-v)v0^B0 dv0
 =(A0-v)!B0! y^(A0-v+B0+1)/(A0-v+B0+1)!.
This last equality follows by repeated integration by parts; it is
valid also when either exponent is zero. Integration of u^v gives
x^(v+1)/(v+1). All coefficients in (20) are nonnegative.

Consequently, in x,y coefficients, R is a positive operator, and
coefficientwise absolute values of each term of (19) are dominated
by iterating R against |c_ell#| and

    sum_(p>=1)|h_(p,ell)|[(x+y)^p-y^p].

Fix rho>0 so small that, with t0=4rho,

    kappa(t0+|a|t0^4)<1.

Set

    J_rho=(1+4|a|t0^3)^2,
    B_rho=[1-kappa(t0+|a|t0^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)].          (21)

At x-radius3rho,y-radius rho, xi=x+y has coefficient norm4rho
and upsilon=y has norm rho. The Banach-algebra bounds in (7) therefore
give ||c_ell#||_(3rho,rho)<=M_ell. In particular |c_ell#|(x,y)<=M_ell
whenever x,y>=0, x<=3rho,y<=rho.

Consider the real triangle 0<=upsilon<=xi<=3rho with upsilon<=rho.
Every point (s,t) in the integration rectangle defining R at a point
of this triangle remains in the same triangle. Since the coefficient
majorants in x,y and their integrals are nonnegative there, replacing
|c_ell#| by M_ell at EACH point bounds the j-fold iterate by
M_ell^j times the j-fold constant-coefficient operator. This is a
pointwise domination on that entire triangle, proved by induction
on j. It does not assert coefficientwise domination by a constant.

For the constant-coefficient operator, xi^p-upsilon^p is antisymmetric
under interchange of xi and upsilon. Its double integral over a square
is zero; its ordinary mixed double integral is still antisymmetric.
It follows at every iterate that R^j=I^j on this input. Thus

    R^j(xi^p-upsilon^p)
      =[xi^(p+j)upsilon^j-xi^j upsilon^(p+j)]
                                      /[4^j j!(p+1)_j]. (22)

Equation (22) also follows directly from the mixed-monomial inverse.
It is nonnegative on the triangle. Evaluate the preceding majorant
at xi=3rho,upsilon=rho, that is x=2rho,y=rho. Finally, substitution
x=xi-upsilon,y=upsilon bounds the coefficient norm at equal original
radii rho by the x,y coefficient norm at 2rho,rho. This proves

    ||S_ell h_ell||_rho
      <=sum_(p>=1)|h_(p,ell)|(3rho)^p
          sum_(j>=0)(3 M_ell rho^2/4)^j/[j!(p+1)_j].     (23)

Every step also applies to finite truncations. In that case extend
the finite input polynomial in (19), bound its full output, and keep
only output degrees <=N. Those degrees agree with the original formal
solution because R increases degree. No constant depends on N or p.

The two-factorial bound (p+1)_j>=j!, together with
binom(2j,j)<=4^j, implies

    sum_j X^j/[j!(p+1)_j]<=exp(2sqrt(X)).

Define

    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

The square-root triangle inequality in (21) gives, for tau>Sigma_rho,

    ||S h||_(rho,tau-Sigma_rho)
                        <=C_rho ||h||_(3rho,tau).       (24)

This is an all-frequency analytic first-wall solution estimate for
the FULL transformed coefficient. It bounds W, both pure outputs and
all mixed coefficients at once. Termwise derivatives are legitimate
on smaller polydiscs/strips by their geometric/exponential margins.
Its inverse on this solution space is restriction W->W(xi,0), whose
coefficient norm is at most one at a fixed radius and strip.

There is a sharper version on the actual degree-frequency bandwidth.
Suppose h vanishes below n and |ell|<=mu(p) in its coefficient of xi^p.
Put beta=sqrt(b), c_b=3beta/2+1/2 and

    chi1_rho=3rho^2 J_rho kappa^2 B_rho b/4,
    D1_(rho,n)=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]
                                                        +2chi1_rho.

Using (p+1)_j>=(p+1)^j in (23) gives an exponential of
3 M_ell rho^2/[4(p+1)]. On the printed bandwidth this is at most
D1_(rho,n)+chi1_rho p. Also mu(p)<=beta p+c_b. Hence for tau>=0,

    ||S h||_(rho,tau)
      <=exp(D1_(rho,n)+c_b tau)
                  ||h||_(3rho exp(chi1_rho+beta tau),0). (25)

Thus a single pure axis function controls the entire first-wall/PDE
solution after one fixed radius loss. This does not say that the
canonical axis functions selected by the SECOND wall obey such a bound.

## 6. One exact scalar second-wall equation and the remaining columns

web search: '1.1.b Analytic functions'
codex
The primary source supports the stated local Dirichlet estimate, and the three native facts provide the formal classification and analytic bounds used here. I’m now checking the new recurrence term by term, especially whether its wall-source list is exhaustive.
web search: 
web search: 
codex
The displayed edge recurrence checks out, including the three cubic wall contributions and their cancellation to a nonzero term. I’m checking the remaining transfer to one fixed analytic field and the short-arc concentration argument.
codex
The remaining argument checks out: finite projections of actual Taylor coefficients lie in the same field’s closed trace span, and the two-sign construction makes the arc norm tend to zero while keeping the full norm fixed. I’m completing the prohibition and statement audits before writing the report.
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

exec
/bin/bash -lc 'ls -ld runs/20261012T074534Z_0b95e15eca30' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 12 15:45 runs/20261012T074534Z_0b95e15eca30

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..26e522935d4326b29326e8e096eedc7e7150bc8f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..26e522935d4326b29326e8e096eedc7e7150bc8f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..26e522935d4326b29326e8e096eedc7e7150bc8f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..26e522935d4326b29326e8e096eedc7e7150bc8f
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T074534Z_0b95e15eca30/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
130,372
{
  "verification_report": {
    "summary": "The statement and all eleven proof sections pass sequential verification. The three cited native facts supply the stated formal classification, bandwidth, and full first-wall reconstruction bounds with matching hypotheses; their statements introduce no prohibited conditional premise. After an unsuccessful arXiv theorem search, the homogeneous local Dirichlet estimate and its boundary-extension interpretation were verified in the primary [CDN2010 source, Theorem 2.7.1(i) and Sections 1.1.b and 2.2](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf). The physical entrance correctly uses each original analytic own-wall portion, agreement on the exposed common exterior sector, and connected-exterior continuation to establish a nonzero common germ. The bounded residual map, closed kernel, and converse germ identification follow with the specified radius and strip losses. In Section 7, the displacement count exhausts the possible edge sources; both nonresonant equations, the signed cubic cancellation, and recurrence (7.6) are correct. Its nonzero third-lag coefficient rules out three consecutive zero edge amplitudes. Section 8 correctly handles both finitely and infinitely many occupied origins, including the arithmetic gap argument and separation from every lower seed cone. Section 9 obtains finite absolute-frequency projections inside the same fixed field's closed trace span using only finite powers of the angular operator. Section 10's two-center moment construction has the required dimension, constants, and norm estimates, and approximation by finite trace sums proves (5) for every specified arc, every nonzero fixed h, and every finite C. Both signed seed coordinates and all later kernels are retained. No prohibited source use, unsupported narrowing, self-containment defect, critical error, or proof gap was found. The conclusions remain at the stated conditional local scope.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
