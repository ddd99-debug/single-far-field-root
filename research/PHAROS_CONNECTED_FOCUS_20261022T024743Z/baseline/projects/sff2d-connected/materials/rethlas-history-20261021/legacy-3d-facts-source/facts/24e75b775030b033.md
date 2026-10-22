---
fact_id: 24e75b775030b033
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [c3b12ad171482057, 652aba28e912217b, acf7acdfa8c9fb8b]
glossary_introduces: {}
external_refs: [{"key": "CDN2010", "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"], "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains", "year": 2010, "cited_for": "Homogeneous Dirichlet analytic boundary estimate on bounded nested local domains: for an analytic elliptic second-order operator with admissible covering Dirichlet trace, any H2 solution of Lu=0 with zero trace on the analytic boundary portion satisfies |u|_(H^s(Omega_1)) <= s! A^(s+1)||u||_(H^1(Omega_2)), s>=2, with A independent of u and s. Section 1.1.b identifies these factorial bounds with convergent Taylor extension; admissibility 2.2.20, ellipticity/covering 2.2.31 and local proof section 2.6 are checked. Empty-boundary localization also supplies the interior analyticity used for continuation.", "grounding": "Exact-title search_arxiv_theorems query saved in MATLAS_CDN_SEARCH.json returned unrelated results. This non-arXiv primary source is grounded in the actual author PDF and HAL identifier, with source bytes and actual reading ledger saved; no arXiv match is claimed.", "paper_id": "hal-00453934", "source_sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c", "theorem_id": "Theorem 2.7.1(i)", "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf", "version": "February 2010 preliminary electronic-book version"}]
---

## statement
# Actual analytic entrance and the single-field short-arc obstruction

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

## proof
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

## intuition
The exact outward edge has a nonzero lag-three coefficient. For any one actual analytic kernel member, strict cone separation and admissible-origin gaps isolate arbitrarily long packets in its existing Taylor coefficients. Finite polynomial projections in the angular Laplacian put the signed packets in the same field's meridian trace span. Two-center envelope vanishing defeats every coefficient-independent all-finite-sums short-arc restriction bound. Analytic own-wall regularity supplies the physical germ entrance, without proving kernel existence or uniqueness.
